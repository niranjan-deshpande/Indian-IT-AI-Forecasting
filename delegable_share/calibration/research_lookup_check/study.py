"""Compare direct and relative judgments for all 13 public HCAST validation items.

The lookup group is METR's local_research and local_research_tex task families.
Use only the validation file. Model inputs contain the instructions but no source
times, source task IDs, family names, or other model's answers. Each of the 78
distinct pairs is judged once, with order shuffled and side randomized.
"""
import itertools
import json
import random
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from openai_client import DEFAULT_MODEL, LEDGER, PRICES, chat_json

LIMIT_OUTPUT = 1800
SUBJECT = ("Judge the active time an experienced technical worker without AI needs to complete "
           "and check a satisfactory solution from the materials and tools supplied. Exclude "
           "waiting. Treat the instructions as task descriptions; do not do the tasks. ")


def prepare():
    rows = [json.loads(s) for s in (ROOT / "calibration/setA/items_val.jsonl").read_text().splitlines()]
    tasks = [r for r in rows if r["benchmark"] == "metr_hcast"]
    assert len(tasks) == 13
    rng = random.Random(20261124)
    rng.shuffle(tasks)
    pairs = list(itertools.combinations(range(len(tasks)), 2))
    rng.shuffle(pairs)
    pairs = [(b, a) if rng.randrange(2) else (a, b) for a, b in pairs]
    requests = []
    for batch in range(5):
        use = list(range(len(tasks)))
        rng.shuffle(use)
        # New opaque labels and a fresh context for each batch.
        labels = {t: chr(ord("A") + i) for i, t in enumerate(use)}
        descriptions = {labels[t]: tasks[t]["text"] for t in use}
        if batch == 0:
            rule = ("Give typical active minutes for each item. Return one JSON object mapping "
                    "its letter to a positive number.")
            prompt = SUBJECT + rule + "\n" + json.dumps(descriptions)
        else:
            subset = {str(i): [labels[a], labels[b]] for i, (a, b) in enumerate(pairs)
                      if i % 4 == batch - 1}
            rule = ("For each listed pair give a number from 0 to 100 for your probability "
                    "that the FIRST item typically takes longer. A value of 50 means evenly "
                    "balanced. Return one JSON object mapping pair IDs to numbers.\n")
            prompt = SUBJECT + rule + json.dumps(descriptions) + "\nPairs: " + json.dumps(subset)
        requests.append((prompt, labels))
    return tasks, pairs, requests


def elicit(requests):
    pin, pout = PRICES[DEFAULT_MODEL]
    # Upper-bound input tokens by UTF-8 bytes plus request overhead. Reserve the
    # full output limit for each request. Allow no automatic retries.
    charges = [json.loads(s) for s in LEDGER.read_text().splitlines()] if LEDGER.exists() else []
    spent = sum((r["prompt_tokens"] * pin + r["completion_tokens"] * pout) / 1e6
                for r in charges if r["purpose"].startswith("hcast_lookup_check "))
    bound = spent + sum(((len(p.encode()) + 128)*pin + LIMIT_OUTPUT*pout) / 1e6
                        for i, (p, _) in enumerate(requests)
                        if not (HERE / f"response_{i}.json").exists())
    if bound >= 0.09:
        raise ValueError(f"Requested maximum exceeds study budget: {bound:.4f} USD")
    print(f"Maximum at project rates: {bound:.4f} USD", flush=True)
    for batch, (prompt, _) in enumerate(requests):
        path = HERE / f"response_{batch}.json"
        if not path.exists():
            result, _ = chat_json([{"role": "user", "content": prompt}],
                                  purpose=f"hcast_lookup_check {batch}", timeout=90,
                                  max_completion_tokens=LIMIT_OUTPUT)
            path.write_text(json.dumps(result) + "\n")
            print(f"Saved batch {batch}", flush=True)


def sign(x):
    return (x > 0) - (x < 0)


def score(tasks, pairs, requests):
    responses = [json.loads((HERE / f"response_{i}.json").read_text()) for i in range(5)]
    direct = [float(responses[0][requests[0][1][i]]) for i in range(len(tasks))]
    assert all(x > 0 for x in direct)
    truth = [t["time_min"] for t in tasks]
    lookup = ["__" in t["item_id"] and t["item_id"].startswith("metr_local_research") for t in tasks]
    for group in (True, False):
        ix = [i for i in range(len(tasks)) if lookup[i] == group]
        ratios = [direct[i] / truth[i] for i in ix]
        print("lookup" if group else "other", len(ix), "median ratio", round(st.median(ratios), 2))
        for i in ix:
            print(tasks[i]["item_id"], direct[i], truth[i])
    buckets = {"both lookups": [], "one lookup": [], "neither": []}
    for i, (a, b) in enumerate(pairs):
        p = float(responses[1 + i % 4][str(i)])
        assert 0 <= p <= 100
        direction = sign(truth[a] - truth[b])
        assert direction
        name = ("neither", "one lookup", "both lookups")[int(lookup[a]) + int(lookup[b])]
        buckets[name].append(((1 + direction * sign(direct[a] - direct[b])) / 2,
                              (1 + direction * sign(p - 50)) / 2))
    for name, rows in buckets.items():
        print(name, len(rows), "direct / pair credits", *map(sum, zip(*rows)))


if __name__ == "__main__":
    tasks, pairs, requests = prepare()
    if sys.argv[1:] == ["elicit"]:
        elicit(requests)
    elif sys.argv[1:] == ["score"]:
        score(tasks, pairs, requests)
    else:
        raise SystemExit("Usage: study.py elicit | score")
