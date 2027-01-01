"""Planted start at fixed alpha for any weight file: B_l and vertex entropy h_l until the state has decayed (h > half of log p) or lmax iterations are done.
usage: plant.py name file.npy k U lmax alpha1 alpha2 ... ; k>1: the weight is taken as a step function on the circle (bin a = [a-1/2,a+1/2]) and put on a k times finer grid (zero for |x|<theta)"""
import sys, os, time, numpy as np
from blib import *
name, fn, k, U, lmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); f = np.load(fn); p0 = len(f); d0 = int(np.argmax(f[:p0//2] > 0)) if "D0" not in os.environ else int(os.environ["D0"]); QD = int(os.environ.get("QD", 20)); d0 = p0//QD
if k > 1: p = k*p0; j = np.arange(p//2+1); b = np.floor(j/k+.5).astype(int); h = f[np.minimum(b, p0//2)]*(j >= k*d0); f = np.r_[h, h[1:-1][::-1]]
p = len(f); f = f/f.mean(); D = float(np.mean(xlogx(f))); KS = ks(f)[0]; out = open(os.environ.get("LOG", os.devnull), "a")
if __name__ == "__main__":
    for al in map(float, sys.argv[6:]):
        t0 = time.time(); P = BPop(f, U=U, seed=int(os.environ.get("SEED", 1))); x, sx, B, h, q, er = D, 0., [], [], [], 0.
        for l in range(lmax+1):
            s = P.bstep(al, 1); B.append(np.log(p)-s['h']-al*x); h.append(s['h']); q.append(s['q']); er = float(np.hypot(s['sh'], al*sx)); x, sx = s['x'], s['sx']
            if h[-1] > .6*np.log(p) or (l > 5 and q[-1] < .3): break
        dec = h[-1] > .6*np.log(p) or q[-1] < .3; i = [n for n in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 60) if n < len(B)]; i += [len(B)-1] if i[-1] != len(B)-1 else []
        line = "%s p=%d k=%d D %.4f KS %.1f a=%.2f logp-aD %.3f %s l=%d: B " % (name, p, k, D, KS, al, np.log(p)-al*D, "DECAYS" if dec else "stays ", len(B)-1)+" ".join("%.3f" % B[n] for n in i)+" | h "+" ".join("%.2f" % h[n] for n in i)+" | q %.3f err %.3f t %.0f" % (q[-1], er, time.time()-t0)
        print(line, flush=True); out.write(line+"\n"); out.flush()
