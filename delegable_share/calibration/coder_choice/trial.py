"""Coder-choice trial: six API models on the 70-item validation sub-sample (see PLAN.md).

  python3 delegable_share/calibration/coder_choice/trial.py run      # calls the API (cap $15)
  python3 delegable_share/calibration/coder_choice/trial.py score    # writes RESULTS.md

Rows: coding/api_runs/coder_choice/<model>__rep<k>.jsonl. Re-running `run` is free for items
already answered (cache).
"""
import itertools
import json
import math
import os
import pathlib
import random
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "calibration" / "scripts"))
os.environ["BT_PROMPT"] = "benchmark_times_vE.md"
import bench_times  # noqa: E402
import coder  # noqa: E402
from compare_versions import NAMES, truth  # noqa: E402

RUN = "coder_choice_2026-11-30"
CAP = 15.0
OUT = ROOT / "coding" / "api_runs" / "coder_choice"
MODELS = {  # OpenRouter id: reasoning effort (the provider's default, sent explicitly)
    "openai/gpt-6.2-sol": "medium",
    "openai/gpt-6.1-terra": "medium",
    "anthropic/claude-sonnet-5.5": "high",
    "anthropic/claude-haiku-5.5": "medium",
    "deepseek/deepseek-v4.1-flash": "high",
    "google/gemini-4-hydrogen": "medium",
}
SHORT = {"openai/gpt-6.2-sol": "Sol 6.2", "openai/gpt-6.1-terra": "Terra 6.1",
         "anthropic/claude-sonnet-5.5": "Sonnet 5.5", "anthropic/claude-haiku-5.5": "Haiku 5.5",
         "deepseek/deepseek-v4.1-flash": "DeepSeek 4.1F", "google/gemini-4-hydrogen": "Hydrogen"}
SUFFIX = ('\n\nThere is one item. Return one JSON object with the fields "item_id", "reasoning", '
          '"estimate_min", "low_min" and "high_min", and nothing else.')


def items():
    return [json.loads(l) for l in open(ROOT / "calibration" / "setA" / "items_val_sub.jsonl")]


def repeat_ids(its):
    ids = sorted(it["item_id"] for it in its)
    return set(random.Random(20261130).sample(ids, 20))


def validate(p):
    probs = [f"missing {k}" for k in ("estimate_min", "low_min", "high_min") if k not in p]
    if probs:
        return probs
    try:
        lo, est, hi = float(p["low_min"]), float(p["estimate_min"]), float(p["high_min"])
    except (TypeError, ValueError):
        return ["times are not numbers"]
    return [] if 0 < lo <= est <= hi else [f"need 0 < low <= estimate <= high, got {lo}, {est}, {hi}"]


def run():
    its = items()
    rep = repeat_ids(its)
    reqs = [{"request_id": it["item_id"],
             "messages": [{"role": "user", "content": bench_times.body([it]) + SUFFIX}],
             "meta": {"benchmark": it["benchmark"]}} for it in its]
    jobs = [(m, 0, reqs) for m in MODELS] + [(m, 1, [r for r in reqs if r["request_id"] in rep]) for m in MODELS]

    def go(job):
        m, k, rq = job
        rows = coder.run_requests(rq, model=m, run=RUN, prompt_version="bt_vE_single",
                                  params={"reasoning": {"effort": MODELS[m]}, "max_tokens": 16000},
                                  validate=validate, run_cap_usd=CAP, workers=6, replicate=k,
                                  out=OUT / f"{m.replace('/', '__')}__rep{k}.jsonl")
        return f"{SHORT[m]:<14} rep{k}: {coder.summary(rows)}"
    with ThreadPoolExecutor(len(jobs)) as ex:
        for line in ex.map(go, jobs):
            print(line)


# ---------------------------------------------------------------- scoring

def load():
    sub = {it["item_id"]: it for it in items()}
    est = {}
    for m in MODELS:
        for k in (0, 1):
            f = OUT / f"{m.replace('/', '__')}__rep{k}.jsonl"
            for r in (json.loads(l) for l in open(f)) if f.exists() else []:
                if r["ok"]:
                    est.setdefault((m, k), {})[r["request_id"]] = r
    return sub, est


def stats(sub, e):
    """e: {item_id: (est, low, high)} -> per-source and pooled measures."""
    out = {}
    srcs = sorted({sub[i]["benchmark"] for i in e})
    for s in srcs + [None]:
        ids = [i for i in e if s is None or sub[i]["benchmark"] == s]
        lr = [math.log(e[i][0] / truth(sub[i])) for i in ids]
        T = [math.log(truth(sub[i])) for i in ids]
        E = [math.log(e[i][0]) for i in ids]
        pts = [i for i in ids if sub[i].get("time_kind") == "point"]
        cov = [e[i][1] <= truth(sub[i]) <= e[i][2] for i in pts]
        above = [truth(sub[i]) > e[i][2] for i in pts]
        out[s] = dict(n=len(ids), level=statistics.median(lr), err=statistics.median(abs(x) for x in lr),
                      corr=statistics.correlation(T, E) if len(ids) > 2 else float("nan"),
                      cov=statistics.fmean(cov) if cov else None, above=statistics.fmean(above) if above else None)
    lv = [out[s]["level"] for s in srcs]
    out["spread"] = statistics.stdev(lv)
    out["mean_err"] = statistics.fmean(out[s]["err"] for s in srcs)
    return out


