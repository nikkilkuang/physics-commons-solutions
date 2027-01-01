"""Flat weights on a random symmetric set of allowed differences ("code" weights): f = p/k on k allowed bins, 0 elsewhere (all bins |a|<d and a random fraction of the others are forbidden).
From the planted start at fixed alpha: B_l and the vertex entropy for l=0..lmax. usage: holed.py p frac_kept seed U lmax alpha1 alpha2 ..."""
import sys, numpy as np
from blib import *
p, keep, seed, U, lmax = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); import os; d = p//int(os.environ.get("QD", 20)); rng = np.random.default_rng(seed)
n = p//2-d+1; m = np.zeros(p//2+1); m[d+rng.permutation(n)[:max(1, int(round(keep*n)))]] = 1; f = np.r_[m, m[1:-1][::-1]]; f /= f.mean(); D = np.log(f.max())
from pdlib import ks as _ks
import time
out = open(os.environ.get("LOG", os.devnull), "a"); KS = _ks(f)[0]
for al in map(float, sys.argv[6:]):
    t0 = time.time(); P = BPop(f, U=U, seed=seed+1); x, sx, B, h, q, er = D, 0., [], [], [], 0.
    for l in range(lmax+1):
        s = P.bstep(al, 1); B.append(np.log(p)-s['h']-al*x); h.append(s['h']); q.append(s['q']); er = float(np.hypot(s['sh'], al*sx)); x, sx = s['x'], s['sx']
        if h[-1] > .5*np.log(p): break                                      # decayed: the rest is slow (dense messages) and not needed
    dec = h[-1] > .5*np.log(p); i = [k for k in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 60) if k < len(B)]; i += [len(B)-1] if i[-1] != len(B)-1 else []
    line = "p=%d keep %.2f seed %d D %.4f KS %.1f a=%.2f logp-aD %.3f %s l=%d: B " % (p, keep, seed, D, KS, al, np.log(p)-al*D, "DECAYS " if dec else "stays  ", len(B)-1)+" ".join("%.3f" % B[k] for k in i)+" | h "+" ".join("%.2f" % h[k] for k in i)+" | q %.3f err %.3f t %.0f" % (q[-1], er, time.time()-t0)
    print(line, flush=True); out.write(line+"\n"); out.flush()
