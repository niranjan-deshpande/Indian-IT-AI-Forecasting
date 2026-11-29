"""Blinded comparison on the 50 public Set A validation finance questions.

Five disjoint random groups of 10 questions, with two reference items per group.
Each of the other eight questions is compared with both references. One fresh
direct estimate per question. Fixed design, seed and scoring before elicitation.
Only the local scoring step reads reference times. Run with "elicit" then "score".
"""
import csv
import json
import math
from pathlib import Path
import random
import statistics as st
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from openai_client import chat_json

SEED = 20261123
DEFINITION = (
    "Estimate active working time for an experienced financial analyst, without AI, "
    "to research and check a satisfactory answer to the financial research question. "
    "Assume access to the usual documents and tools. Exclude waiting. Judge the work "
    "from the question as written. Do not answer the financial questions."
)


def design():
    source = ROOT / "calibration/setA/items_val.jsonl"
    rows = [json.loads(s) for s in source.read_text().splitlines()]
    rows = {r["item_id"]: r for r in rows if r["benchmark"] == "vals_finance_agent"}
    ids = sorted(rows)
    assert len(ids) == 50
    rng = random.Random(SEED)
    rng.shuffle(ids)
    groups = [ids[i:i + 10] for i in range(0, 50, 10)]
    jobs = {"direct": [], "pair": []}
    edges = {}
    for i, key in enumerate(ids):
        jobs["direct"].append({"id": str(i), "question": rows[key]["text"]})
    for g in groups:
        for target in g[2:]:
            for anchor in g[:2]:
                a, b = (target, anchor) if rng.randrange(2) else (anchor, target)
                key = str(len(edges))
                edges[key] = (a, b, target, anchor)
                jobs["pair"].append({"id": key, "A": rows[a]["text"], "B": rows[b]["text"]})
    for batch in jobs.values():
        rng.shuffle(batch)
    return rows, ids, groups, edges, jobs


def elicit(jobs):
    prompts = {
        "direct": "For each item give typical active minutes as a positive number.",
        "pair": ("For each pair, give your probability from 0 to 100 that question A "
                 "typically takes longer than B. 50 means evenly balanced."),
    }
    for kind, items in jobs.items():
        for i in range(0, len(items), 10):
            path = HERE / f"{kind}_{i // 10}.json"
            if path.exists():
                continue
            batch = items[i:i + 10]
            body = DEFINITION + " " + prompts[kind] + (
                ' Return JSON {"items":[{"id":"...", "value":0}]}. No extra fields.\n'
            ) + json.dumps(batch)
            response, _ = chat_json([{"role": "user", "content": body}],
                                    purpose=f"finance_pairwise_pilot {kind} {i // 10}",
                                    timeout=90)
            output = {str(r["id"]): float(r["value"]) for r in response["items"]}
            assert output.keys() == {r["id"] for r in batch}
            assert all(math.isfinite(x) and (x > 0 if kind == "direct" else 0 <= x <= 100)
                       for x in output.values())
            path.write_text(json.dumps(output) + "\n")
            print(f"Saved {kind} batch {i // 10}", flush=True)


def read_outputs(kind):
    values = {}
    for path in sorted(HERE.glob(f"{kind}_*.json")):
        values.update(json.loads(path.read_text()))
    return values


def linear_slope(records, field):
    num = sum(r[field] * r["outcome"] for r in records)
    den = sum(r[field] ** 2 for r in records)
    return max(0, num / den) if den else 0


def sign(x):
    return (x > 0) - (x < 0)


