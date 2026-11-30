"""Delegable share D and net saving S per work item and per occupation (SPEC §2 with DECISIONS changes).

  python3 delegable_share/scripts/delegable.py <stage2_run> [units_csv]

units_csv is relative to delegable_share/ and defaults to the pilot's table
(coding/stage1/v2_final/units_final.csv); for the other runs pass
coding/stage1/<run>_final/units_final.csv.

Per coded item (DISCRETE or LIVE_SERVICE):
  item lengths ~ lognormal fitted to the coded p10/p50/p90 (percentiles across items, so the
  hours-weighted density g(h) is lognormal(mu + sigma^2, sigma));
  pi(h) = rho_b * sigma(beta * [ln H_b - ln(m h)]), H_b from benchmarks/horizons.csv
  (column H_today_min: aligned to TODAY by horizons.py); rho_b = 1 in the base case, 0.5 for
  benchmarks graded by tests or state in the second headline case;
  DISCRETE:      delegate if pi (1-kappa) h > a + b h                       (a, b: item's review line)
                 D = share of g's hours where the rule holds; S = expected net hours saved
                 (gain minus review) over those hours, as a share of all of g's hours.
  LIVE_SERVICE:  pass or fail for the kind of work as a whole (DECISIONS 2026-11-30). The
                 agent's average success over conversations, pibar = mean of pi(h) under the
                 count-weighted lognormal(mu, sigma), must reach the bar (the human success rate
                 less 5 points; until that rate is coded, a fixed bar of 85%, varied to 80% and
                 90%). rho is not applied. If it passes, D = 1 and S = hours-weighted mean of
                 pi(h)(1-kappa): only successful conversations save time. If not, D = S = 0.
  S_noAI = kappa + S: the saving against a worker with no AI (kept work saves kappa h,
  delegated work kappa h plus the delegation saving), as a share of unassisted hours.
INTERPERSONAL, PHYSICAL, NO_DELIVERABLE: D = S = S_noAI = 0. Best match "none", a best match
rated "none" by the coders, or a benchmark without a horizon: undetermined (reported as
uncovered weight, not filled).

Outputs in coding/stage2/<run>/delegable/: items.csv (every scenario), RESULTS.md, and
timeline.csv (occupation S and D from 24 months before TODAY to 12 months after, base and
rho-0.5 cases).
"""
import csv
import math
import pathlib
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[1]
M = {"low": 1.0, "medium": 3.0, "high": 10.0}
BASE = dict(hcol="H_today_min", months_ahead=0, variant="base", beta=0.84, rho_tests=1.0, live_bar=0.85, fallback=False)
SCENARIOS = {
    "base": {},
    "base, rho 0.5 (tests/state)": dict(rho_tests=0.5),
    "beta 0.6": dict(variant="beta_lo", beta=0.60),
    "beta 1.0": dict(variant="beta_hi", beta=1.00),
    "live bar 80%": dict(live_bar=0.80),
    "live bar 90%": dict(live_bar=0.90),
    "fill from 2nd match": dict(fallback=True),
    "latest observed H (no date alignment)": dict(hcol="H_now_min"),
    "+12 months (pooled trend)": dict(months_ahead=12),
}
NGRID = 401
TODAY = "2026-11-10"  # snapshot date; must equal horizons.py --today (its default), which aligns H_today_min to it


def lognormal_fit(p10, p50, p90):
    mu = math.log(p50)
    sd = (math.log(p90) - math.log(p10)) / (2 * 1.2815516)
    return mu, max(sd, 0.05)


def item_D(f, H, rho, p):
    mu, sd = lognormal_fit(float(f["length_p10"]), float(f["length_p50"]), float(f["length_p90"]))
    mh = mu + sd * sd                      # hours-weighted
    a, b = float(f["review_a"]), float(f["review_b"])
    kap, m = float(f["kappa"]), M.get(f["context"], 3.0)
    live = f["type"] == "LIVE_SERVICE"
    if live:
        rho = 1.0  # the deployment test uses the benchmark's own grading (DECISIONS 2026-11-30)
    lnH = math.log(H)
    pi_at = lambda lnh: rho / (1 + math.exp(-p["beta"] * (lnH - lnh - math.log(m))))  # noqa: E731
    p50 = float(f["length_p50"])
    pi50 = pi_at(math.log(p50))
    tot = dsum = ssum = 0.0
    band = []
    if live:
        # z runs over the same standard-normal grid; the count-weighted density is centred on mu,
        # the hours-weighted one on mu + sigma^2.
        cnt = pibar = 0.0
        for k in range(NGRID):
            z = -4 + 8 * k / (NGRID - 1)
            w = math.exp(-z * z / 2)
            cnt += w
            pibar += w * pi_at(mu + sd * z)
            tot += w
            ssum += w * pi_at(mh + sd * z) * (1 - kap)
        pibar /= cnt
        if pibar >= p["live_bar"]:
            return 1.0, ("", ""), pi50, ssum / tot, pibar
        return 0.0, ("", ""), pi50, 0.0, pibar
    for k in range(NGRID):
        z = -4 + 8 * k / (NGRID - 1)
        w = math.exp(-z * z / 2)
        lnh = mh + sd * z
        h = math.exp(lnh)
        pi = pi_at(lnh)
        gain = pi * (1 - kap) * h
        cost = a + b * h
        tot += w
        if gain > cost:
            dsum += w
            ssum += w * (gain - cost) / h
            band.append(h)
    return (dsum / tot, (round(min(band), 1), round(max(band), 1)) if band else ("", ""),
            pi50, ssum / tot, "")


