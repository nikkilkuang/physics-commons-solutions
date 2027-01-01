"""Production kernel for  (dg/dl)^2 = max(0, -lap g + r g + g^3 - h - s(x))  (implicit Euler, red-black projected SOR, float32).
Reference implementations: lattice_u.py, lattice_fast.py (Gauss-Seidel, omega = 1)."""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np, lattice_fast as F
from numba import njit
@njit(fastmath=True, error_model='numpy', cache=True)
def _row(x, g, b, q1, q2, q3, q4, q, sh, nb, ia2, idl2, K0, ia6, r, ti, om):
    H = x.shape[0]; m = np.float32(0); two = np.float32(2); three = np.float32(3); zero = np.float32(0); four = np.float32(4)
    if sh == 0:
        for k in range(1, H): nb[k] = q[k]+q[k-1]
        nb[0] = q[0]+q[H-1]
    else:
        for k in range(H-1): nb[k] = q[k]+q[k+1]
        nb[H-1] = q[H-1]+q[0]
    for k in range(H):
        go = g[k]; g2 = go*go; R = ia6*go-ia2*(nb[k]+q1[k]+q2[k]+q3[k]+q4[k])+(r+g2)*go-b[k]; R = R if R > zero else zero
        K = K0+three*g2; A = idl2-three*go; D = K*K+four*A*R; y = two*R/(K+np.sqrt(D if D > zero else zero))
        y -= (R-y*(K+y*(A+y)))/(-K-y*(two*A+three*y)); y -= (R-y*(K+y*(A+y)))/(-K-y*(two*A+three*y))          # two Newton steps for the full cubic  R - K y - A y^2 - y^3 = 0
        xo = x[k]; e = go-y-xo; xn = xo+om*e; x[k] = xn if xn < go else go; e = e*ti; e = e*e; e = e*e; m += e*e
    return m
@njit(fastmath=True, error_model='numpy', cache=True)
def _sweep(x, g, b, nb, ia2, idl2, r, ti, om):
    L = x.shape[1]; H = x.shape[3]; K0 = np.float32(6)*ia2+r; ia6 = np.float32(6)*ia2; mx = np.float32(0)
    for c in range(2):
        for i in range(L):
            ip = i+1 if i+1 < L else 0; im = i-1 if i > 0 else L-1
            for j in range(L):
                jp = j+1 if j+1 < L else 0; jm = j-1 if j > 0 else L-1; o = 1-c
                mx += _row(x[c, i, j], g[c, i, j], b[c, i, j], x[o, ip, j], x[o, im, j], x[o, i, jp], x[o, i, jm], x[o, i, j], (i+j+c) & 1, nb, ia2, idl2, K0, ia6, r, ti, om)
    return mx
@njit(fastmath=True, error_model='numpy', cache=True)
def _evolve(g, b, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, snapl, snapf, tabmax, om):
    ia2 = np.float32(1/a**2); r = np.float32(r); om = np.float32(om); l = li; tab = np.zeros((tabmax, 8)); nt = 0; ns = 0; x = g.copy(); N = g.size
    gf = g.ravel(); xf = x.ravel(); gmax = 4/li**2; nb = np.empty(g.shape[3], np.float32); w0 = np.zeros(N, np.float32); dp = 1.0
    while l < lmax-1e-9 and nt < tabmax:
        d = min(dl, frac*l, lmax-l); idl2 = np.float32(1/d**2); ti = np.float32(1/max(tol*d, 3e-7*gmax)); n = 0; ex = np.float32(d/dp); dp = d
        for k in range(N): xf[k] = gf[k]-ex*w0[k]          # extrapolated starting value
        while n < maxsweep:
            m = _sweep(x, g, b, nb, ia2, idl2, r, ti, om); n += 1
            if m < 1: break
        l += d; a1 = a2 = a3 = a4 = a5 = 0.0; na = 0; gm = 0.0; di = 1/d
        for k in range(N):
            v = float(xf[k]); w = (float(gf[k])-v)*di; a1 += v; v2 = v*v; a2 += v2; a3 += w; a4 += w*w; a5 += v2*v2; na += w > 1e-3; gm = max(gm, abs(v))
        for k in range(N): w0[k] = gf[k]-xf[k]; gf[k] = xf[k]
        gmax = gm
        tab[nt, 0] = l; tab[nt, 1] = a1/N; tab[nt, 2] = a2/N; tab[nt, 3] = a3/N; tab[nt, 4] = a4/N; tab[nt, 5] = a5/N; tab[nt, 6] = na/N; tab[nt, 7] = n; nt += 1
        if ns < len(snapl) and l >= snapl[ns]-1e-6: snapf[ns] = g; ns += 1
        if a3/N < stop_rate: break
    return tab[:nt]
@njit(cache=True)
def _flag(act, c, i, j, L):
    ip = i+1 if i+1 < L else 0; im = i-1 if i > 0 else L-1; jp = j+1 if j+1 < L else 0; jm = j-1 if j > 0 else L-1
    act[c, i, j] = 1; o = 1-c; act[o, i, j] = 1; act[o, ip, j] = 1; act[o, im, j] = 1; act[o, i, jp] = 1; act[o, i, jm] = 1
