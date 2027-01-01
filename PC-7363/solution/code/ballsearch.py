"""Search for the maximum of B_0(alpha;f) in the only region where it can exceed s0.  By (3), B_0>=s0 needs D(f)<=(log p-s0)/alpha, i.e. relative entropy KL(f|flat)=D(f)-D(flat)<=KLmax, a small ball around the flat weight.
Starts lie on the boundary KL=KLmax: random directions of different kinds (white noise, smooth random functions, sparse spikes, sparse holes, humps at the contact); then mirror ascent with the exact gradient.
usage: ballsearch.py alpha s0 kind seed N iters out [p]"""
import sys, json, numpy as np
from bound0 import B0, xlogx
alpha, s0, kind, seed, N, iters, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; p = int(sys.argv[8]) if len(sys.argv) > 8 else 200
d = p//20; half = p//2; n = half-d+1; r = np.random.default_rng(1000+seed); al = np.zeros(p, bool); al[d:p-d+1] = True
full = lambda h: np.r_[np.zeros(d), h, h[:-1][::-1], np.zeros(d-1)]                                       # values f_d..f_half -> symmetric array of length p
KL = lambda f: float(np.mean(xlogx(f/f.mean()))-np.log(p/al.sum())); KLmax = (np.log(p)-s0)/alpha-np.log(p/al.sum())
if kind == "white": z = r.normal(size=n)
elif kind.startswith("smooth"): c = float(kind[6:]); x = np.arange(n); K = np.exp(-.5*((x[:, None]-x)/c)**2)+1e-9*np.eye(n); z = np.linalg.cholesky(K)@r.normal(size=n)
elif kind == "spikes": z = np.zeros(n); z[r.choice(n, r.integers(1, 6), replace=False)] = 1.
elif kind == "contact": z = np.exp(-np.arange(n)/r.uniform(.3, 12))*r.choice([-1, 1], p=[.2, .8])+.1*r.normal(size=n)
elif kind == "holes": z = np.zeros(n); z[r.choice(n, r.integers(1, 3), replace=False)] = -1.
else: raise ValueError(kind)
lo, hi = 0., 40.
for _ in range(60):
    mid = (lo+hi)/2; lo, hi = (mid, hi) if KL(full(np.exp(mid*z))) < KLmax else (lo, mid)
f = full(np.exp(lo*z)); f = f/f.mean(); k0 = KL(f); rng = np.random.default_rng(seed); first = None
for it in range(iters):
    v, er, D, G, f = B0(f, alpha, N, rng); first = v if first is None else first; g = np.where(al, np.log(np.maximum(f, 1e-12))-2*G, 0); g -= np.sum(f*g)/p
    f = np.where(al, f*np.exp(np.clip(.4*g, -.5, .5)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f = f/f.mean()
v, er, D, G, f = B0(f, alpha, 16*N, rng)
open(out, "a").write(json.dumps(dict(alpha=alpha, s0=s0, kind=kind, seed=seed, p=p, N=N, iters=iters, KLmax=KLmax, KLstart=k0, Bstart=first, B0=v, err=er, KL=KL(f), fmin=float(f[al].min()), f=[round(float(x), 4) for x in f[:half+1]]))+"\n")
print("%-9s seed %3d: KL start %.4f B0 start %.3f -> end KL %.4f B0 %.4f(%.4f) f %s min %.2g" % (kind, seed, k0, first, KL(f), v, er, " ".join("%.2f" % x for x in f[d:d+4]), f[al].min()), flush=True)
