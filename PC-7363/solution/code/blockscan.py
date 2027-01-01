"""B_0..B_lmax of weights whose empty bins come in blocks of b adjacent bins (random places), without optimization. usage: blockscan.py p alpha U lmax b eta seed out      (eta: fraction of the pairs emptied; eta < 0: the pattern of the p/b grid, i.e. the refined
end point with the largest B_3 there, runs/rough/ub3.jsonl, b = 2)
bases: flat | mid (geometric mean of flat and the largest B_6 weight without empty bins)"""
import sys, json, numpy as np
from blib import *
p, alpha, U, lmax, b, eta, seed, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), sys.argv[8]; d = p//20; h = p//2
R = [json.loads(x) for fn in ("ubmax6", "ubmax5", "ubmax") for x in open("../runs/%s.jsonl" % fn)]; R = [r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-37.7) < 1e-6]; L = max(r["l"] for r in R)
sm = np.array(max([r for r in R if r["l"] == L], key=lambda r: r["B"][L])["f"]); fl = np.r_[np.zeros(d), np.ones(h-d+1)]; fl = fl*(sm.sum()/fl.sum()); g = np.random.default_rng(7000+seed); W = {}
if eta > 0:
    m = np.ones(h+1); n = int(round(eta*(h-d)/b)); s = np.sort(g.choice(np.arange((h-d-1)//b), n, replace=False))*b+d+1
    for i in range(b): m[s+i] = 0
    W = {"flat": fl*m, "mid": np.sqrt(fl*sm)*m}
else:
    r = max([r for r in map(json.loads, open("../runs/rough/ub3.jsonl")) if r["p"] == p//2 and r["alpha"] == alpha and r["l"] == 3], key=lambda r: r["B"][3]); a = np.arange(h+1); q = np.array(r["f"])[np.minimum((a+1)//2, p//4)]; q[:d] = 0; W = {"refined": q}
for nm, q in W.items():
    f = np.r_[q, q[1:-1][::-1]]; f = f/f.mean(); r = bounds(f, alpha, lmax, U, seed+1)
    open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, l=-1, start="blocks of %d %s eta=%g seed %d" % (b, nm, eta, seed), base=nm, block=b, eta=eta, seed=seed, U=U, B=[x["B"] for x in r], err=[x["err"] for x in r], D=float(np.mean(xlogx(f))), KS=ks(f)[0], f=[round(float(x), 5) for x in f[:h+1]]))+"\n")
    print("p=%d a=%.1f block %d %-7s eta %.3f s%d: " % (p, alpha, b, nm, eta, seed)+" ".join("%.3f" % x["B"] for x in r), flush=True)
