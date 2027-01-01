"""Minimal scaled A3 equation in d = 3 (weak-noise scaling limit),
      (dg/dl)^2 = max(0, -lap g + r g + g^3 - h - s(x)),  dg/dl <= 0,  <s s> = delta(x-y),  g ~ 4/l^2 as l -> 0,
on a periodic cubic lattice (spacing a).  Implicit Euler in l; every step is solved by red-black Gauss-Seidel started from the
old field, which converges monotonically from above to the maximal solution (comparison principle).
Serial kernel; use one process per disorder sample (driver: sample_mean)."""
import numpy as np, os
from numba import njit
@njit(fastmath=True, cache=True)
def _run(g, s, r, h, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, snapl, snapf, tabmax):
    L = g.shape[0]; ia2 = 1/a**2; l = li; tab = np.zeros((tabmax, 8)); nt = 0; ns = 0; x = g.copy(); N = L**3
    while l < lmax-1e-12 and nt < tabmax:
        d = min(dl, frac*l, lmax-l); idl2 = 1/d**2; n = 0
        while n < maxsweep:
            m = 0.0
            for color in range(2):
                for i in range(L):
                    ip = i+1 if i+1 < L else 0; im = i-1 if i > 0 else L-1
                    for j in range(L):
                        jp = j+1 if j+1 < L else 0; jm = j-1 if j > 0 else L-1
                        for k in range((i+j+color) & 1, L, 2):
                            kp = k+1 if k+1 < L else 0; km = k-1 if k > 0 else L-1
                            nb = x[ip, j, k]+x[im, j, k]+x[i, jp, k]+x[i, jm, k]+x[i, j, kp]+x[i, j, km]
                            go = g[i, j, k]; R = (6*go-nb)*ia2+r*go+go*go*go-h-s[i, j, k]
                            if R > 0:
                                K = 6*ia2+r+3*go*go; A = idl2-3*go
                                y = 2*R/(K+np.sqrt(K*K+4*A*R))
                                y -= (A*y*y+K*y-R+y*y*y)/(2*A*y+K+3*y*y)
                                xn = go-y
                            else: xn = go
                            e = abs(xn-x[i, j, k]); x[i, j, k] = xn
                            if e > m: m = e
            n += 1
            if m < tol*d: break
        l += d; a1 = a2 = a3 = a4 = a5 = 0.0; act = 0
        for i in range(L):
            for j in range(L):
                for k in range(L):
                    v = x[i, j, k]; w = (g[i, j, k]-v)/d; g[i, j, k] = v
                    a1 += v; a2 += v*v; a3 += w; a4 += w*w; a5 += v**4
                    if w > 1e-6: act += 1
        tab[nt, 0] = l; tab[nt, 1] = a1/N; tab[nt, 2] = a2/N; tab[nt, 3] = a3/N; tab[nt, 4] = a4/N; tab[nt, 5] = a5/N; tab[nt, 6] = act/N; tab[nt, 7] = n; nt += 1
        if ns < len(snapl) and l >= snapl[ns]-1e-9: snapf[ns] = g; ns += 1
        if a3/N < stop_rate: break
    return tab[:nt]
def noise3(L, a, seed, amp=1.0): return amp*np.random.default_rng(seed).standard_normal((L, L, L))/a**1.5
def run3(L, a, r, h, seed, lmax, dl=0.02, li=0.25, frac=0.02, tol=1e-3, maxsweep=5000, snaps=(), stop_rate=0.0, noise=1.0, s=None):
    """table columns: l, <g>, <g^2>, <-dg/dl>, <(dg/dl)^2>, <g^4>, fraction of moving sites, sweeps"""
    if s is None: s = noise3(L, a, seed, noise)
    g = 4/li**2+s*li**4/112; sl = np.array(sorted(snaps), float); sf = np.zeros((max(1, len(sl)), L, L, L)) if len(sl) else np.zeros((1, 1, 1, 1))
    tab = _run(g, s, float(r), float(h), a, li, lmax, dl, frac, tol, maxsweep, stop_rate, sl, sf, int(1000+lmax/dl+np.log(lmax/li)/frac*2))
    return tab, sf, s, g
def meanfield(r, h, lmax, li=0.25, dl=1e-3):
    """uniform solution of the same equation without noise (RK4)"""
    ls = [li]; gs = [4/li**2]; l, g = li, 4/li**2; f = lambda g: -np.sqrt(max(0.0, r*g+g**3-h))
    while l < lmax:
        d = min(dl, 0.005*l); k1 = f(g); k2 = f(g+d/2*k1); k3 = f(g+d/2*k2); k4 = f(g+d*k3); g += d*(k1+2*k2+2*k3+k4)/6; l += d; ls.append(l); gs.append(g)
    return np.array(ls), np.array(gs)
def _job(a): 
    kw = a[-1]; t, sf, s, g = run3(*a[:-1], **kw); return t, g.mean(), (g**2).mean()
def pool(n=16):
    import multiprocessing as mp; return mp.get_context('fork').Pool(n)
def curves(jobs, grid, p):
    """jobs: list of (L,a,r,h,seed,lmax,kwargs); returns array (njobs, len(grid), 7) interpolated on grid"""
    out = []
    for t, gm, g2 in p.imap(_job, jobs, chunksize=1):
        out.append(np.array([np.interp(grid, t[:, 0], t[:, c]) for c in range(1, 8)]).T)
    return np.array(out)
