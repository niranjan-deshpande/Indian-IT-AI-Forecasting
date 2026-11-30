"""API coder harness: every LLM coding call for the paper goes through here (OpenRouter).

Plan of record: IMPLEMENTATION_PLAN.md, section 5 ("Run the final coders through the API") and
section 8 ("Cost and run tracking"). What this module guarantees:

1. Spend is logged and capped. Every HTTP call (including failed tries) appends one line to
   coding/api_ledger.jsonl with tokens and cost. A call is refused when the ledger total would
   reach PROJECT_CAP_USD, or when the run's own total would reach the run cap passed by the
   caller. Run totals are read from the ledger, so they persist across resumed runs.
2. Answers are cached and runs resume for free. A valid answer is stored under
   coding/api_cache/<run>/<key>.json, where key = hash(model, messages, params). Re-running the
   same request returns the cached answer and costs nothing. Changing the prompt text, the
   model or a parameter changes the key, so a new prompt version is always a fresh call.
   Only the response is cached, not the messages (they are rebuilt from prompts and items).
3. Output is checked. The reply must parse as JSON; the caller's `validate(parsed)` returns a
   list of problems. A reply that fails either check is re-sampled, up to max_tries.
4. Every output row says where it came from: run, prompt version, requested model, the model
   and provider that actually answered, the parameters, cost and time.

Cost comes from OpenRouter's own figure in the response (usage.cost). If that is missing, it
is estimated from the model's listed prices and the row is marked cost_estimated.

Usage (see scripts/coder_smoke.py for a full example):

    import coder
    rows = coder.run_requests(
        [{"request_id": "FE-3300", "messages": [...], "meta": {"benchmark": "jira_issue"}}],
        model="anthropic/claude-haiku-5.5", run="smoke_2026-11-30", prompt_version="bt_vE",
        params={"reasoning": {"effort": "low"}, "max_tokens": 4000},
        validate=lambda p: [] if "estimate_min" in p else ["no estimate_min"],
        run_cap_usd=1.0)

Only OpenRouter is wired up. The project's OpenRouter credits are the $500 budget; the
Anthropic and OpenAI keys in .env are the user's own money, so use them only if asked.
OpenRouter's ":batch" model variants (half price, asynchronous /api/v1/batches endpoint) are
not supported yet.
"""
import datetime
import hashlib
import json
import pathlib
import re
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENV = ROOT.parent / ".env"
LEDGER = ROOT / "coding" / "api_ledger.jsonl"
CACHE = ROOT / "coding" / "api_cache"
PRICES = CACHE / "_prices.json"
URL = "https://openrouter.ai/api/v1/chat/completions"
PROJECT_CAP_USD = 400.0  # OpenRouter spend for the whole project (user, 30 Nov 2026)

# Ask OpenRouter to route only to providers that support every parameter we send, and that do
# not keep prompts for training (validation and test items should not leak into training data).
DEFAULT_PROVIDER = {"require_parameters": True, "data_collection": "deny"}

BANNED = ("fable", "astra")  # project rule: never Claude Fable, never GPT Astra

_LOCK = threading.Lock()
_INFLIGHT = {"n": 0, "est": 0.02}  # calls in flight and a running per-call cost estimate


class CapReached(RuntimeError):
    pass


# ---------------------------------------------------------------- ledger and caps

_TOTALS = {}  # in-memory sums of the ledger: {None: project total, run: run total}


def _load_totals():
    if not _TOTALS:
        _TOTALS[None] = 0.0
        if LEDGER.exists():
            for l in LEDGER.read_text().splitlines():
                if l.strip():
                    r = json.loads(l)
                    _TOTALS[None] += r["usd"]
                    _TOTALS[r["run"]] = _TOTALS.get(r["run"], 0.0) + r["usd"]
    return _TOTALS


def spent(run=None):
    """Total USD in the ledger, for one run or for the project."""
    return _load_totals().get(run, 0.0)


def _check_caps(run, run_cap_usd):
    """Refuse a new call if the project or run total, plus calls in flight, would hit a cap."""
    reserve = (_INFLIGHT["n"] + 1) * _INFLIGHT["est"]
    tot = spent()
    if tot + reserve >= PROJECT_CAP_USD:
        raise CapReached(f"project cap ${PROJECT_CAP_USD:.0f} reached (${tot:.2f} spent)")
    if run_cap_usd is not None:
        rs = spent(run)
        if rs + reserve >= run_cap_usd:
            raise CapReached(f"run cap ${run_cap_usd:.2f} for {run} reached (${rs:.2f} spent)")


