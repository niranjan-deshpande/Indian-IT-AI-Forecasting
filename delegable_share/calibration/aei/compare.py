"""Exploratory: do our delegable share (D) and net saving (S) line up with the Anthropic Economic
Index (release 2026-06-26, April and May 2026, global), and do they add anything to Eloundou et al.?

  python3 -I calibration/aei/compare.py        (from delegable_share/)

Unit: O*NET task. Our D and S are the base-scenario values averaged over a task's work items.
Index outcomes are averaged over the two months. Tasks not listed in the Index are treated as zero
usage (the Index drops tasks below its privacy threshold). Confidence intervals: bootstrap that
resamples whole occupations (2,000 draws). Nothing here was fixed in advance except the primary
outcome (automation share on Claude.ai).
"""
import pathlib
import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "calibration" / "aei"
RNG = np.random.default_rng(20261117)

# ---- ours
its, fe, tk = [], [], []
for run, tasks in [("bpo_v1", "bpo"), ("comp_v1", "comparison"), ("more_v1", "more"), ("pilot_v4c", "pilot")]:
    d = pd.read_csv(ROOT / "coding/stage2" / run / "delegable/items.csv")
    its.append(d[d.scenario == "base"].assign(run=run))
    fe.append(pd.read_csv(ROOT / "coding/stage2" / run / "features.csv", dtype={"task_id": str}))
    tk.append(pd.read_csv(ROOT / "data" / f"{tasks}_tasks.csv", dtype={"task_id": str}))
its = pd.concat(its).drop_duplicates("item_id"); fe = pd.concat(fe).drop_duplicates("item_id"); tk = pd.concat(tk).drop_duplicates("task_id")
# physical, interpersonal and no-deliverable tasks have D = S = 0 and no coded length; keep them
its["task_id"] = its.item_id.astype(str).str.extract(r"^(\d+)")[0]
its = its.merge(fe[["item_id", "length_p50"]], on="item_id", how="left")
its["onetsoc_code"] = its.task_id.map(tk.set_index("task_id").onetsoc_code)
its["inscope"] = (~its.type.isin(["PHYSICAL", "INTERPERSONAL", "NO_DELIVERABLE"])).astype(float)
its["loglen"] = np.log(its.length_p50)
ours = its.groupby("task_id").agg(D=("D", "mean"), S=("S", "mean"), pi=("pi_at_p50", "mean"), inscope=("inscope", "max"), loglen=("loglen", "mean"),
                                  occ=("occupation", "first"), soc=("onetsoc_code", "first"), w=("weight", "first")).reset_index()
ours = ours.merge(tk[["task_id", "el_human_beta", "el_gpt4_beta", "el_gpt4_automation_score"]], on="task_id", how="left")

# ---- Index
def index(name):
    g = pd.read_csv(OUT / f"{name}_tasks.csv", dtype={"node_external_id": str})
    return g.pivot_table(index="node_external_id", columns="metric_id", values="value", aggfunc="mean")
ai, api = index("aei_claude_ai"), index("aei_1p_api")
for tag, x in [("ai", ai), ("api", api)]:
    m = ours.task_id.map
    ours[f"listed_{tag}"] = ours.task_id.isin(x.index).astype(float)
    ours[f"use_{tag}"] = m(x["pct"]).fillna(0)
    ours[f"auto_{tag}"] = m(x["collaboration_bucket_automation_pct"])
    ours[f"directive_{tag}"] = m(x["collaboration_directive_pct"])
    ours[f"autonomy_{tag}"] = m(x["ai_autonomy_mean"])
    ours[f"htime_{tag}"] = m(x["human_only_time_mean"])
ours.to_csv(OUT / "tasks_joined.csv", index=False)

PRED = {"D": "Our delegable share D", "S": "Our net saving S", "inscope": "Our in-scope flag only", "el_human_beta": "Eloundou β (human labels)",
        "el_gpt4_beta": "Eloundou β (GPT-4 labels)"}
OUTC = {"auto_ai": "Automation share of use, Claude.ai (primary)", "directive_ai": "Directive share of use, Claude.ai",
        "autonomy_ai": "AI autonomy score, Claude.ai", "listed_ai": "Task appears in the Index, Claude.ai",
        "use_ai": "Share of all use, Claude.ai", "auto_api": "Automation share of use, API",
        "listed_api": "Task appears in the Index, API", "use_api": "Share of all use, API"}

def boot(df, f, B=2000):
    occs = df.occ.unique(); groups = {o: df[df.occ == o] for o in occs}
    v = []
    for _ in range(B):
        s = pd.concat([groups[o] for o in RNG.choice(occs, len(occs))])
        try: v.append(f(s))
        except Exception: pass
    return np.nanpercentile(v, 2.5), np.nanpercentile(v, 97.5)

def rho(a, b): return spearmanr(a, b).statistic
def r2(df, y, xs):
    Y = rankdata(df[y]); X = np.column_stack([np.ones(len(df))] + [rankdata(df[x]) for x in xs])
    res = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
    return 1 - res.var() / Y.var()

