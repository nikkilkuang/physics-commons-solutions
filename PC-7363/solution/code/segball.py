"""B_0(alpha;.) along straight segments from its maximizer f* to weights on the boundary of the ball KL(f|flat)<=KLmax in which a larger value would have to lie (same starting weights as ballsearch.py).
Common random numbers along each segment (inverse Poisson cdf of fixed uniforms).  Reports whether B_0 decreases from f* outwards and whether it is concave.
usage: segball.py alpha s0 kind seed0 seed1 N out [ntab]"""
import sys, json, numpy as np
from bound0 import xlogx
alpha, s0, kind, seed0, seed1, N, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; p = 200; d = p//20; half = p//2; n = half-d+1; al = np.zeros(p, bool); al[d:p-d+1] = True
full = lambda h: np.r_[np.zeros(d), h, h[:-1][::-1], np.zeros(d-1)]; KL = lambda f: float(np.mean(xlogx(f/f.mean()))-np.log(p/al.sum())); KLmax = (np.log(p)-s0)/alpha-np.log(p/al.sum())
B = [json.loads(l) for l in open("../runs/ballsearch.jsonl")]; top = np.mean([r["f"] for r in B if r["kind"] != "holes" and r["alpha"] == alpha], axis=0); fs = np.r_[top, top[1:-1][::-1]]; fs /= fs.mean()      # mean of the end points of all ascents = maximizer
def direction(kind, r):
    if kind == "white": return r.normal(size=n)
    if kind.startswith("smooth"): c = float(kind[6:]); x = np.arange(n); K = np.exp(-.5*((x[:, None]-x)/c)**2)+1e-9*np.eye(n); return np.linalg.cholesky(K)@r.normal(size=n)
    if kind == "spikes": z = np.zeros(n); z[r.choice(n, r.integers(1, 6), replace=False)] = 1.; return z
    if kind == "contact": return np.exp(-np.arange(n)/r.uniform(.3, 12))*r.choice([-1, 1], p=[.2, .8])+.1*r.normal(size=n)
    if kind == "holes": z = np.zeros(n); z[r.choice(n, r.integers(1, 3), replace=False)] = -1.; return z
def counts(lam, U):                          # inverse cdf of Poisson(lam_b), lam_b < 3 or so
    C = np.zeros(U.shape); term = np.exp(-lam); cum = term.copy(); k = 0
    while True:
        m = U > cum; C += m; k += 1
        if not m.any() or k > 60: return C
        term = term*lam/k; cum = cum+term
def B0crn(f, U):
    f = f/f.mean(); sup = f > 0; lf = np.where(sup, np.log(np.where(sup, f, 1)), 0.); lk = np.fft.rfft(lf).real; zk = np.fft.rfft((~sup).astype(float)).real; h = []
    for u in np.array_split(U, max(1, len(U)//4096)):
        C = np.fft.rfft(counts(2*alpha*f/p, u), axis=1); bad = np.fft.irfft(C*zk, n=p, axis=1) > .5; L = np.fft.irfft(C*lk, n=p, axis=1); L[bad] = -1e9; L -= L.max(1)[:, None]; mu = np.exp(L); mu /= mu.sum(1)[:, None]; h.append(-xlogx(mu).sum(1))
    return np.log(p)-alpha*float(np.mean(xlogx(f)))-np.concatenate(h).mean()
T = np.linspace(0, 1, 11)
for seed in range(seed0, seed1+1):
    z = direction(kind, np.random.default_rng(1000+seed)); lo, hi = 0., 40.
    for _ in range(60): mid = (lo+hi)/2; lo, hi = (mid, hi) if KL(full(np.exp(mid*z))) < KLmax else (lo, mid)
    fe = full(np.exp(lo*z)); fe = fe/fe.mean(); V = []
    for rep in range(3): U = np.random.default_rng(50000+10*seed+rep).random((N, p)); V.append([B0crn((1-t)*fs+t*fe, U) for t in T])
    V = np.array(V); v = V.mean(0); D1 = np.diff(V, axis=1); D2 = np.diff(V, 2, axis=1); m1, e1 = D1.mean(0), D1.std(0, ddof=1)/3**.5; m2, e2 = D2.mean(0), D2.std(0, ddof=1)/3**.5
    open(out, "a").write(json.dumps(dict(alpha=alpha, kind=kind, seed=seed, B=v.tolist(), d1=m1.tolist(), e1=e1.tolist(), d2=m2.tolist(), e2=e2.tolist()))+"\n")
    print("%-9s seed %3d: B_0(t) %s | max first difference %.4f, max second difference %.4f (err ~%.4f)" % (kind, seed, " ".join("%.3f" % x for x in v), m1.max(), m2.max(), e2.mean()), flush=True)