def _log(entry):
    t = _load_totals()
    t[None] += entry["usd"]
    t[entry["run"]] = t.get(entry["run"], 0.0) + entry["usd"]
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with open(LEDGER, "a") as f:
        f.write(json.dumps(entry) + "\n")


# ---------------------------------------------------------------- prices (fallback cost only)

def _price(model):
    """(USD per input token, USD per output token) from OpenRouter's public model list."""
    if not PRICES.exists() or time.time() - PRICES.stat().st_mtime > 86400:
        data = json.loads(urllib.request.urlopen("https://openrouter.ai/api/v1/models", timeout=60).read())
        PRICES.parent.mkdir(parents=True, exist_ok=True)
        PRICES.write_text(json.dumps({m["id"]: [float(m["pricing"]["prompt"]), float(m["pricing"]["completion"])]
                                      for m in data["data"] if m.get("pricing")}))
    p = json.loads(PRICES.read_text()).get(model)
    return tuple(p) if p else (5e-6, 25e-6)  # unknown model: assume expensive


# ---------------------------------------------------------------- one call

def _key():
    for line in ENV.read_text().splitlines():
        if line.startswith("OPENROUTER_API_KEY="):
            return line.split("=", 1)[1].strip()
    raise RuntimeError("OPENROUTER_API_KEY not found in .env")


