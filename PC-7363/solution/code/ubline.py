"""B_k along f_t = f_A (f_B/f_A)^t (log-linear path through the approximate maximizers of B_lA and B_lB): how far is the maximum of B_k from the values found by ubmax.py?
usage: ubline.py p alpha lA lB lmax U nseeds in.jsonl t1,t2,..."""
import sys, json, numpy as np
from blib import *
p, alpha, lA, lB, lm, U, ns, inp = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
R = [json.loads(x) for x in open(inp)]; get = lambda l: [r for r in R if r['p'] == p and abs(r['alpha']-alpha) < 1e-6 and r['l'] == l][0]['f']; full = lambda h: np.r_[h, h[1:-1][::-1]]; A, B = full(np.array(get(lA))), full(np.array(get(lB))); al = A > 0
for t in [float(v) for v in sys.argv[9].split(",")]:
    f = np.zeros(p); f[al] = A[al]*(B[al]/A[al])**t; f /= f.mean(); X = np.array([[r['B'] for r in bounds(f, alpha, lm, U, 50+s)] for s in range(ns)])
    print("p=%d a=%.2f t=%.1f contact %.3f : " % (p, alpha, t, f[p//20])+"  ".join("B%d=%.4f" % (k, v) for k, v in enumerate(X.mean(0)))+"  (err ~%.4f)" % (X.std(0, ddof=1).max()/ns**.5 if ns > 1 else 0), flush=True)