@njit(fastmath=True, error_model='numpy', cache=True)
def _evolve_act(g, b, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, snapl, snapf, tabmax, om, nfull, kin):
    """same scheme as _evolve; a row is swept only while it or a neighbouring row changes by more than the tolerance. Rows at rest in the
    previous step start inactive; every nfull-th step all rows start active.
    kin = 0: equation (U), (dg/dl)^2 = force;   kin = 1: zero-temperature relaxation, -dg/dl = force (same static states)."""
    ia2 = np.float32(1/a**2); r = np.float32(r); om = np.float32(om); l = li; tab = np.zeros((tabmax, 8)); nt = 0; ns = 0; x = g.copy(); N = g.size; L = g.shape[1]; H = g.shape[3]
    gmax = 4/li**2; nb = np.empty(H, np.float32); w0 = np.zeros_like(g); dp = 1.0; act = np.ones((2, L, L), np.uint8); mov = np.ones((2, L, L), np.uint8); K0 = np.float32(6)*ia2+r; ia6 = np.float32(6)*ia2
    A = np.zeros((2, L, L, 6))
    while l < lmax-1e-9 and nt < tabmax:
        d = min(dl, frac*l, lmax-l); idl2 = np.float32(1/d**2); th = max(tol*d, 3e-7*gmax); ti = np.float32(1/th); ex = np.float32(d/dp); dp = d; tot = 0; di = 1/d; Kd = K0
        if kin == 1: idl2 = np.float32(0); Kd = np.float32(K0+1/d)
        if nt % nfull == 0: act[:] = 1; mov[:] = 1
        for c in range(2):
            for i in range(L):
                for j in range(L):
                    if mov[c, i, j]:
                        _flag(act, c, i, j, L); u, v, w = x[c, i, j], g[c, i, j], w0[c, i, j]
                        for k in range(H): u[k] = v[k]-ex*w[k]
        touched = act.copy()
        for sw in range(maxsweep):
            n = 0
            for c in range(2):
                for i in range(L):
                    ip = i+1 if i+1 < L else 0; im = i-1 if i > 0 else L-1
                    for j in range(L):
                        if act[c, i, j] == 0: continue
                        jp = j+1 if j+1 < L else 0; jm = j-1 if j > 0 else L-1; o = 1-c; act[c, i, j] = 0; touched[c, i, j] = 1; n += 1
                        if _row(x[c, i, j], g[c, i, j], b[c, i, j], x[o, ip, j], x[o, im, j], x[o, i, jp], x[o, i, jm], x[o, i, j], (i+j+c) & 1, nb, ia2, idl2, Kd, ia6, r, ti, om) >= 1: _flag(act, c, i, j, L)
            tot += n
            if n == 0: break
        l += d; gm = 0.0
        for c in range(2):
            for i in range(L):
                for j in range(L):
                    if touched[c, i, j] == 0: continue
                    u, v, w = x[c, i, j], g[c, i, j], w0[c, i, j]; a1 = a2 = a3 = a4 = a5 = 0.0; na = 0; m = 0.0
                    for k in range(H):
                        z = float(u[k]); y = float(v[k])-z; w[k] = y; v[k] = u[k]; y *= di; a1 += z; z2 = z*z; a2 += z2; a3 += y; a4 += y*y; a5 += z2*z2; na += y > 1e-3; m = max(m, abs(y)); gm = max(gm, abs(z))
                    q = A[c, i, j]; q[0] = a1; q[1] = a2; q[2] = a3; q[3] = a4; q[4] = a5; q[5] = na; mov[c, i, j] = m*d > 0.1*th
        if nt % nfull == 0: gmax = gm
        s = np.zeros(6)
        for c in range(2):
            for i in range(L):
                for j in range(L):
                    for k in range(6): s[k] += A[c, i, j, k]
                    if touched[c, i, j] and mov[c, i, j] == 0:
                        for k in (2, 3, 5): A[c, i, j, k] = 0.0
                        for k in range(H): w0[c, i, j, k] = np.float32(0)
        tab[nt, 0] = l
        for k in range(6): tab[nt, k+1] = s[k]/N
        tab[nt, 7] = tot/(2*L*L); nt += 1
        if ns < len(snapl) and l >= snapl[ns]-1e-6: snapf[ns] = g; ns += 1
        if s[2]/N < stop_rate and nt % nfull == 1: break
    return tab[:nt]
def noise(L, a, seed): return F.pack(np.random.default_rng(seed).standard_normal((L, L, L), dtype=np.float32)*np.float32(a**-1.5))
def run(L, a, r, h, seed, lmax, dl=0.1, li=0.5, frac=0.01, tol=1e-4, maxsweep=100000, snaps=(), stop_rate=0.0, s=None, om=1.4, nfull=10, kin=0, g_start=None):
    """relaxation from g = +infinity; columns: l, <g>, <g^2>, <-dg/dl>, <(dg/dl)^2>, <g^4>, moving fraction (rate > 1e-3), sweeps"""
    s = noise(L, a, seed) if s is None else s; g = np.float32(4/li**2)+s*np.float32(li**4/112); b = s+np.float32(h); sl = np.array(sorted(snaps), float)
    sf = np.zeros((max(1, len(sl)), *g.shape), np.float32) if len(sl) else np.zeros((1, 1, 1, 1, 1), np.float32)
    n = int(1000+lmax/dl+2*max(0, np.log(lmax/li))/frac)
    if g_start is not None: g = np.full_like(g, g_start)
    if nfull: return _evolve_act(g, b, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, sl, sf, n, om, nfull, kin), sf, g
    return _evolve(g, b, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, sl, sf, n, om), sf, g
