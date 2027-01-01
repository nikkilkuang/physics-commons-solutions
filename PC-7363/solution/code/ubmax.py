"""Maximize over all admissible weights (every bin free) the upper bound B_l(alpha;f) >= Sigma(alpha;f) after l+1 generations (blib.py): mirror ascent with the explicit part of the gradient.
usage: ubmax.py p alpha l start U iters eta seed out [Ufinal nfinal]    environment QD: theta=2 pi/QD (default 20).  start as in bound0.py (contact weight | opt | file.npy | wild:k | holes:k | up:file.npy = p/2 -> p refinement)"""
import os, sys, json, time, numpy as np
from blib import *
from bound0 import start
p, alpha, l, sp, U, iters, eta, seed, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
Uf, nf = (int(sys.argv[10]), int(sys.argv[11])) if len(sys.argv) > 11 else (131072, 4); QD = int(os.environ.get('QD', 20)); d = p//QD; assert d*QD == p; al = np.zeros(p, bool); al[d:p-d+1] = True; t0 = time.time(); half = p//2
f = start(sp, p, d); f = f/f.mean(); al &= f > 0; mom = 0; av = np.zeros(p); nav = 0      # bins that are empty at the start stay empty and do not enter the smoothing
for it in range(iters):
    r = bounds(f, alpha, l, U, seed*1000+it)[l]; g = np.where(al, r['g'], 0)/alpha; g -= np.sum(f*g)/p; mom = 0.5*mom+0.5*g if it else g
    m = mom.copy(); a = np.arange(d+4, p-d-3); o = al.astype(float); m[a] = (o[a-1]*mom[a-1]+6*mom[a]+o[a+1]*mom[a+1])/(o[a-1]+6+o[a+1])      # weak smoothing of the bulk part over the occupied bins (transfer >= 1/2 for every mode)
    if it % 10 == 0: print("p=%d a=%.2f l=%d %s it %d B=%.4f(%.4f) gap %.3f f %s min %.2g t %.0f" % (p, alpha, l, sp, it, r['B'], r['err'], alpha*np.max(np.where(al, m, -9)), " ".join("%.2f" % x for x in f[d:d+8]), f[al].min(), time.time()-t0), flush=True)
    if it >= iters*2//3: av += f; nav += 1
    f = np.where(al, f*np.exp(np.clip(eta*(1 if it < iters*2//3 else .4)*m, -.5, .5)), 0); f = sym(f); f = f/f.mean()
f = av/nav; R = [bounds(f, alpha, max(l, 0), Uf, 777+s) for s in range(nf)]; B = np.array([[x['B'] for x in r] for r in R]); e = np.array([x['err'] for x in R[0]])/nf**.5; e = np.maximum(e, B.std(0, ddof=1)/nf**.5 if nf > 1 else 0)
print("FINAL p=%d a=%.2f l=%d %s  %s  KS %.1f f %s min %.2g fail %g t %.0f" % (p, alpha, l, sp, " ".join("B%d=%.4f(%.4f)" % (k, B[:, k].mean(), e[k]) for k in range(l+1)), ks(f)[0], " ".join("%.2f" % x for x in f[d:d+8]), f[al].min(), sum(x['fail'] for r in R for x in r), time.time()-t0), flush=True)
open(out, "a").write(json.dumps(dict(p=p, qd=QD, alpha=alpha, l=l, start=sp, U=U, iters=iters, B=B.mean(0).tolist(), err=e.tolist(), KS=ks(f)[0], f=[round(float(x), 5) for x in f[:half+1]]))+"\n")
