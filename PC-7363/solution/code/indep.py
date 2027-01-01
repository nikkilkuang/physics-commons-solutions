"""Independent check (numpy only, no code shared with pd.c/pdlib.py): plain population dynamics of recursion (R) at fixed alpha from the planted start.
float64, i.i.d. Poisson degrees, H=f*nu by FFT, sequential multiplication of the incoming messages with renormalization.
usage: indep.py contactA|weight.npy alpha U T Tmeas seed [p]  -> prints q(t) and, over the last Tmeas iterations, q, e=E log Z_ij, E log Z_i, Sigma=alpha e-E log Z_i"""
import sys, numpy as np, time
A, alpha, U, T, Tm, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); p = int(sys.argv[7]) if len(sys.argv) > 7 else 200
theta_bins = p//20; f = np.load(A) if A.endswith('.npy') else np.array([1.0 if min(a, p-a) > theta_bins else (float(A) if min(a, p-a) == theta_bins else 0.0) for a in range(p)]); f = f/f.mean()
rng = np.random.default_rng(seed); ang = 2*np.pi*np.arange(p)/p; fk = np.fft.rfft(f); nu = np.zeros((U, p)); nu[:, 0] = 1.0; hist = []; acc = []; t0 = time.time(); ar = np.arange(p)
for t in range(T):
    H = np.maximum(np.fft.irfft(np.fft.rfft(nu, axis=1)*np.conj(fk), n=p, axis=1), 0.0)       # H(a)=sum_b f(b-a) nu(b)   (f even)
    H[H < 1e-13] = 0.0
    HH = np.concatenate([H, H], axis=1).ravel(); D = rng.poisson(2*alpha, U); new = np.ones((U, p)); logz = np.zeros(U); order = np.argsort(-D); Ds = D[order]
    for k in range(Ds[0]):
        n = np.searchsorted(-Ds, -k, side='left'); b = rng.choice(p, n, p=f/p); j = rng.integers(0, U, n)     # rows with D>k
        new[:n] *= HH[(j*2*p+p-b)[:, None]+ar]                                                                       # H_k(a-b)
        if k % 4 == 3: s = new[:n].max(1); new[:n] /= s[:, None]; logz[:n] += np.log(s)
    s = new.sum(1); lz = logz+np.log(s/p); new /= s[:, None]; b = rng.choice(p, U, p=f/p); j = rng.integers(0, U, U); le = np.log(np.einsum('ia,ia->i', new, HH[(j*2*p+p-b)[:, None]+ar]))
    nu = new; q = ((nu@np.cos(ang))**2+(nu@np.sin(ang))**2).mean(); hist.append(q)
    if t >= T-Tm: acc.append((q, le.mean(), lz.mean(), alpha*le.mean()-lz.mean()))
    if q < 0.02: break
acc = np.array(acc) if acc else np.zeros((1, 4)); nb = min(5, len(acc)); bl = np.array([x.mean(0) for x in np.array_split(acc, nb)]); m = acc.mean(0); er = bl.std(0, ddof=1)/nb**.5 if nb > 1 else 0*m
print("indep A=%s alpha=%.2f p=%d U=%d T=%d seed=%d | q(t): %s | last %d: q=%.4f(%.4f) e=%.5f(%.5f) lz=%.4f(%.4f) Sigma=%.4f(%.4f) t=%.0fs" % (A, alpha, p, U, len(hist), seed, " ".join("%d:%.3f" % (i+1, hist[i]) for i in sorted(set([0, 1, 4, 9, 19, 39, 59, 79, 99, 149, 199, len(hist)-1])) if i < len(hist)), len(acc), m[0], er[0], m[1], er[1], m[2], er[2], m[3], er[3], time.time()-t0), flush=True)
