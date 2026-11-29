"""Compare prompt versions on the Set A validation items, by source.

  python3 -I calibration/scripts/compare_versions.py      (from delegable_share/)

Success measures (fixed 2026-11-16 before versions B and C were run), all judged by source:
  1. level: estimate / truth (median) closer to 1, and less different across sources
     (sd of the sources' log ratios);
  2. typical error: median absolute log error, uncorrected, lower;
  3. no source clearly worse;
  4. ranges: share of items whose true time lies inside the coder's range closer to 80%.
Also shown: correlation of logs and the stretch (slope of log truth on log estimate).
Estimate = median of the three coders. Range coverage is per coder, then averaged.
"""
import csv
import glob
import json
import math
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
BT = ROOT / "coding" / "bench_times"
VERSIONS = {"A (current)": ["validation", "setA_val"], "B": ["setA_val_B"], "C": ["setA_val_C"]}
NAMES = {"jira_issue": "Jira issues", "metr_hcast": "METR tasks", "swe-bench-verified": "SWE-bench Verified",
         "terminal-bench-2.0": "Terminal-Bench 2", "vals_finance_agent": "Finance questions"}


def truth(it):
    if it.get("time_min"):
        return float(it["time_min"])
    lo = float(it["bucket_lo_min"]) or 5.0
    hi = float(it["bucket_hi_min"]) if it["bucket_hi_min"] else 480.0
    return math.sqrt(lo * hi)


def load(runs):
    rows = {}
    for run in runs:
        d = BT / run
        items = json.loads((d / "items.json").read_text())
        excl = set(json.loads((d / "exclude.json").read_text())["ids"]) if (d / "exclude.json").exists() else set()
        per = {}
        for c in ("s1", "s2", "t"):
            for f in glob.glob(str(d / c / "batch*.json")):
                for x in json.load(open(f)):
                    per.setdefault(str(x["item_id"]), {})[c] = x
        for iid, it in items.items():
            # a coder may decline an item (null estimate); keep items with at least two estimates
            ok = {c: x for c, x in per.get(iid, {}).items() if isinstance(x.get("estimate_min"), (int, float))}
            if iid in excl or len(ok) < 2:
                continue
            per[iid] = ok
            T = truth(it)
            est = float(np.median([float(per[iid][c]["estimate_min"]) for c in per[iid]]))
            cov = [float(x["low_min"]) <= T <= float(x["high_min"]) for x in per[iid].values()]
            wid = [math.log(float(x["high_min"]) / max(float(x["low_min"]), 0.1)) for x in per[iid].values()]
            rows[iid] = (it["benchmark"], math.log(T), math.log(est), np.mean(cov), np.median(wid),
                         it.get("time_kind") == "point")
    return rows


def stats(rs):
    T = np.array([r[1] for r in rs]); E = np.array([r[2] for r in rs])
    pt = [r for r in rs if r[5]]
    return dict(n=len(rs), bias=float(np.median(E - T)), mae=float(np.median(np.abs(E - T))),
                r=float(np.corrcoef(T, E)[0, 1]),
                stretch=float(np.cov(E, T, ddof=1)[0, 1] / np.var(E, ddof=1)),
                cov=float(np.mean([r[3] for r in pt])) if pt else float("nan"),
                wid=float(np.median([r[4] for r in rs])))


def main():
    data = {v: load(runs) for v, runs in VERSIONS.items() if all((BT / r / "s1").exists() for r in runs)}
    common = set.intersection(*(set(d) for d in data.values()))
    src = sorted({r[0] for r in data["A (current)"].values()})
    out = [f"# Prompt versions on Set A validation ({len(common)} items coded by all versions)", ""]
    res = {v: {s: stats([d[i] for i in common if d[i][0] == s]) for s in src} for v, d in data.items()}
    allr = {v: stats([d[i] for i in common]) for v, d in data.items()}
    for key, title, fmt in [("bias", "Estimate ÷ true time (median)", lambda x: f"×{math.exp(x):.2f}"),
                            ("mae", "Typical error (median absolute, as a factor)", lambda x: f"×{math.exp(x):.2f}"),
                            ("r", "Correlation of logs", lambda x: f"{x:.2f}"),
                            ("stretch", "Stretch (slope of truth on estimate)", lambda x: f"{x:.2f}"),
                            ("cov", "Share of true times inside the coder's range", lambda x: "n/a" if x != x else f"{x:.0%}"),
                            ("wid", "Width of the range (high ÷ low, median)", lambda x: f"×{math.exp(x):.1f}")]:
        out += [f"## {title}", "", "| Source | n | " + " | ".join(data) + " |", "|---|---|" + "---|" * len(data)]
        for s in src:
            out.append(f"| {NAMES.get(s, s)} | {res[next(iter(data))][s]['n']} | " + " | ".join(fmt(res[v][s][key]) for v in data) + " |")
        out.append(f"| All items | {len(common)} | " + " | ".join(fmt(allr[v][key]) for v in data) + " |")
        if key == "bias":
            out.append("| Spread across sources (sd of log ratio, as a factor) | | " +
                       " | ".join(f"×{math.exp(np.std([res[v][s]['bias'] for s in src], ddof=1)):.2f}" for v in data) + " |")
        if key == "mae":
            out.append("| Mean over sources | | " +
                       " | ".join(f"×{math.exp(np.mean([res[v][s]['mae'] for s in src])):.2f}" for v in data) + " |")
        out.append("")
    text = "\n".join(out)
    (ROOT / "calibration" / "setA" / "VERSIONS.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
