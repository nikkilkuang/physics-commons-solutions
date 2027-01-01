"""B_0..B_lmax of rough weights at fixed alpha: base weight times a random mask. usage: roughscan.py p alpha U lmax seed out eta1 eta2 ...
bases: flat | smooth (largest B_6, else largest B_3, of the smooth ascents at alpha 37.7) | mid (geometric mean)."""
import sys, json, numpy as np
from blib import *
p, alpha, U, lmax, seed, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; d = p//20; h = p//2
R = [json.loads(x) for fn in ("ubmax6", "ubmax5", "ubmax") for x in open("../runs/%s.jsonl" % fn)]; R = [r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-37.7) < 1e-6]; L = max(r["l"] for r in R)
sm = np.array(max([r for r in R if r["l"] == L], key=lambda r: r["B"][L])["f"]); fl = np.r_[np.zeros(d), np.ones(h-d+1)]; fl = fl*(sm.sum()/fl.sum()); bases = dict(flat=fl, smooth=sm, mid=np.sqrt(fl*sm))
for eta in map(float, sys.argv[7:]):
    m = np.random.default_rng(9000+seed).random(h+1) >= eta; m[:d+1] = True; m[h] = True
    for b, g in bases.items():
        f = np.r_[g*m, (g*m)[1:-1][::-1]]; f = f/f.mean(); r = bounds(f, alpha, lmax, U, seed+1); D = float(np.mean(xlogx(f)))
        open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, l=-1, start="rough %s eta=%.3f seed %d" % (b, eta, seed), base=b, eta=eta, seed=seed, U=U, B=[x["B"] for x in r], err=[x["err"] for x in r], h=[x["h"] for x in r], D=D, KS=ks(f)[0], f=[round(float(x), 5) for x in f[:h+1]]))+"\n")
        print("p=%d a=%.1f %-6s eta %.3f seed %d: " % (p, alpha, b, eta, seed)+" ".join("%.3f" % x["B"] for x in r)+" | h "+" ".join("%.2f" % x["h"] for x in r), flush=True)