def pick_benchmark(mt, hzv, fallback):
    """The benchmark an item is scored against, or None (uncovered). The best match counts only
    if the coders rated it good or partial; with fallback, the second match fills in."""
    cands = [mt["best"]] if mt.get("best_match", "partial") in ("good", "partial") else []
    if fallback:
        cands.append(mt["second"])
    return next((c for c in cands if c and c != "none" and c in hzv), None)


def main():
    run = sys.argv[1]
    units = ROOT / (sys.argv[2] if len(sys.argv) > 2 else "coding/stage1/v2_final/units_final.csv")
    d = ROOT / "coding" / "stage2" / run
    feats = {r["item_id"]: r for r in csv.DictReader(open(d / "features.csv"))}
    match = {r["item_id"]: r for r in csv.DictReader(open(d / "matches_final.csv"))}
    hz = defaultdict(dict)
    for r in csv.DictReader(open(ROOT / "benchmarks" / "horizons.csv")):
        hz[r["variant"]][r["benchmark"]] = r
    items = list(csv.DictReader(open(units)))
    out, agg = [], defaultdict(lambda: defaultdict(float))
    for sname, over in SCENARIOS.items():
        p = {**BASE, **over}
        for u in items:
            iid = u["task_id"] + u["part_id"]
            w, ts = float(u["weight"]), float(u["time_share"])
            row = {"scenario": sname, "item_id": iid, "occupation": u["occupation_title"],
                   "type": u["type"], "work_item": u["work_item"], "weight": w, "benchmark": "",
                   "H_min": "", "rho": "", "pi_at_p50": "", "pibar_live": "", "D": "", "S": "", "S_noAI": "",
                   "band_lo_min": "", "band_hi_min": ""}
            if u["type"] in ("DISCRETE", "LIVE_SERVICE"):
                f, mt = feats[iid], match[iid]
                bm = pick_benchmark(mt, hz[p["variant"]], p["fallback"])
                if bm:
                    h = hz[p["variant"]][bm]
                    rho = p["rho_tests"] if h["grading"] in ("tests", "state") else 1.0
                    rho = 1.0 if u["type"] == "LIVE_SERVICE" else rho
                    Hval = float(h[p["hcol"]]) * 2 ** (p["months_ahead"] / float(h["pooled_doubling_months"]))
                    D, band, pi50, S, pibar = item_D(f, Hval, rho, p)
                    row.update(benchmark=bm, H_min=round(Hval, 1), rho=rho, pi_at_p50=round(pi50, 3),
                               pibar_live=round(pibar, 3) if pibar != "" else "",
                               D=round(D, 4), S=round(S, 4), S_noAI=round(float(f["kappa"]) + S, 4),
                               band_lo_min=band[0], band_hi_min=band[1])
                elif mt["best"] not in ("", "none") and mt.get("best_match") == "none":
                    row.update(benchmark=mt["best"] + " (rated none)")
                else:
                    row.update(benchmark=mt["best"] + " (no horizon)")
            else:
                row["D"] = row["S"] = row["S_noAI"] = 0.0
            out.append(row)
            g = agg[(sname, u["occupation_title"])]
            g["w"] += w
            g["eq"] += ts
            if row["D"] == "":
                g["w_unc"] += w
            else:
                g["wD"] += w * row["D"]
                g["wS"] += w * row["S"]
                g["wS0"] += w * row["S_noAI"]
                g["w_det"] += w
                g["eqD"] += ts * row["D"]
                g["eq_det"] += ts
                if u["type"] == "LIVE_SERVICE":
                    g["wD_live"] += w * row["D"]
    od = d / "delegable"
    od.mkdir(exist_ok=True)
    with open(od / "items.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(out[0]))
        wr.writeheader()
        wr.writerows(out)
    occs = sorted({u["occupation_title"] for u in items})
    md = [f"# Delegable shares — {run}", "",
          "D̄ = importance-weighted mean of D over items with a horizon (interpersonal, physical and "
          "no-deliverable items count as 0). Uncovered = share of weight whose matched benchmark has "
          "no horizon (or no match, or a match the coders rated none); it is excluded, not filled. "
          "S = expected net hours saved by delegating, against a worker assisted by AI (gain minus "
          "review; for live items, which pass or fail as a kind of work, the hours of successful "
          "conversations), as a share of unassisted hours. S0 = the saving against a worker with no "
          "AI (κ + S on scored work).", "",
          "Headline measure: S; D alongside. Headline rows: the first two (ρ = 1, and ρ = 0.5 for benchmarks graded by tests or state "
          "checks). Other rows vary one setting from the first row.", "",
          "| Scenario | " + " | ".join(occs) + " |", "|---|" + "---|" * len(occs)]
    for sname in SCENARIOS:
        cells = []
        for o in occs:
            g = agg[(sname, o)]
            dbar = g["wD"] / g["w_det"] if g["w_det"] else float("nan")
            cells.append(f"S {g['wS'] / g['w_det']:.0%} · S0 {g['wS0'] / g['w_det']:.0%} · D {dbar:.0%} (eq D {g['eqD'] / g['eq_det']:.0%}; "
                         f"unc {g['w_unc'] / g['w']:.0%})" if g["w_det"] else "n/a")
        md.append(f"| {sname} | " + " | ".join(cells) + " |")
    md += ["", "## Items (base scenario)", "",
           "| item | type | work item | w | benchmark | H (min) | π at p50 (live: π̄) | D | S | S0 | delegated lengths (min) |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        if r["scenario"] == "base" and r["type"] in ("DISCRETE", "LIVE_SERVICE"):
            md.append(f"| {r['item_id']} | {r['type'][:4]} | {r['work_item'][:60]} | {r['weight']:.2f} | "
                      f"{r['benchmark']} | {r['H_min']} | {r['pi_at_p50']}{' (π̄ ' + str(r['pibar_live']) + ')' if r['pibar_live'] != '' else ''} | "
                      f"{r['D']} | {r['S']} | {r['S_noAI']} | "
                      f"{r['band_lo_min']}–{r['band_hi_min']} |")
    (od / "RESULTS.md").write_text("\n".join(md) + "\n")
    # Timeline: occupation S and D at monthly offsets from today (-24 to +12), moving every
    # benchmark's horizon along the pooled trend. Base and the rho-0.5 case only.
    import datetime as dt
    today = dt.date.fromisoformat(TODAY)
    tl = []
    for sname in ("base", "base, rho 0.5 (tests/state)"):
        p0 = {**BASE, **SCENARIOS[sname]}
        for mo in range(-24, 13):
            g = defaultdict(lambda: defaultdict(float))
            for u in items:
                iid, w = u["task_id"] + u["part_id"], float(u["weight"])
                o = g[u["occupation_title"]]
                if u["type"] not in ("DISCRETE", "LIVE_SERVICE"):
                    o["w"] += w
                    continue
                f, mt = feats[iid], match[iid]
                bm = pick_benchmark(mt, hz[p0["variant"]], False)
                if not bm:
                    continue
                h = hz[p0["variant"]][bm]
                rho = p0["rho_tests"] if h["grading"] in ("tests", "state") else 1.0
                Hval = float(h[p0["hcol"]]) * 2 ** (mo / float(h["pooled_doubling_months"]))
                D, _, _, S, _ = item_D(f, Hval, rho, p0)
                o["w"] += w
                o["wD"] += w * D
                o["wS"] += w * S
                o["wS0"] += w * (float(f["kappa"]) + S)
            date = (today + dt.timedelta(days=round(mo * 30.44))).isoformat()
            for occ, o in g.items():
                tl.append({"scenario": sname, "months_from_today": mo, "date": date, "occupation": occ,
                           "S": round(o["wS"] / o["w"], 4), "D": round(o["wD"] / o["w"], 4),
                           "S_noAI": round(o["wS0"] / o["w"], 4)})
    with open(od / "timeline.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(tl[0]))
        wr.writeheader()
        wr.writerows(tl)
    print("\n".join(md[:6 + len(SCENARIOS)]))


if __name__ == "__main__":
    main()
