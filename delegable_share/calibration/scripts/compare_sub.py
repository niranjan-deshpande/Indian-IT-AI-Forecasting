"""Cheap iteration: compare prompt versions on the 70-item validation sub-sample
(calibration/setA/items_val_sub.jsonl) using one Sonnet coder (s1) and the GPT coder (t);
estimate = geometric mean of the two. Same measures as compare_versions.py.
  python3 -I calibration/scripts/compare_sub.py
"""
import glob, json, math, pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from compare_versions import BT, NAMES, truth

ROOT = pathlib.Path(__file__).resolve().parents[2]
V = {"A": ["validation", "setA_val"], "B": ["setA_val_B"], "C": ["setA_val_C"]}
V.update({r.name[4:]: [r.name] for r in sorted(BT.glob("sub_*")) if list((r / "s1").glob("batch*.json"))})
sub = {json.loads(l)["item_id"]: json.loads(l) for l in open(ROOT / "calibration/setA/items_val_sub.jsonl")}

def load(runs):
    per = {}
    for run in runs:
        for c in ("s1", "t"):
            for f in glob.glob(str(BT / run / c / "batch*.json")):
                for x in json.load(open(f)):
                    if str(x["item_id"]) in sub and isinstance(x.get("estimate_min"), (int, float)):
                        per.setdefault(str(x["item_id"]), {})[c] = x
    out = {}
    for i, p in per.items():
        if len(p) < 2:
            continue
        T = truth(sub[i])
        out[i] = (sub[i]["benchmark"], math.log(T), float(np.mean([math.log(x["estimate_min"]) for x in p.values()])),
                  float(np.mean([x["low_min"] <= T <= x["high_min"] for x in p.values()])),
                  float(np.mean([T > x["high_min"] for x in p.values()])),
                  sub[i].get("time_kind") == "point")
    return out

data = {v: load(r) for v, r in V.items()}
common = set.intersection(*(set(d) for d in data.values()))
src = sorted({sub[i]["benchmark"] for i in common})
f2 = lambda x: f"×{math.exp(x):.2f}"
def table(title, fn, extra=None):
    print(f"\n## {title}\n\n| Source | n | " + " | ".join(data) + " |\n|---|---|" + "---|" * len(data))
    for s in src + [None]:
        ids = [i for i in common if s is None or sub[i]["benchmark"] == s]
        print(f"| {NAMES.get(s, s) if s else 'All items'} | {len(ids)} | " + " | ".join(fn([d[i] for i in ids]) for d in data.values()) + " |")
    if extra:
        print(f"| {extra[0]} | | " + " | ".join(extra[1]([[d[i] for i in common if sub[i]['benchmark'] == s] for s in src]) for d in data.values()) + " |")
bias = lambda rs: float(np.median([r[2] - r[1] for r in rs]))
mae = lambda rs: float(np.median([abs(r[2] - r[1]) for r in rs]))
print(f"# Sub-sample comparison ({len(common)} items; one Sonnet coder + GPT coder)")
table("Estimate ÷ true time (median)", lambda rs: f2(bias(rs)),
      ("Spread across sources (factor)", lambda g: f2(np.std([bias(x) for x in g], ddof=1))))
table("Typical error (median absolute, factor)", lambda rs: f2(mae(rs)),
      ("Mean over sources", lambda g: f2(np.mean([mae(x) for x in g]))))
table("Correlation of logs", lambda rs: f"{np.corrcoef([r[1] for r in rs], [r[2] for r in rs])[0, 1]:.2f}")
table("Stretch (slope of truth on estimate)", lambda rs: f"{np.cov([r[2] for r in rs], [r[1] for r in rs])[0, 1] / np.var([r[2] for r in rs], ddof=1):.2f}")
pt = lambda rs: [r for r in rs if r[5]]
table("True time inside the range (target 80%)", lambda rs: f"{np.mean([r[3] for r in pt(rs)]):.0%}" if pt(rs) else "n/a")
table("True time above the range (target 10%)", lambda rs: f"{np.mean([r[4] for r in pt(rs)]):.0%}" if pt(rs) else "n/a")