def _post(payload, timeout):
    """One HTTP call to OpenRouter. Returns the decoded JSON response. Tests replace this."""
    req = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers={
        "Authorization": f"Bearer {_key()}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def request_key(model, messages, params):
    blob = json.dumps({"model": model, "messages": messages, "params": params}, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:24]


def parse_json(text):
    """Parse a JSON object from a reply, tolerating code fences or text around it."""
    if text is None:
        raise ValueError("empty reply")
    t = text.strip()
    m = re.search(r"```(?:json)?\s*(.*?)```", t, re.S)
    if m:
        t = m.group(1).strip()
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        i, j = t.find("{"), t.rfind("}")
        if i < 0 or j <= i:
            raise
        return json.loads(t[i:j + 1])


def call(model, messages, *, run, purpose, params=None, validate=None, max_tries=3,
         run_cap_usd=None, json_mode=True, provider=None, timeout=600, replicate=0):
    """Send one request (or return its cached answer). Returns a record dict.

    replicate: 0 for the normal answer. 1, 2, ... ask for an independent repeat of the same
    request (a separate cache entry; nothing extra is sent to the model), for stability tests.

    record keys: key, cached, ok, parsed, content, problems, model_returned, provider, usd,
    cost_estimated, tries, prompt_tokens, completion_tokens, reasoning_tokens, time.
    """
    if any(b in model.lower() for b in BANNED):
        raise ValueError(f"{model}: Fable and Astra models are not used in this project")
    params = dict(params or {})
    key = request_key(model, messages, {**params, "_json_mode": json_mode,
                                        **({"_replicate": replicate} if replicate else {})})
    cf = CACHE / run / f"{key}.json"
    if cf.exists():
        rec = json.loads(cf.read_text())
        rec["cached"] = True
        return rec

    payload = {"model": model, "messages": messages, **params,
               "usage": {"include": True}, "provider": provider or DEFAULT_PROVIDER}
    if json_mode:
        payload.setdefault("response_format", {"type": "json_object"})

    rec = {"key": key, "cached": False, "ok": False, "parsed": None, "content": None,
           "problems": [], "usd": 0.0, "tries": 0}
    for attempt in range(1, max_tries + 1):
        with _LOCK:
            _check_caps(run, run_cap_usd)
            _INFLIGHT["n"] += 1
        resp, err = None, None
        try:
            for backoff in (0, 5, 20, 60):  # transient HTTP errors: wait and resend
                time.sleep(backoff)
                try:
                    resp = _post(payload, timeout)
                    break
                except urllib.error.HTTPError as e:
                    err = f"HTTP {e.code}: {e.read()[:300]!r}"
                    if e.code not in (408, 429, 500, 502, 503, 504):
                        break
                except (urllib.error.URLError, TimeoutError) as e:
                    err = f"network: {e}"
        finally:
            with _LOCK:
                _INFLIGHT["n"] -= 1
        rec["tries"] = attempt
        if resp is None:
            rec["problems"] = [err]
            with _LOCK:
                _log({"time": _now(), "run": run, "purpose": purpose, "model": model, "key": key,
                      "ok": False, "error": err, "usd": 0.0})
            break  # a hard HTTP error will not fix itself on a re-sample

        u = resp.get("usage") or {}
        usd, est = u.get("cost"), False
        if usd is None:
            pin, pout = _price(model)
            usd, est = u.get("prompt_tokens", 0) * pin + u.get("completion_tokens", 0) * pout, True
        content = ((resp.get("choices") or [{}])[0].get("message") or {}).get("content")
        problems = []
        try:
            parsed = parse_json(content)
            problems = list(validate(parsed)) if validate else []
        except (ValueError, json.JSONDecodeError) as e:
            parsed, problems = None, [f"not JSON: {e}"]
        rec.update(ok=not problems, parsed=parsed, content=content, problems=problems,
                   model_returned=resp.get("model"), provider=resp.get("provider"),
                   generation_id=resp.get("id"), cost_estimated=est,
                   prompt_tokens=u.get("prompt_tokens"), completion_tokens=u.get("completion_tokens"),
                   reasoning_tokens=(u.get("completion_tokens_details") or {}).get("reasoning_tokens"),
                   time=_now())
        rec["usd"] += usd
        with _LOCK:
            _INFLIGHT["est"] = max(_INFLIGHT["est"], 0.5 * _INFLIGHT["est"] + 0.5 * usd)
            _log({"time": rec["time"], "run": run, "purpose": purpose, "model": model,
                  "model_returned": rec["model_returned"], "provider": rec["provider"],
                  "generation_id": rec["generation_id"], "key": key, "try": attempt,
                  "ok": rec["ok"], "prompt_tokens": rec["prompt_tokens"],
                  "completion_tokens": rec["completion_tokens"],
                  "reasoning_tokens": rec["reasoning_tokens"], "usd": round(usd, 6),
                  "cost_estimated": est})
        if rec["ok"]:
            cf.parent.mkdir(parents=True, exist_ok=True)
            cf.write_text(json.dumps(rec, indent=1))
            break
    return rec


def _now():
    return datetime.datetime.now().isoformat(timespec="seconds")


# ---------------------------------------------------------------- many calls

def run_requests(requests, *, model, run, prompt_version, params=None, validate=None,
                 run_cap_usd=None, workers=8, max_tries=3, json_mode=True, out=None, replicate=0):
    """Send many requests in parallel; return one output row per request, in input order.

    requests: [{"request_id": str, "messages": [...], "meta": {...}}, ...]
    out: optional path; rows are written there as JSON lines (overwritten).
    A request that hits a cap is returned with ok=False and problem "cap"; the rest of the run
    stops cleanly. Re-running the same call resumes: finished requests come from the cache.
    """
    stop = threading.Event()

    def one(rq):
        base = {"request_id": rq["request_id"], "run": run, "prompt_version": prompt_version,
                "model": model, "params": params or {}, "replicate": replicate, **(rq.get("meta") or {})}
        if stop.is_set():
            return {**base, "ok": False, "problems": ["not sent: cap reached"]}
        try:
            rec = call(model, rq["messages"], run=run, purpose=f"{prompt_version} {rq['request_id']}",
                       params=params, validate=validate, max_tries=max_tries,
                       run_cap_usd=run_cap_usd, json_mode=json_mode, replicate=replicate)
        except CapReached as e:
            stop.set()
            return {**base, "ok": False, "problems": [f"cap: {e}"]}
        return {**base, **{k: rec.get(k) for k in (
            "ok", "cached", "parsed", "problems", "model_returned", "provider", "usd",
            "cost_estimated", "tries", "prompt_tokens", "completion_tokens", "reasoning_tokens",
            "time", "key")}}

    with ThreadPoolExecutor(workers) as ex:
        rows = list(ex.map(one, requests))
    if out:
        out = pathlib.Path(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("".join(json.dumps(r) + "\n" for r in rows))
    return rows


def summary(rows):
    n_ok = sum(r["ok"] for r in rows)
    new = [r for r in rows if not r.get("cached")]
    usd = sum(r.get("usd") or 0 for r in new)
    return (f"{n_ok}/{len(rows)} ok; {len(rows) - len(new)} from cache; "
            f"this call ${usd:.4f}; run total ${spent(rows[0]['run']) if rows else 0:.4f}; "
            f"project total ${spent():.2f} of ${PROJECT_CAP_USD:.0f}")
