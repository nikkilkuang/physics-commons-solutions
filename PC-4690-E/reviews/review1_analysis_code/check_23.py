"""Lemma 2.3 (a), (b), numerically, for the 12 rescaled orbits of check_24: upward/downward zeros per least period, winding number of Gamma about 0, injectivity, window of 1/T, (2.2)."""
import numpy as np
from dde import *
pairs = [(2.0, 3, 2.46400142, 2), (1.8, 5, 2.07458959, 4), (2.5, 4, 2.81027659, 3), (3.0, 7, 3.35106286, 5), (2.2, 9, 2.33785288, 8), (1.75, 2, 2.52589151, 1)]; good = 0
for p in pairs:
    for a, k in (p[:2], p[2:]):
        x, P, z, e = orbit(a, M=60, iters=400, tol=2e-14); L = P/a; T = L/(1+k*L); X = lambda s: x(np.mod(s, P))
        u = lambda t: X(a*(1+k*L)*t)                                         # the rescaled solution, delay 1, parameter mu = a(1+kL)
        t = np.linspace(0, T, 200001)+.37*T; v, w = u(t), u(t-1); s = np.sign(v); up = int(((s[1:] > 0) & (s[:-1] < 0)).sum()); dn = int(((s[1:] < 0) & (s[:-1] > 0)).sum())
        th = np.unwrap(np.arctan2(w, v)); wind = (th[-1]-th[0])/(2*np.pi)
        zz = t[1:][s[1:]*s[:-1] < 0]; gaps = np.array([zz[1]-zz[0], T-(zz[1]-zz[0])])
        q = np.arange(0, 200000, 400); A = np.stack([v[q], w[q]], 1); D = np.hypot(A[:, None, 0]-A[None, :, 0], A[:, None, 1]-A[None, :, 1]); D[np.diag_indices(len(q))] = 9; idx = np.arange(len(q)); sep = np.minimum(abs(idx[:, None]-idx[None]), len(q)-abs(idx[:, None]-idx[None])); inj = D[sep > 25].min()
        ok = up == dn == 1 and abs(wind-1) < 1e-9 and k < 1/T < k+.5 and 0 < 1-k*T < gaps.min() and inj > 0; good += ok
        print('alpha=%.8f k=%d: upward %d, downward %d, winding %.6f, 1/T=%.5f, 1-kT=%.5f < gaps %.5f %.5f, min distance of non-neighbouring points %.4f %s' % (a, k, up, dn, wind, 1/T, 1-k*T, *gaps, inj, 'ok' if ok else '*** FAILS'))
print(good, 'of 12')
