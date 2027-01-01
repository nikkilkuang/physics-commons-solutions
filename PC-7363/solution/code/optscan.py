"""B_0..B_lmax of the weights with annealed patterns of empty bins (runs/rough/opt.jsonl, maskopt.py). usage: optscan.py p kmin kmax alpha U lmax out
for every pattern: own (the values after the ascent of B_0) | flat (constant on the support) | smooth (largest B_6, else B_3, of the ascents without empty bins at alpha 37.7) | mid (geometric mean of flat and smooth)"""
import sys, json, numpy as np
from blib import *
p, k0, k1, alpha, U, lmax, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; d = p//20; h = p//2
R = [json.loads(x) for fn in ("ubmax6", "ubmax5", "ubmax") for x in open("../runs/%s.jsonl" % fn)]; R = [r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-37.7) < 1e-6]; L = max(r["l"] for r in R)
sm = np.array(max([r for r in R if r["l"] == L], key=lambda r: r["B"][L])["f"]); fl = np.r_[np.zeros(d), np.ones(h-d+1)]; fl = fl*(sm.sum()/fl.sum())
for r0 in map(json.loads, open("../runs/rough/opt.jsonl")):
    if r0["p"] != p or not k0 <= r0["k"] <= k1: continue
    m = np.ones(h+1); m[r0["empty"]] = 0
    for b, g in dict(own=np.array(r0["f"]), flat=fl, smooth=sm, mid=np.sqrt(fl*sm)).items():
        f = np.r_[g*m, (g*m)[1:-1][::-1]]; f = f/f.mean(); r = bounds(f, alpha, lmax, U, r0["seed"]+1); D = float(np.mean(xlogx(f)))
        open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, l=-1, start="opt %s k=%d seed %d" % (b, r0["k"], r0["seed"]), base=b, k=r0["k"], seed=r0["seed"], U=U, B=[x["B"] for x in r], err=[x["err"] for x in r], D=D, KS=ks(f)[0], f=[round(float(x), 5) for x in f[:h+1]]))+"\n")
        print("p=%d a=%.1f k=%d s%d %-6s: " % (p, alpha, r0["k"], r0["seed"], b)+" ".join("%.3f" % x["B"] for x in r), flush=True)
