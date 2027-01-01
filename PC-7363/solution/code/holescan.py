"""Rough weights on fine grids: base weight times a random mask (each pair of bins +-a, a>d, emptied with probability eta). Prints B_0..B_lmax and the overlap after each iteration.
usage: holescan.py p alpha base eta seed lmax U out ; base = c=A (contact factor) | file.json:l (largest B_l stored in runs/ubmax6.jsonl)"""
import sys, json, time, numpy as np
from blib import *
from qrun import weight
p, alpha, base, eta, seed, lmax, U, out = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
d = p//20
if base == "best":
    R = [json.loads(x) for x in open("../runs/ubmax6.jsonl")]; r = max([r for r in R if r["p"] == p and abs(r["alpha"]-37.7) < 1e-6 and r["l"] == 6], key=lambda r: r["B"][6]); h = np.array(r["f"]); f = np.r_[h, h[1:-1][::-1]]
else: f = weight(base, p)
m = np.random.default_rng(seed).random(p//2+1) >= eta; m[:d+1] = True; m[p//2] = True; f = f*np.r_[m, m[1:-1][::-1]]; f = f/f.mean(); t0 = time.time()
b = bounds(f, alpha, lmax, U, seed+1); D = float(np.mean(xlogx(f)))
print("p=%d a=%.2f base %s eta %.3f seed %d D %.4f KS %.1f: " % (p, alpha, base, eta, seed, D, ks(f)[0])+" ".join("%.3f" % x['B'] for x in b)+" | h "+" ".join("%.2f" % x['h'] for x in b)+" (err %.3f) q %.3f t %.0f" % (b[-1]['err'], b[-1]['q'], time.time()-t0), flush=True)
open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, base=base, eta=eta, seed=seed, D=D, KS=ks(f)[0], B=[x['B'] for x in b], err=[x['err'] for x in b], h=[x['h'] for x in b], q=[x['q'] for x in b], U=U, f=[round(float(x), 5) for x in f[:p//2+1]]))+"\n")
