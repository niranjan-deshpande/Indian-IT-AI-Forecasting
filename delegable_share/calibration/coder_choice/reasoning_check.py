"""Reasoning check: Sonnet 5.5 and Sol 6.2 at effort xhigh on the trial's 20 repeat items (PLAN.md addendum).

  python3 delegable_share/calibration/coder_choice/reasoning_check.py run
  python3 delegable_share/calibration/coder_choice/reasoning_check.py score   # writes REASONING.md
"""
import json
import math
import pathlib
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import trial  # noqa: E402
from trial import bench_times, coder, truth  # noqa: E402

MODELS = ["anthropic/claude-sonnet-5.5", "openai/gpt-6.2-sol"]
OUT = trial.OUT


def path(m, tag):
    return OUT / f"{m.replace('/', '__')}__{tag}.jsonl"


def run():
    its = trial.items()
    rep = trial.repeat_ids(its)
    reqs = [{"request_id": it["item_id"],
             "messages": [{"role": "user", "content": bench_times.body([it]) + trial.SUFFIX}],
             "meta": {"benchmark": it["benchmark"]}} for it in its if it["item_id"] in rep]
    for m in MODELS:
        rows = coder.run_requests(reqs, model=m, run=trial.RUN, prompt_version="bt_vE_single",
                                  params={"reasoning": {"effort": "xhigh"}, "max_tokens": 16000},
                                  validate=trial.validate, run_cap_usd=trial.CAP, workers=6,
                                  out=path(m, "xhigh"))
        print(f"{trial.SHORT[m]}: {coder.summary(rows)}")


def load(f):
    return {r["request_id"]: r for r in map(json.loads, open(f)) if r["ok"]}


def score():
    sub = {it["item_id"]: it for it in trial.items()}
    f = lambda x: f"×{math.exp(x):.2f}"  # noqa: E731
    md = ["# Reasoning check: default effort vs xhigh (20 repeat items)", "",
          "Plan and reading rule: `PLAN.md`, addendum. Same prompt and items as the trial; "
          "'default' is the trial's first call (Sonnet effort high, Sol medium).", "",
          "| Model | setting | reasoning tokens (median) | level | typical error | range coverage (point times) | cost per item |",
          "|---|---|---|---|---|---|---|"]
    shifts = []
    for m in MODELS:
        x = load(path(m, "xhigh"))
        d0 = load(path(m, "rep0"))
        d1 = load(path(m, "rep1"))
        ids = sorted(x)
        for tag, src in (("default", d0), ("xhigh", x)):
            lr = [math.log(float(src[i]["parsed"]["estimate_min"]) / truth(sub[i])) for i in ids]
            pts = [i for i in ids if sub[i].get("time_kind") == "point"]
            cov = statistics.fmean(float(src[i]["parsed"]["low_min"]) <= truth(sub[i]) <= float(src[i]["parsed"]["high_min"]) for i in pts)
            md.append(f"| {trial.SHORT[m]} | {tag} | {statistics.median(src[i].get('reasoning_tokens') or 0 for i in ids):.0f} | "
                      f"{f(statistics.median(lr))} | {f(statistics.median(abs(v) for v in lr))} | {cov:.0%} ({len(pts)}) | "
                      f"${statistics.fmean(src[i]['usd'] or 0 for i in ids):.4f} |")
        sx = [math.log(float(x[i]["parsed"]["estimate_min"]) / float(d0[i]["parsed"]["estimate_min"])) for i in ids]
        sr = [math.log(float(d1[i]["parsed"]["estimate_min"]) / float(d0[i]["parsed"]["estimate_min"])) for i in ids if i in d1]
        shifts.append(f"| {trial.SHORT[m]} | {f(statistics.median(abs(v) for v in sx))} | {f(statistics.median(sx))} | "
                      f"{sum(abs(v) > math.log(1.5) for v in sx)} of {len(sx)} | {f(statistics.median(abs(v) for v in sr))} |")
    md += ["", "## How far reasoning moves each estimate", "",
           "| Model | median factor, xhigh vs default | median signed ratio | items moved by more than ×1.5 | two default calls (for comparison) |",
           "|---|---|---|---|---|", *shifts, "",
           f"Project total: ${coder.spent():.2f} of ${coder.PROJECT_CAP_USD:.0f}.", ""]
    (trial.HERE / "REASONING.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    {"run": run, "score": score}[sys.argv[1]]()
