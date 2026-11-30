"""Smoke test of the API coder harness on three Set A validation items (one per source).

  python3 delegable_share/scripts/coder_smoke.py [model ...]

Plumbing check only, with cheap models; not a test of coder quality. One item per call, with
the candidate time prompt (version E). Never reads the test set. Output:
coding/api_runs/smoke/<model>.jsonl. Run cap $0.50.
"""
import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
os.environ["BT_PROMPT"] = "benchmark_times_vE.md"
import bench_times  # noqa: E402
import coder  # noqa: E402

RUN = "smoke_2026-11-30"
MODELS = sys.argv[1:] or ["anthropic/claude-haiku-5.5", "google/gemini-3.1-flash-lite"]
SUFFIX = ('\n\nThere is one item. Return one JSON object with the fields "item_id", "reasoning", '
          '"estimate_min", "low_min" and "high_min", and nothing else.')


def validate(p):
    probs = [f"missing {k}" for k in ("item_id", "estimate_min", "low_min", "high_min") if k not in p]
    if probs:
        return probs
    try:
        lo, est, hi = float(p["low_min"]), float(p["estimate_min"]), float(p["high_min"])
    except (TypeError, ValueError):
        return ["times are not numbers"]
    return [] if 0 < lo <= est <= hi else [f"need 0 < low <= estimate <= high, got {lo}, {est}, {hi}"]


def main():
    items, seen = [], set()
    for line in open(coder.ROOT / "calibration" / "setA" / "items_val.jsonl"):
        it = json.loads(line)
        if it["benchmark"] not in seen:
            seen.add(it["benchmark"])
            items.append(it)
    reqs = [{"request_id": it["item_id"],
             "messages": [{"role": "user", "content": bench_times.body([it]) + SUFFIX}],
             "meta": {"benchmark": it["benchmark"], "true_min": it["time_min"]}} for it in items]
    for m in MODELS:
        rows = coder.run_requests(reqs, model=m, run=RUN, prompt_version="bt_vE_single",
                                  params={"reasoning": {"effort": "low"}, "max_tokens": 6000},
                                  validate=validate, run_cap_usd=0.50,
                                  out=coder.ROOT / "coding" / "api_runs" / "smoke" / f"{m.replace('/', '__')}.jsonl")
        print(f"\n== {m}: {coder.summary(rows)}")
        for r in rows:
            p = r.get("parsed") or {}
            print(f"  {r['request_id']:<14} {r['benchmark']:<20} true {r['true_min']:>6} | est "
                  f"{p.get('estimate_min')} ({p.get('low_min')}–{p.get('high_min')}) | "
                  f"{r.get('model_returned')} via {r.get('provider')} | tokens {r.get('prompt_tokens')}/"
                  f"{r.get('completion_tokens')} (reasoning {r.get('reasoning_tokens')}) | "
                  f"${(r.get('usd') or 0):.5f}{' est' if r.get('cost_estimated') else ''} | "
                  f"tries {r.get('tries')} {r['problems'] or ''}")


if __name__ == "__main__":
    main()