L = [f"# Economic Index comparison (exploratory, {pd.Timestamp.now():%Y-%m-%d})", "",
     f"Tasks with our D and S: {len(ours)} in {ours.occ.nunique()} occupations. Listed in the Index: "
     f"{int(ours.listed_ai.sum())} (Claude.ai), {int(ours.listed_api.sum())} (API). With an automation share: "
     f"{ours.auto_ai.notna().sum()} (Claude.ai), {ours.auto_api.notna().sum()} (API).", "",
     "## Rank correlation with each Index outcome (95% CI, bootstrap over occupations)", "",
     "| Outcome | n | " + " | ".join(PRED.values()) + " |", "|---|---|" + "---|" * len(PRED)]
rows = []
for y, yn in OUTC.items():
    df = ours.dropna(subset=[y] + list(PRED))
    cells = []
    for x in PRED:
        r = rho(df[x], df[y]); lo, hi = boot(df, lambda s: rho(s[x], s[y]))
        cells.append(f"{r:.2f} ({lo:.2f} to {hi:.2f})"); rows.append((y, x, r, lo, hi))
    L.append(f"| {yn} | {len(df)} | " + " | ".join(cells) + " |")
L += ["", "## Does our measure add to Eloundou's? (share of rank variance explained)", "",
      "| Outcome | n | Eloundou β only (both versions) | plus our D and S | gain (95% CI) | D and S only | plus Eloundou | gain (95% CI) |", "|---|---|---|---|---|---|---|---|"]
EL, US = ["el_human_beta", "el_gpt4_beta"], ["D", "S"]
for y, yn in OUTC.items():
    df = ours.dropna(subset=[y] + list(PRED))
    a, b, c = r2(df, y, EL), r2(df, y, EL + US), r2(df, y, US)
    g1 = boot(df, lambda s: r2(s, y, EL + US) - r2(s, y, EL)); g2 = boot(df, lambda s: r2(s, y, EL + US) - r2(s, y, US))
    L.append(f"| {yn} | {len(df)} | {a:.3f} | {b:.3f} | {b - a:+.3f} ({g1[0]:+.3f} to {g1[1]:+.3f}) | {c:.3f} | {b:.3f} | {b - c:+.3f} ({g2[0]:+.3f} to {g2[1]:+.3f}) |")

# inputs: our task length vs the Index's "human only time" (hours, Claude-coded)
df = ours.dropna(subset=["htime_ai", "loglen"]); df = df[df.htime_ai > 0]
r = rho(df.loglen, df.htime_ai); lo, hi = boot(df, lambda s: rho(s.loglen, s.htime_ai))
ratio = np.exp(df.loglen) / (df.htime_ai * 60)
L += ["", "## An input: our task length against the Index's time without AI", "",
      f"{len(df)} tasks. Rank correlation {r:.2f} ({lo:.2f} to {hi:.2f}). Our median work-item length is "
      f"{np.exp(df.loglen).median():.0f} min; the Index's median is {df.htime_ai.median() * 60:.0f} min "
      f"(assuming its unit is hours). Median of ours ÷ theirs: ×{ratio.median():.2f}. Both are LLM estimates, "
      "and ours is the length of one work item while theirs is the time for what the user asked Claude to do."]

# occupation level
ours["wD"], ours["wS"], ours["wB"] = ours.D * ours.w, ours.S * ours.w, ours.el_human_beta * ours.w
o = ours.groupby(["soc", "occ"]).agg(w=("w", "sum"), wD=("wD", "sum"), wS=("wS", "sum"), wB=("wB", "sum"),
                                     use_ai=("use_ai", "sum"), use_api=("use_api", "sum"), n=("task_id", "count")).reset_index()
for k in "DSB": o[k] = o["w" + k] / o.w
for tag in ("ai", "api"):
    u = ours.dropna(subset=[f"auto_{tag}"]).assign(a=lambda d: d[f"auto_{tag}"] * d[f"use_{tag}"].clip(lower=0.005), u=lambda d: d[f"use_{tag}"].clip(lower=0.005))
    o[f"auto_{tag}"] = o.soc.map(u.groupby("soc").a.sum() / u.groupby("soc").u.sum())
o.to_csv(OUT / "occupations_joined.csv", index=False)
L += ["", f"## Occupation level ({len(o)} occupations; importance-weighted means; rank correlations, no CI)", "",
      "| Outcome | n | D | S | Eloundou β (human) |", "|---|---|---|---|---|"]
for y, yn in [("use_ai", "Share of all Claude.ai use on the occupation's tasks"), ("use_api", "Share of all API use on the occupation's tasks"),
              ("auto_ai", "Automation share, Claude.ai (use-weighted)"), ("auto_api", "Automation share, API (use-weighted)")]:
    q = o.dropna(subset=[y])
    L.append(f"| {yn} | {len(q)} | " + " | ".join(f"{rho(q[k], q[y]):.2f}" for k in "DSB") + " |")
L += ["", f"Rank correlation between our measures and Eloundou's across tasks: D {rho(*ours[["D","el_human_beta"]].dropna().values.T):.2f}, "
      f"S {rho(*ours[["S","el_human_beta"]].dropna().values.T):.2f} (human β); D {rho(*ours[["D","el_gpt4_beta"]].dropna().values.T):.2f}, S {rho(*ours[["S","el_gpt4_beta"]].dropna().values.T):.2f} (GPT-4 β)."]
(OUT / "RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
pd.DataFrame(rows, columns=["outcome", "pred", "r", "lo", "hi"]).to_csv(OUT / "correlations.csv", index=False)