def score():
    sub, est = load()
    f = lambda x: f"×{math.exp(x):.2f}"  # noqa: E731
    cols = {SHORT[m]: {i: (float(r["parsed"]["estimate_min"]), float(r["parsed"]["low_min"]),
                           float(r["parsed"]["high_min"])) for i, r in est.get((m, 0), {}).items()}
            for m in MODELS}
    # reference: the earlier subagent run of version E (Sonnet subagent s1, Terra t)
    for c, name in (("s1", "old Sonnet subagent"), ("t", "old Terra (batched)")):
        ref = {}
        for fp in (ROOT / "coding" / "bench_times" / "sub_E" / c).glob("batch*.json"):
            for x in json.load(open(fp)):
                if str(x["item_id"]) in sub and isinstance(x.get("estimate_min"), (int, float)):
                    ref[str(x["item_id"])] = (x["estimate_min"], x["low_min"], x["high_min"])
        cols[name] = ref
    # medians of candidate trios (one model from each of three families)
    fam = {"openai": ["Sol 6.2", "Terra 6.1"], "anthropic": ["Sonnet 5.5", "Haiku 5.5"],
           "other": ["DeepSeek 4.1F", "Hydrogen"]}
    for trio in itertools.product(*fam.values()):
        ids = set.intersection(*(set(cols[t]) for t in trio))
        cols["median: " + " + ".join(trio)] = {
            i: tuple(statistics.median(cols[t][i][j] for t in trio) for j in range(3)) for i in ids}
    st = {c: stats(sub, e) for c, e in cols.items() if e}
    srcs = sorted({sub[i]["benchmark"] for i in sub})
    md = ["# Coder-choice trial: results", "",
          "Six API models on the 70-item validation sub-sample, prompt version E, one item per call. "
          "Measures and reading are fixed in `PLAN.md`. 'old' columns are the earlier subagent run of "
          "the same prompt on the same items (batched, Nov 2026). 'median' rows combine one model from each family.", ""]

    def table(title, fn, rowsfn=None):
        md.extend([f"## {title}", "", "| Coder | " + " | ".join(NAMES[s] + f" ({st[next(iter(st))][s]['n']})" for s in srcs) + " | All | " + (rowsfn[0] if rowsfn else "") + " |",
                   "|---|" + "---|" * (len(srcs) + 1 + bool(rowsfn))])
        for c, s_ in st.items():
            md.append(f"| {c} | " + " | ".join(fn(s_.get(s)) for s in srcs) + f" | {fn(s_[None])} |"
                      + (f" {rowsfn[1](s_)} |" if rowsfn else ""))
        md.append("")
    table("Level: estimate ÷ true time (median)", lambda x: f(x["level"]) if x else "",
          ("spread across sources", lambda s_: f(s_["spread"])))
    table("Typical error (median absolute, factor)", lambda x: f(x["err"]) if x else "",
          ("mean over sources", lambda s_: f(s_["mean_err"])))
    table("Correlation of logs", lambda x: f"{x['corr']:.2f}" if x else "")
    table("True time inside the stated range (point times only; target 80%)",
          lambda x: f"{x['cov']:.0%}" if x and x["cov"] is not None else "n/a")
    table("True time above the range (target 10%)",
          lambda x: f"{x['above']:.0%}" if x and x["above"] is not None else "n/a")
    # stability and practical
    md += ["## Stability and cost", "",
           "| Model | items ok (of 70) | repeat: median factor between calls (n) | re-sampled calls | output tokens per item (median) | cost per item (mean) | cost of trial |",
           "|---|---|---|---|---|---|---|"]
    for m in MODELS:
        a, b = est.get((m, 0), {}), est.get((m, 1), {})
        common = [i for i in b if i in a]
        stab = (statistics.median(abs(math.log(float(a[i]["parsed"]["estimate_min"]) / float(b[i]["parsed"]["estimate_min"])))
                                  for i in common) if common else float("nan"))
        allr = [json.loads(l) for k in (0, 1) for l in open(OUT / f"{m.replace('/', '__')}__rep{k}.jsonl")]
        usd = [r["usd"] or 0 for r in allr]
        md.append(f"| {SHORT[m]} | {len(a)} | {f(stab)} ({len(common)}) | {sum((r.get('tries') or 1) > 1 for r in allr)} of {len(allr)} | "
                  f"{statistics.median(r['completion_tokens'] or 0 for r in allr):.0f} | ${statistics.fmean(usd):.4f} | ${sum(usd):.2f} |")
    md += ["", f"Trial total: ${coder.spent(RUN):.2f}. Project total: ${coder.spent():.2f} of ${coder.PROJECT_CAP_USD:.0f}.", ""]
    (HERE / "RESULTS.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    {"run": run, "score": score}[sys.argv[1]]()
