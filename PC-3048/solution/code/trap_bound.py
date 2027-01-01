"""Checks of statement (vi) of Sec. 9 (finite response of the final plateau at the mean-field A3 point), d = 3, lattice constant a = 1, r = 0.
For each noise sample: g0, gh = final states at h = 0 and h < 0, w = g0 - gh.
 (1) density bound   P(|g0_i| < c for all i in S) <= eps^|S|,  eps = 2 c p (6/a^2 + c^2), p = (a^3/2pi)^(1/2), for S = site, pair of neighbours, site and its six neighbours
 (2) w <= W, where (-lap + (3/4) c^2 1[|g0|>=c]) W = |h|, and w <= (4|h|)^(1/3), site by site
 (3) sample average of W/|h| <= K(c) = integral dt of E_walk prod_i [eps + (1-eps) exp(-(3/4) c^2 tau_i(t))]   (Monte Carlo over walks)."""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, numpy as np, lattice_sor as F
from lattice_fast import unpack
from numba import njit
L, a, NS = 32, 1.0, 6; p = (a**3/2/np.pi)**.5; HS = (-0.02, -0.05, -0.1, -0.2); CS = (0.05, 0.10, 0.14)
lap = lambda u: sum(np.roll(u, 1, k)+np.roll(u, -1, k)-2*u for k in range(3))/a**2
def solve(V, h):
    x = np.full(V.shape, h/V.mean()); r = h-(V*x-lap(x)); D = V+6/a**2; z = r/D; q = z.copy(); rz = (r*z).sum()
    for _ in range(20000):
        Aq = V*q-lap(q); al = rz/(q*Aq).sum(); x += al*q; r -= al*Aq
        if abs(r).max() < 1e-9*h: break
        z = r/D; n = (r*z).sum(); q = z+n/rz*q; rz = n
    return x
@njit(cache=True)
def walk(seed, eps, kap, om, tmax, nw):
    """mean over walks of int_0^tmax prod_i [eps+(1-eps) exp(-kap tau_i)] dt and of the product at tmax"""
    np.random.seed(seed); M = 256; tau = np.zeros((M, M, M)); S = 0.0; E = 0.0
    for w in range(nw):
        vis = []; x = y = z = 0; t = 0.0; P = 1.0; A = 0.0
        while t < tmax:
            dt = min(np.random.exponential(1/om), tmax-t); u = tau[x, y, z]
            f0 = eps+(1-eps)*np.exp(-kap*u); A += P/f0*(eps*dt+(1-eps)*np.exp(-kap*u)*(1-np.exp(-kap*dt))/kap); tau[x, y, z] = u+dt; P *= (eps+(1-eps)*np.exp(-kap*(u+dt)))/f0; vis.append((x, y, z)); t += dt
            k = np.random.randint(6); s = 1 if k % 2 else -1
            if k < 2: x = (x+s) % M
            elif k < 4: y = (y+s) % M
            else: z = (z+s) % M
        S += A; E += P
        for i in vis: tau[i] = 0.0
    return S/nw, E/nw
cnt = np.zeros((len(CS), 3)); W = np.zeros((len(CS), NS)); chi = np.zeros((len(HS), NS)); ok = [-9.0, -9.0]
for s in range(NS):
    n = F.noise(L, a, s+1); g0 = unpack(F.run(L, a, 0.0, 0.0, s+1, 60.0, dl=0.05, tol=2e-5, s=n)[2]).astype(float); gs = [unpack(F.run(L, a, 0.0, h, s+1, 60.0, dl=0.05, tol=2e-5, s=n)[2]).astype(float) for h in HS]
    for j, c in enumerate(CS):
        b = abs(g0) < c; nb = [np.roll(b, q, k) for k in range(3) for q in (1, -1)]; cnt[j] += b.mean(), np.mean([(b & q).mean() for q in nb]), (b & np.logical_and.reduce(nb)).mean()
        U = solve(.75*c*c*(~b), 1.0); W[j, s] = U.mean()
        for h, g in zip(HS, gs): ok[0] = max(ok[0], ((g0-g)-abs(h)*U).max())
    for i, (h, g) in enumerate(zip(HS, gs)): chi[i, s] = (g0-g).mean()/abs(h); ok[1] = max(ok[1], (g0-g).max()-(4*abs(h))**(1/3))
for j, c in enumerate(CS):
    e = 2*c*p*(6/a**2+c*c); cn = cnt[j]/NS; kap = .75*c*c; T = 12/(kap*(1-e)); K, R = walk(7, e, kap, 6/a**2, T, 400)
    print(f'c={c:.2f} eps={e:.3f}: P(site)={cn[0]:.3f}<={e:.3f}  P(pair)={cn[1]:.4f}<={e**2:.4f}  P(site+6 neighbours)={cn[2]:.1e}<={e**7:.1e} | <W>/|h| = {W[j].mean():.1f}({W[j].std()/NS**.5:.1f}) <= K(c) = {K:.1f} (up to t={T:.0f}, product there {R:.1e})')
print('max over sites, samples, fields of w-W: %.1e, of w-(4|h|)^(1/3): %.1e' % tuple(ok))
print('response <w>/|h| at h =', HS, ':', ' '.join(f'{x:.2f}({y:.2f})' for x, y in zip(chi.mean(1), chi.std(1)/NS**.5)))
