"""Slope of log truth on log estimate (and the reverse) for the original 82 timing-validation items
(Terminal-Bench 2 and SWE-bench Verified; runs `validation` and `validation_anchored`), with
bootstrap CIs. Prints only.
  python3 calibration/reverse_reg.py        (from delegable_share/; reads coding/bench_times/<run>/)
"""
import csv, math, pathlib, random, sys
BT = pathlib.Path(__file__).resolve().parents[1] / "coding" / "bench_times"
random.seed(1)
def fit(x, y):
    n=len(x); mx=sum(x)/n; my=sum(y)/n
    sxx=sum((a-mx)**2 for a in x); syy=sum((b-my)**2 for b in y); sxy=sum((a-mx)*(b-my) for a,b in zip(x,y))
    b=sxy/sxx; a=my-b*mx
    res=[yy-(a+b*xx) for xx,yy in zip(x,y)]
    return dict(slope=b, icpt=a, r=sxy/math.sqrt(sxx*syy), sdx=math.sqrt(sxx/(n-1)), sdy=math.sqrt(syy/(n-1)), rsd=math.sqrt(sum(r*r for r in res)/(n-2)))
def boot(x,y,key,B=4000):
    n=len(x); out=[]
    for _ in range(B):
        idx=[random.randrange(n) for _ in range(n)]
        try: out.append(fit([x[i] for i in idx],[y[i] for i in idx])[key])
        except ZeroDivisionError: pass
    out.sort(); return out[int(.025*len(out))], out[int(.975*len(out))]
for run in ("validation","validation_anchored"):
    rows=list(csv.DictReader(open(BT / run / "estimates.csv")))
    for bm in ("terminal-bench-2.0","swe-bench-verified"):
        T=[];E=[]
        for r in rows:
            if r["benchmark"]!=bm or not r["est_median"]: continue
            if r["published_min"]: t=float(r["published_min"])
            else:
                lo=float(r["bucket_lo"]) or 5.0; hi=float(r["bucket_hi"]) if r["bucket_hi"] not in ("","None","null") else 480.0
                t=math.sqrt(lo*hi)
            T.append(math.log(t)); E.append(math.log(float(r["est_median"])))
        fwd=fit(T,E); rev=fit(E,T)
        print(f"\n{run} / {bm}  n={len(T)}")
        print(f"  sd ln truth {fwd['sdx']:.2f}, sd ln est {fwd['sdy']:.2f}, Pearson r {fwd['r']:.2f} CI {boot(T,E,'r')}")
        print(f"  est on truth slope {fwd['slope']:.2f} CI {boot(T,E,'slope')}   (calibrated coder would give r^2 = {fwd['r']**2:.2f})")
        print(f"  truth on est slope {rev['slope']:.2f} CI {boot(E,T,'slope')}; residual sd {rev['rsd']:.2f} (x{math.exp(rev['rsd']):.1f})")
        print(f"  spread ratio sd truth / sd est {fwd['sdx']/fwd['sdy']:.2f}")
