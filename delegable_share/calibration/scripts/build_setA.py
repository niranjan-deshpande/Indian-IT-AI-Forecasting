"""Assemble Set A (time for one described task) into validation and test item files.

  python3 -I calibration/scripts/build_setA.py        (from delegable_share/)

Reads calibration/setA/raw/ (downloads; see calibration/setA/SOURCES.md) and writes
calibration/setA/items_val.jsonl and items_test.jsonl in the format scripts/bench_times.py
expects (item_id, benchmark, text, time_kind, time_min, ...). No estimates are made here.
The split is by source. SWE-bench Verified and Terminal-Bench 2 (already estimated, run
`validation`) also belong to the validation set but are not rebuilt here.
"""
import json
import math
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
A = ROOT / "calibration" / "setA"
RAW = A / "raw"
MAXW = 1500


def clip(text):
    w = text.split()
    return (" ".join(w[:MAXW]) + " [truncated]", True) if len(w) > MAXW else (text, False)


def item(iid, bench, text, minutes, note, measured):
    text, trunc = clip(text)
    return dict(item_id=iid, benchmark=bench, text=text, truncated=trunc, time_kind="point",
                time_min=round(float(minutes), 2), bucket_lo_min=None, bucket_hi_min=None,
                time_note=note, time_measured=measured)


def jira(split):
    out = []
    for l in open(RAW / "itemlet" / f"fetched_{split}.jsonl"):
        r = json.loads(l)
        text = (f"Project: {r['project']} ({r['domain']})\nIssue type: {r['issuetype']}\n"
                f"Title: {r['summary']}\n\n{r['description']}")
        out.append(item(r["issue_key"], "jira_issue", text, r["timespent_s"] / 60,
                        f"Jira timespent (worker-logged), {r['worklog_count']} worklogs; "
                        f"created {r['created'][:10]}; site {r['host']}", "logged"))
    return out


def officeval():
    d = pd.read_parquet(RAW / "officeval" / "train.parquet")
    out = []
    for r in d.itertuples():
        files = [f["dest"] for f in r.origin_files]
        text = (f"{r.instruction}\n\nAttached files ({len(files)}): " + "; ".join(files))
        out.append(item(r.id, "officeval", text, r.human_labor_time,
                        f"mean of two shortest timed annotator completions; domain={r.domain}; "
                        f"intent={r.operation_intent}", "timed"))
    return out


def vals():
    d = pd.read_csv(RAW / "vals" / "public.csv")
    return [item(f"vals_{i:02d}", "vals_finance_agent", r.Question, r["Expert time (mins)"],
                 f"expert time, method not documented; type={r['Question Type']}", "reported")
            for i, r in d.iterrows()]


def metr():
    times = {}
    for l in open(RAW / "metr_th" / "runs.jsonl"):
        r = json.loads(l)
        if r.get("human_source") == "baseline":
            times[r["task_id"]] = r["human_minutes"]
    # Several task variants share one instruction text (they differ only in hidden files), so a
    # coder cannot tell them apart: merge them into one item with the geometric-mean time.
    groups = {}
    for l in open(RAW / "metr_hcast" / "instructions.jsonl"):
        r = json.loads(l)
        groups.setdefault(r["text"], []).append(r["task_id"])
    out = []
    for text, ids in groups.items():
        t = math.exp(sum(math.log(times[i]) for i in ids) / len(ids))
        out.append(item("metr_" + ids[0].replace("/", "__"), "metr_hcast", text, t,
                        "METR TH1.1 baseline: timed professional contractors (geometric mean of "
                        f"successful attempts); variants merged: {', '.join(ids)}", "timed"))
    return out


def main():
    sets = {"val": jira("val") + vals() + metr(), "test": officeval() + jira("test")}
    for name, items in sets.items():
        assert len({i["item_id"] for i in items}) == len(items)
        with open(A / f"items_{name}.jsonl", "w") as fh:
            for o in items:
                fh.write(json.dumps(o, ensure_ascii=False) + "\n")
        by = pd.DataFrame(items).groupby("benchmark").time_min.describe()[["count", "min", "50%", "max"]]
        print(name, len(items), "items;", sum(i["truncated"] for i in items), "truncated")
        print(by.round(1).to_string())


if __name__ == "__main__":
    main()
