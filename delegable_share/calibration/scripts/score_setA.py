"""Score blind time estimates against true times, per source, and test a correction.

  python3 -I calibration/scripts/score_setA.py val            (from delegable_share/)
  python3 -I calibration/scripts/score_setA.py test           (applies the correction fitted on val)

All regressions are in natural logs of minutes. "Stretch" is the slope of truth on estimate:
what a one-unit rise in the coder's log estimate means for the log true time.
The correction is ln(true) = a + b ln(estimate), fitted on validation sources.
Leave-one-source-out: fit on the other validation sources, predict the held-out one.
"""
import csv
import json
import math
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
BT = ROOT / "coding" / "bench_times"
RNG = np.random.default_rng(20261116)


def load(run, old=False):
    rows = []
    for r in csv.DictReader(open(BT / run / "estimates.csv")):
        if r["published_min"]:
            t = float(r["published_min"])
        else:  # SWE-bench buckets: geometric midpoint (open ends set to 5 and 480 min)
            lo = float(r["bucket_lo"]) or 5.0
            hi = float(r["bucket_hi"]) if r["bucket_hi"] not in ("", "None") else 480.0
            t = math.sqrt(lo * hi)
        rows.append((r["benchmark"], math.log(t), math.log(float(r["est_median"]))))
    return rows


def fit(x, y):
    b = np.cov(x, y, ddof=1)[0, 1] / np.var(x, ddof=1)
    return y.mean() - b * x.mean(), b


def boot(x, y, f, B=4000):
    n = len(x)
    v = [f(x[i], y[i]) for i in (RNG.integers(0, n, n) for _ in range(B))]
    return np.percentile(v, 2.5), np.percentile(v, 97.5)


def describe(name, T, E):
    r = np.corrcoef(T, E)[0, 1]
    a, b = fit(E, T)
    lo, hi = boot(E, T, lambda x, y: fit(x, y)[1])
    res = T - (a + b * E)
    bias = math.exp(np.median(E - T))
    rmse_raw = math.sqrt(np.mean((T - E) ** 2))
    return (f"| {name} | {len(T)} | {r:.2f} | ×{bias:.2f} | {fit(T, E)[1]:.2f} | {b:.2f} ({lo:.2f} to {hi:.2f}) "
            f"| ×{math.exp(res.std(ddof=2)):.1f} | ×{math.exp(rmse_raw):.1f} |")


HEAD = ("| Source | n | corr. | estimate ÷ truth (median) | slope est. on truth | stretch (95% CI) "
        "| scatter after own fit | typical error, uncorrected |\n|---|---|---|---|---|---|---|---|")


def main():
    which = sys.argv[1]
    val = load("validation") + load("setA_val")
    src = sorted({s for s, _, _ in val})
    arr = lambda rows, s=None: tuple(np.array([r[i] for r in rows if s is None or r[0] == s]) for i in (1, 2))
    out = []
    if which == "val":
        out += ["## Validation, by source", "", HEAD]
        for s in src:
            out.append(describe(s, *arr(val, s)))
        out.append(describe("all validation", *arr(val)))
        T, E = arr(val)
        a, b = fit(E, T)
        out += ["", f"Pooled correction: ln(true) = {a:.2f} + {b:.2f} ln(estimate)", "",
                "## Leave-one-source-out", "",
                "| Held-out source | typical error, uncorrected | corrected (fit on other sources) | fit used |",
                "|---|---|---|---|"]
        for s in src:
            Tt, Et = arr([r for r in val if r[0] != s])
            a2, b2 = fit(Et, Tt)
            Th, Eh = arr(val, s)
            raw = math.sqrt(np.mean((Th - Eh) ** 2))
            cor = math.sqrt(np.mean((Th - (a2 + b2 * Eh)) ** 2))
            out.append(f"| {s} | ×{math.exp(raw):.2f} | ×{math.exp(cor):.2f} | {a2:.2f} + {b2:.2f}·ln E |")
        json.dump({"a": a, "b": b}, open(ROOT / "calibration" / "setA" / "correction.json", "w"))
    else:
        c = json.load(open(ROOT / "calibration" / "setA" / "correction.json"))
        test = load("setA_test")
        out += ["## Test, by source", "", HEAD]
        for s in sorted({r[0] for r in test}):
            out.append(describe(s, *arr(test, s)))
        out.append(describe("all test", *arr(test)))
        out += ["", f"Correction from validation: ln(true) = {c['a']:.2f} + {c['b']:.2f} ln(estimate)", "",
                "| Source | typical error, uncorrected | corrected |", "|---|---|---|"]
        for s in sorted({r[0] for r in test}) + [None]:
            T, E = arr(test, s)
            raw = math.sqrt(np.mean((T - E) ** 2))
            cor = math.sqrt(np.mean((T - (c["a"] + c["b"] * E)) ** 2))
            out.append(f"| {s or 'all test'} | ×{math.exp(raw):.2f} | ×{math.exp(cor):.2f} |")
    text = "\n".join(out) + "\n"
    (ROOT / "calibration" / "setA" / f"SCORE_{which}.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
