"""Sample Itemlet issues with logged time and fetch their descriptions from the public Jira sites.

  python3 -I calibration/scripts/fetch_jira.py        (from delegable_share/)

Itemlet (Zenodo 19411554) has only issue titles, so the description, dates and time spent are
read from each project's public Jira REST API. Truth = `timespent` from the API (seconds logged
by the workers), cross-checked against Itemlet's "Total Time Logged (hours)".
Split is by Jira site: VAL sites feed the validation set, TEST sites the test set.
Output: calibration/setA/raw/itemlet/fetched_<split>.jsonl (one row per issue kept).
"""
import json
import pathlib
import random
import time
import urllib.request

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW = ROOT / "calibration" / "setA" / "raw" / "itemlet"
SEED = 20261116
HOSTS = {
    "val": {
        "jira.atlassian.com": ["CRUC", "FE", "BAM", "CWD"],
        "openlmis.atlassian.net": ["OLMIS"],
        "support.zabbix.com": ["ZBX", "ZBXNEXT"],
        "magnolia-cms.atlassian.net": ["MGNLUI", "MAGNOLIA", "PAGES", "MGNLREST", "MGNLFE", "MGNLDAM"],
        "folio-org.atlassian.net": ["FOLIO", "OKAPI", "STRIPES", "UIU", "UIIN", "STCOR"],
    },
    "test": {
        "ixsystems.atlassian.net": ["NAS"],
        "mosip.atlassian.net": ["MOSIP", "ES"],
    },
}
KEEP = {"val": 20, "test": 50}      # issues kept per site
TRY = {"val": 70, "test": 150}      # candidates tried per site
TYPES = {"Bug", "Task", "Improvement", "Story", "New Feature", "Defect", "Problem report"}
MIN_WORDS = 25
FIELDS = "summary,description,created,resolutiondate,timespent,aggregatetimespent,issuetype,subtasks"


def get(host, key):
    req = urllib.request.Request(f"https://{host}/rest/api/2/issue/{key}?fields={FIELDS}",
                                 headers={"User-Agent": "research-client", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return json.load(r).get("fields")
    except Exception as e:  # noqa: BLE001
        return {"_error": str(e)[:80]}


def main():
    d = pd.read_parquet(RAW / "itemlet_dataset.parquet", columns=[
        "issue_key", "issue_summary", "project_key", "project_name", "issuetype_name",
        "Total Time Logged (hours)", "Worklog Count", "status_statusCategory_name", "resolution_name"])
    h = d["Total Time Logged (hours)"]
    d = d[(h >= 0.05) & (h <= 100) & (d.status_statusCategory_name == "Done")
          & d.resolution_name.isin(["Fixed", "Complete", "Done"]) & d.issuetype_name.isin(TYPES)]
    dom = pd.read_csv(RAW / "project_domain.csv").set_index("project_key")
    for split, hosts in HOSTS.items():
        out, log = [], []
        for host, keys in hosts.items():
            cand = d[d.project_key.isin(keys)].sort_values("issue_key")
            rng = random.Random(f"{SEED}-{host}")
            idx = rng.sample(range(len(cand)), min(TRY[split], len(cand)))
            kept = 0
            for i in idx:
                if kept >= KEEP[split]:
                    break
                r = cand.iloc[i]
                f = get(host, r.issue_key)
                time.sleep(0.6)
                if not f or "_error" in f:
                    log.append((r.issue_key, "fetch", (f or {}).get("_error")))
                    continue
                desc = (f.get("description") or "").strip()
                ts = f.get("timespent")
                if len(desc.split()) < MIN_WORDS:
                    log.append((r.issue_key, "short", len(desc.split())))
                    continue
                if not ts or f.get("subtasks"):
                    log.append((r.issue_key, "no_time_or_subtasks", ts))
                    continue
                out.append(dict(issue_key=r.issue_key, host=host, project=r.project_name,
                                domain=dom.domain.get(r.project_key, ""), issuetype=f["issuetype"]["name"],
                                summary=f.get("summary"), description=desc, created=f.get("created"),
                                resolved=f.get("resolutiondate"), timespent_s=ts,
                                itemlet_hours=float(r["Total Time Logged (hours)"]),
                                worklog_count=int(r["Worklog Count"])))
                kept += 1
            print(split, host, "kept", kept, "of", len(cand), "candidates", flush=True)
        with open(RAW / f"fetched_{split}.jsonl", "w") as fh:
            for o in out:
                fh.write(json.dumps(o) + "\n")
        with open(RAW / f"fetch_log_{split}.json", "w") as fh:
            json.dump(log, fh)


if __name__ == "__main__":
    main()
