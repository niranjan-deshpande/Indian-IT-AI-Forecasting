"""Sensitivity to workplace-specific definitions, with the four tasks fixed before coding.

Two independent first-pass sessions get only the occupation and O*NET statement.
Every distinct proposed workflow and the archived definition are recoded in two
blinded downstream passes. No prevalence is inferred from votes. All per-call
limits include reasoning tokens and all attempts count toward a $0.099 budget.
"""
import csv
import json
import random
import re
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import delegable
import stage2
from openai_client import DEFAULT_MODEL, LEDGER, PRICES, chat_json
from stage23 import catalog

TASKS = {"1282": ("v2_final", "pilot_v4c"), "14651": ("v2_final", "pilot_v4c"),
         "21533": ("comp_v1_final", "comp_v1"), "2518": ("more_v1_final", "more_v1")}
TYPES = {"DISCRETE", "LIVE_SERVICE", "INTERPERSONAL", "PHYSICAL", "NO_DELIVERABLE"}
TAG = "units_workplace_v1"


def read_csv(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def inputs(task):
    source = ROOT / "coding/stage1" / TASKS[task][0] / "units_final.csv"
    return [r for r in read_csv(source) if r["task_id"] == task]


def spent():
    pi, po = PRICES[DEFAULT_MODEL]
    charges = [json.loads(s) for s in LEDGER.read_text().splitlines()]
    return sum((r["prompt_tokens"] * pi + r["completion_tokens"] * po) / 1e6
               for r in charges if r["purpose"].startswith(TAG + " "))


def unconfirmed():
    path = HERE / "reservations.json"
    reserves = json.loads(path.read_text()) if path.exists() else []
    billed = [json.loads(s)["purpose"] for s in LEDGER.read_text().splitlines()]
    return sum(r["usd"] for r in reserves if billed.count(r["purpose"]) < r["attempt"])


def call(name, prompt, output_limit):
    path = HERE / (name + ".json")
    if path.exists():
        return json.loads(path.read_text())
    pi, po = PRICES[DEFAULT_MODEL]
    max_cost = ((len(prompt.encode()) + 160)*pi + output_limit*po)/1e6
    if spent() + unconfirmed() + max_cost >= 0.099:
        raise ValueError(f"Budget guard before {name}: {spent():.5f} recorded, "
                         f"{unconfirmed():.5f} reserved, {max_cost:.5f} call bound")
    reserves_file = HERE / "reservations.json"
    reserves = json.loads(reserves_file.read_text()) if reserves_file.exists() else []
    attempt = len([r for r in reserves if r["name"]==name])+1
    purpose = f"{TAG} {name} try{attempt}"
    reserves.append(dict(name=name, purpose=purpose, attempt=1, usd=max_cost))
    reserves_file.write_text(json.dumps(reserves,indent=2)+"\n")
    (HERE / (name + "_prompt.txt")).write_text(prompt)
    result, _ = chat_json([{"role": "user", "content": prompt}], purpose=purpose,
                          timeout=150, max_completion_tokens=output_limit)
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(name, f"cumulative USD {spent():.5f}", flush=True)
    return result


def elicit_units():
    for j in (1, 2):
        tasks = []
        for k in TASKS:
            r = inputs(k)[0]
            tasks.append([k, r["occupation_title"], r["task_statement"]])
        random.Random(485+j).shuffle(tasks)
        prompt = """For each occupational duty, describe two ordinary ways different workplaces
can assign that SAME duty to someone in the stated occupation. If only one is defensible, give one.
Keep the incoming job comparable: vary responsibility, actual handoff, or organisation of work.
A merely harder case is not another workplace definition. Describe what the worker actually
does without AI. Do not estimate which workplaces are more common or give times.
For each version give a short setting and a list of components. For each component state its
type, deliverable, start, end, and who checks or relies on it. Use one component for one handoff
unless genuinely different modes coexist. Types: DISCRETE, LIVE_SERVICE (while customer waits),
INTERPERSONAL (interaction itself), PHYSICAL (hands-on), NO_DELIVERABLE. If work genuinely mixes
types, give their rough shares of the workflow's worker HOURS, which must sum to one; one component
has share 1. Each setting covers the role's responsibility for that duty in that workplace.
Return JSON mapping task ID to a list of {"setting":"...", "parts":[{"type":"...", "share":1,
"work":"...", "start":"...", "end":"...", "checker":"..."}]}. Be concrete and concise.
Tasks as [id, occupation, duty]:\n""" + json.dumps(tasks)
        result = call(f"definitions_{j}", prompt, 2200)
        assert set(result) == set(TASKS)
        for variants in result.values():
            assert 1 <= len(variants) <= 2
            for v in variants:
                assert v["parts"] and abs(sum(p["share"] for p in v["parts"])-1) < .011
                assert all(p["type"] in TYPES and p["share"] > 0 for p in v["parts"])


if __name__ == "__main__" and sys.argv[1:] == ["define"]:
    elicit_units()


def workflows():
    versions = {}
    for t in TASKS:
        parts = []
        for r in inputs(t):
            parts.append(dict(type=r["type"], share=float(r["time_share"]),
                              work=r["work_item"] or r["part_text"], start=r["start"],
                              end=r["end"], checker=r["checked_by"]))
        versions[t,"original"] = dict(setting="", parts=parts)
    for j in (1, 2):
        for t, options in json.loads((HERE / f"definitions_{j}.json").read_text()).items():
            for i, variant in enumerate(options):
                versions[t,f"{j}{chr(97+i)}"] = variant
    return versions


def compact_catalog(seed):
    full, ids = catalog(seed)
    # Include every original benchmark, without times or measured scores.
    entries = re.findall(r"\*\*`([^`]+)`:[^\n]+\n([^\n]+)", full)
    assert len(entries) == len(ids) == 44
    return "\n".join(k + ": " + " ".join(description.split()[:29])
                     for k, description in entries)


def make_batches():
    versions = workflows()
    batches = {}
    for coder in (1, 2):
        rng = random.Random(19640+coder)
        orders = {}
        for t in TASKS:
            orders[t] = [k for k in versions if k[0] == t]
            rng.shuffle(orders[t])
        for j in range(max(map(len,orders.values()))):
            items = []
            for t in TASKS:
                if j >= len(orders[t]):
                    continue
                key = orders[t][j]
                version = versions[key]
                src = inputs(t)[0]
                for i,p in enumerate(version["parts"]):
                    if p["type"] not in ("DISCRETE", "LIVE_SERVICE"):
                        continue
                    body = [src["occupation_title"],src["task_statement"],version["setting"],
                            p["type"],p["work"],p["start"],p["end"],p["checker"]]
                    items.append(((*key,i),body))
            rng.shuffle(items)
            if items:
                batches[coder,j] = items
    return batches


INSTRUCTIONS = """Describe the work as experienced workers do it today without AI.
Each item is [occupation, original duty, workplace if specified, type, work unit, start,
end, checker]. Use the stated boundary exactly. For each item provide:
1. L: p10, median, p90 active working minutes across instances of the unit. Exclude waiting.
2. R: minutes for a competent colleague to check deliverables at those very three lengths,
   including context and verification, excluding fixing. For live service check the recording.
3. Main activity's domain: software, computer_use, or text; pick software for working with code,
   computer_use for operating business systems, text for document work.
4. Context: low if a skilled outsider is about as fast, medium for familiarity with local systems
   or conventions taking weeks, high for deep local knowledge taking months.
5. Pick the closest and second closest benchmark by inputs, actions and acceptance standard.
   Good means same kind of work, partial means an important difference, none means no close fit.
   Use "none" when appropriate. Do not consider AI performance.
Return one JSON object mapping each item number to [L,R,domain,context,best,best_rating,
second,brief reason for the match]. L,R are arrays of three numbers. Use benchmark IDs exactly.
"""


def elicit_features():
    for (coder,j), items in make_batches().items():
        body = {str(i):v for i, (_,v) in enumerate(items)}
        prompt = (INSTRUCTIONS + "\nBenchmark catalog:\n" + compact_catalog(391* coder + j)
                  + "\nItems:\n" + json.dumps(body))
        result = call(f"features_{coder}_{j}", prompt, 750 + 135*len(items))
        assert set(result) == set(body),(coder,j,result)
        for L,R,domain,ctx,best,rating,second,reason in result.values():
            assert len(L)==len(R)==3 and 0<L[0]<=L[1]<=L[2] and min(R)>=0
            assert domain in stage2.DOMAINS and ctx in delegable.M
            assert best in set(catalog(0)[1]) | {"none"} and rating in ("good","partial","none")


if __name__ == "__main__" and sys.argv[1:] == ["rate"]:
    elicit_features()


def features(raw, kind):
    L,R,domain,ctx,best,rating,second,reason = raw
    # Same nonnegative-intercept least-squares fit as stage2.py combine.
    hs, rs = list(map(float,L)), list(map(float,R))
    hm, rm = st.mean(hs), st.mean(rs)
    den = sum((h-hm)**2 for h in hs)
    b = sum((h-hm)*(r-rm) for h,r in zip(hs,rs))/den if den else 0
    a = rm-b*hm
    if a<0:
        a,b = 0, sum(h*r for h,r in zip(hs,rs))/sum(h*h for h in hs)
    return dict(zip(("length_p10","length_p50","length_p90"),hs)) | dict(
        type=kind,review_a=round(a,3),review_b=round(b,4),kappa=stage2.DOMAINS[domain],
        context=ctx,review_p50=rs[1],domain=domain,best=best,rating=rating,second=second,
        reason=reason)


def write_rows(name, rows):
    with (HERE / name).open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def score():
    variants = workflows()
    horizons = {r["benchmark"]:r for r in read_csv(ROOT / "benchmarks/horizons.csv")
                if r["variant"]=="base"}
    coded = {}
    for (c,j),items in make_batches().items():
        raw = json.loads((HERE / f"features_{c}_{j}.json").read_text())
        for n,(key,body) in enumerate(items):
            coded[(c,) + key] = features(raw[str(n)], body[3])
    old = {}
    for t,(_,run) in TASKS.items():
        by_src = inputs(t)
        occ = by_src[0]["occupation_title"]
        data = read_csv(ROOT / "coding/stage2" / run / "delegable/items.csv")
        ids = {t+r["part_id"] for r in by_src}
        for scenario in ("base","base, rho 0.5 (tests/state)"):
            g = [r for r in data if r['occupation']==occ and r['scenario']==scenario]
            sub = [r for r in g if r['item_id'] in ids]
            assert len(sub)==len(ids)
            def totals(subset):
                eligible = [r for r in subset if r["S"]!=""]
                return (sum(float(r["weight"]) for r in eligible),
                        sum(float(r["weight"])*float(r["S"]) for r in eligible))
            covered, numerator = totals(g)
            sub_covered, sub_num = totals(sub)
            old[t,scenario] = dict(covered=covered,numerator=numerator,
                                   old_weight=sub_covered,old_num=sub_num,
                                   all_weight=sum(float(r['weight']) for r in sub),
                                   fixed=max(sub,key=lambda r:float(r["weight"]))["benchmark"])

    part_rows,workflow_rows,payroll_check = [],[],[]
    for t,k in variants:
        v = variants[t,k]
        for c in (1,2):
            for scenario in ("base","base, rho 0.5 (tests/state)"):
                prior = old[t,scenario]
                w_sum, ss, dd, fixed_s, fixed_w = 0,0,0,0,0
                for i,p in enumerate(v["parts"]):
                    w = float(p["share"])
                    f = coded.get((c,t,k,i))
                    def outcome(bm):
                        if not f: return (0.,0.)
                        if bm not in horizons: return (None,None)
                        h = horizons[bm]
                        par = delegable.BASE | delegable.SCENARIOS[scenario]
                        rho = par["rho_tests"] if h["grading"] in ("tests","state") else 1.
                        D,_,_,S = delegable.item_D(f,float(h["H_today_min"]),rho,par)
                        return S,D
                    S,D = outcome(f["best"] if f else "")
                    SF,_ = outcome(prior["fixed"])
                    # Post hoc: score both direct-correction descriptions against both
                    # benchmarks the raters chose, keeping each rating's inputs fixed.
                    if t=="2518" and k in ("1a","2a") and scenario=="base":
                        for benchmark in ("apex_accounting","gdpval"):
                            alt_s,alt_d = outcome(benchmark)
                            payroll_check.append(dict(version=k,coder=c,benchmark=benchmark,
                                                      chosen=f["best"],S=alt_s,D=alt_d))
                    if S is not None:
                        w_sum+=w; ss+=w*S; dd+=w*D
                    if SF is not None:
                        fixed_w+=w; fixed_s+=w*SF
                    part_rows.append(dict(task=t,version=k,coder=c,scenario=scenario,
                        setting=v["setting"],work=p["work"],kind=p["type"],hours_share=w,
                        typical_minutes=f['length_p50'] if f else "",
                        typical_review=f['review_p50'] if f else "",benchmark=f['best'] if f else "",
                        match=f['rating'] if f else "",reason=f['reason'] if f else "",S=S,D=D))
                denom = prior["covered"] - prior["old_weight"] + prior["all_weight"]*w_sum
                new_occ = (prior["numerator"]-prior["old_num"]+prior["all_weight"]*ss)/denom
                workflow_rows.append(dict(task=t,version=k,coder=c,scenario=scenario,
                    setting=v["setting"],coverage=w_sum,S=ss/w_sum if w_sum else None,
                    D=dd/w_sum if w_sum else None,fixed_benchmark_S=fixed_s/fixed_w if fixed_w else None,
                    original_benchmark=prior["fixed"],new_occupation_S=new_occ,
                    prior_occupation_S=prior["numerator"]/prior["covered"],
                    archived_task_S=prior["old_num"]/prior["old_weight"] if prior["old_weight"] else None))
    write_rows("component_scores.csv",part_rows)
    write_rows("workflow_scores.csv",workflow_rows)
    write_rows("payroll_benchmark_check.csv",payroll_check)
    # Exhaust all 6 pairs of proposed definitions. The mixing weight is the fraction
    # of unassisted work hours in the first definition, not cases or establishments.
    mixes = []
    import itertools
    for t in TASKS:
        for scenario in ("base","base, rho 0.5 (tests/state)"):
            subset = [r for r in workflow_rows if r["task"]==t and r["scenario"]==scenario]
            options = sorted({r["version"] for r in subset} - {"original"})
            for a,b in itertools.combinations(options,2):
                for share in (0,.25,.5,.75,1):
                    results = []
                    for c in (1,2):
                        byid = {r["version"]:r for r in subset if r["coder"]==c}
                        pair = [(w,byid[key]) for w,key in [(share,a),(1-share,b)] if w]
                        cover = sum(w*r["coverage"] for w,r in pair)
                        s = sum(w*r["coverage"]*(r["S"] or 0) for w,r in pair)
                        d = sum(w*r["coverage"]*(r["D"] or 0) for w,r in pair)
                        results.append((cover,s,d))
                    coverage,sv,dv = [st.mean(col) for col in zip(*results)]
                    mixes.append(dict(task=t,scenario=scenario,version_A=a,version_B=b,hours_share_A=share,
                        coverage=coverage,S_covered=sv/coverage if coverage else None,
                        D_covered=dv/coverage if coverage else None,
                        S_lower=sv,S_upper=sv+1-coverage))
    write_rows("workplace_mixes.csv",mixes)


if __name__ == "__main__" and sys.argv[1:] == ["score"]:
    score()