def score(rows, ids, groups, edges):
    minutes = {k: float(r["time_min"]) for k, r in rows.items()}
    direct = {ids[int(i)]: x for i, x in read_outputs("direct").items()}
    pair = read_outputs("pair")
    assert len(direct) == 50 and len(pair) == 80
    credits = {"direct": [], "pair": []}
    points = {}
    for i, (a, b, target, anchor) in edges.items():
        confidence = (pair[i] - 50) / 50
        points[target, anchor] = confidence if target == a else -confidence
        actual = sign(minutes[a] - minutes[b])
        if actual:
            for name, choice in (("direct", direct[a] - direct[b]), ("pair", confidence)):
                credits[name].append((1 + actual * sign(choice)) / 2)
    records = []
    for group_id, group in enumerate(groups):
        anchors = group[:2]
        base = st.mean(math.log(minutes[a]) for a in anchors)
        direct_base = st.mean(math.log(direct[a]) for a in anchors)
        for t in group[2:]:
            records.append(dict(group=group_id, target=t, base=base, raw=direct[t],
                                direct=math.log(direct[t]) - direct_base,
                                pair=st.mean(points[t, a] for a in anchors),
                                outcome=math.log(minutes[t]) - base))
    for group_id in range(len(groups)):
        training = [r for r in records if r["group"] != group_id]
        # Additional direct-only baseline: learn the level and slope from the
        # training items, so two noisy anchors need not determine the level.
        raw_center = st.mean(math.log(r["raw"]) for r in training)
        truth_center = st.mean(r["base"] + r["outcome"] for r in training)
        raw_dev = [math.log(r["raw"]) - raw_center for r in training]
        raw_den = sum(v*v for v in raw_dev)
        raw_slope = max(0, sum(v*(r["base"] + r["outcome"] - truth_center)
                               for v, r in zip(raw_dev, training)) / raw_den) if raw_den else 0
        sd, sp = (linear_slope(training, field) for field in ("direct", "pair"))
        differences = [sp * r["pair"] - sd * r["direct"] for r in training]
        den = sum(d * d for d in differences)
        num = sum(d * (r["outcome"] - sd * r["direct"]) for d, r in zip(differences, training))
        weight = min(1, max(0, num / den)) if den else 0

        # Exploratory after the initial scoring: keep the better direct-only
        # calibration and let the pair estimate supply only a learned update.
        def absolute_direct(row):
            return truth_center + raw_slope * (math.log(row["raw"]) - raw_center)

        extra = [r["base"] + sp*r["pair"] - absolute_direct(r) for r in training]
        extra_den = sum(v*v for v in extra)
        extra_num = sum(v*(r["base"] + r["outcome"] - absolute_direct(r))
                        for v, r in zip(extra, training))
        extra_weight = min(1, max(0, extra_num / extra_den)) if extra_den else 0
        for r in records:
            if r["group"] != group_id:
                continue
            d, p = sd * r["direct"], sp * r["pair"]
            baseline = absolute_direct(r)
            r["global_direct"] = math.exp(baseline)
            r["exploratory_both"] = math.exp(baseline + extra_weight*(r["base"] + p - baseline))
            r["exploratory_weight"] = extra_weight
            for name, estimate in (("direct_cal", d), ("pair_cal", p),
                                   ("both", (1 - weight) * d + weight * p)):
                r[name] = math.exp(r["base"] + estimate)
            r["weight"] = weight
    for k, v in credits.items():
        print(k, "ordering credits", sum(v), "/", len(v), "predicted ties", v.count(0.5))
    for name in ("raw", "global_direct", "direct_cal", "pair_cal", "both", "exploratory_both"):
        err = [math.log(r[name] / minutes[r["target"]]) for r in records]
        print(name, "geometric mean error factor", round(math.exp(st.mean(map(abs, err))), 3),
              "RMS log error", round(math.sqrt(st.mean(x*x for x in err)), 3),
              "mean signed minutes", round(st.mean(r[name]-minutes[r["target"]] for r in records), 2))
    print("pairwise weights by held-out group", [round(records[i]["weight"], 3) for i in range(0, 40, 8)])
    print("exploratory weights", [round(records[i]["exploratory_weight"], 3) for i in range(0, 40, 8)])
    with (HERE / "scored.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[*records[0], "reference_minutes"])
        writer.writeheader()
        writer.writerows(dict(r, reference_minutes=minutes[r["target"]]) for r in records)


if __name__ == "__main__":
    data, ids, groups, edges, jobs = design()
    if sys.argv[1:] == ["elicit"]:
        elicit(jobs)
    elif sys.argv[1:] == ["score"]:
        score(data, ids, groups, edges)
    else:
        raise SystemExit("Usage: study.py elicit | score")
