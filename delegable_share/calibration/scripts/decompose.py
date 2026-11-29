"""Free analyses on existing validation runs: how much of the error is level by source / by Jira
site vs item-level, and how well a cheap coder pair (s1 + t) tracks the three-coder median.
  python3 -I calibration/scripts/decompose.py
"""
import glob, json, math, pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from compare_versions import BT, VERSIONS, truth

def per_coder(runs):
    out = {}
    for run in runs:
        d = BT / run
        items = json.loads((d / "items.json").read_text())
        excl = set(json.loads((d / "exclude.json").read_text())["ids"]) if (d / "exclude.json").exists() else set()
        for c in ("s1", "s2", "t"):
            for f in glob.glob(str(d / c / "batch*.json")):
                for x in json.load(open(f)):
                    i = str(x["item_id"])
                    if i in items and i not in excl and isinstance(x.get("estimate_min"), (int, float)):
                        out.setdefault(i, {"b": items[i]["benchmark"], "T": math.log(truth(items[i])), "it": items[i]})[c] = math.log(x["estimate_min"])
    return out

mae = lambda v: math.exp(np.median(np.abs(v)))
for v, runs in VERSIONS.items():
    P = per_coder(runs)
    full = {i: p for i, p in P.items() if all(c in p for c in ("s1", "s2", "t"))}
    print(f"\n== {v}: {len(full)} items")
    for name, f in [("median3", lambda p: np.median([p["s1"], p["s2"], p["t"]])), ("s1+t geo", lambda p: (p["s1"] + p["t"]) / 2),
                    ("s1", lambda p: p["s1"]), ("s2", lambda p: p["s2"]), ("t", lambda p: p["t"])]:
        line = []
        for s in sorted({p["b"] for p in full.values()}):
            e = np.array([f(p) - p["T"] for p in full.values() if p["b"] == s])
            line.append(f"{s[:8]} x{math.exp(np.median(e)):.2f}/{mae(e):.2f}")
        print(f"  {name:9s} " + "  ".join(line))
    if v.startswith("A"):
        E = {i: np.median([p["s1"], p["s2"], p["t"]]) - p["T"] for i, p in full.items()}
        allv = np.array(list(E.values()))
        print("  typical error raw x%.2f" % mae(allv))
        # known source level (leave-one-out median within source)
        def loo(groups):
            r = []
            for g in groups.values():
                g = np.array(g)
                for k in range(len(g)):
                    r.append(g[k] - np.median(np.delete(g, k)) if len(g) > 1 else g[k])
            return np.array(r)
        bysrc = {}
        for i, p in full.items(): bysrc.setdefault(p["b"], []).append(E[i])
        print("  if source level known (LOO): x%.2f" % mae(loo(bysrc)))
        bysite = {}
        for i, p in full.items():
            key = p["b"] + ("/" + i.split("-")[0] if p["b"] == "jira_issue" else "")
            bysite.setdefault(key, []).append(E[i])
        print("  if source + Jira project level known (LOO): x%.2f" % mae(loo(bysite)))
        j = {k: v for k, v in bysite.items() if k.startswith("jira")}
        print("  Jira only: raw x%.2f, project level known x%.2f" % (mae(np.concatenate([np.array(x) for x in j.values()])), mae(loo(j))))
        print("  Jira projects:", {k: (len(x), round(math.exp(np.median(x)), 2)) for k, x in j.items()})
