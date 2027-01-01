"""Fast kernel for the minimal scaled A3 equation (same scheme as lattice_u.py, which is kept as the reference version):
   (dg/dl)^2 = max(0, -lap g + r g + g^3 - h - s(x)) ,  implicit Euler, red-black Gauss-Seidel, compact two-sublattice storage."""
import numpy as np
from numba import njit
def pack(A):
    L = A.shape[0]; i, j = np.meshgrid(np.arange(L), np.arange(L), indexing='ij'); out = np.empty((2, L, L, L//2), A.dtype)
    for c in range(2):
        o = (i+j+c) & 1
        for m in range(L//2): out[c, :, :, m] = A[i, j, 2*m+o]
    return out
def unpack(B):
    L = B.shape[1]; i, j = np.meshgrid(np.arange(L), np.arange(L), indexing='ij'); A = np.empty((L, L, L), B.dtype)
    for c in range(2):
        o = (i+j+c) & 1
        for m in range(L//2): A[i, j, 2*m+o] = B[c, :, :, m]
    return A
@njit(fastmath=True, error_model='numpy', cache=True)
def _row(x, g, b, nb, idl2, K0, ia6, r, ti):
    """update one row; x: new field, g: old field, b = h + s, nb = sum of neighbours * ia2.
    returns sum (|change|/t)^8, t = 1/ti : being < 1 implies max |change| < t (a form of max-norm that vectorises)"""
    m = np.float32(0); two = np.float32(2); three = np.float32(3); zero = np.float32(0); four = np.float32(4)
    for k in range(x.shape[0]):
        go = g[k]; g2 = go*go; R = ia6*go-nb[k]+(r+g2)*go-b[k]; R = R if R > zero else zero
        K = K0+three*g2; A = idl2-three*go          # (1/dl^2 - 3g) y^2 + K y = R  (y^3 dropped: relative size y dl^2)
        y = two*R/(K+np.sqrt(K*K+four*A*R))
        xn = go-y; e = (xn-x[k])*ti; x[k] = xn; e = e*e; e = e*e; m += e*e
    return m
@njit(fastmath=True, error_model='numpy', cache=True)
def _sweep(x, g, b, ia2, idl2, r, ti):
    L = x.shape[1]; H = x.shape[3]; K0 = np.float32(6)*ia2+r; ia6 = np.float32(6)*ia2; nb = np.empty(H, np.float32); mx = np.float32(0)
    for c in range(2):
        for i in range(L):
            ip = i+1 if i+1 < L else 0; im = i-1 if i > 0 else L-1
            for j in range(L):
                jp = j+1 if j+1 < L else 0; jm = j-1 if j > 0 else L-1
                o = (i+j+c) & 1; q = x[1-c, i, j]; q1 = x[1-c, ip, j]; q2 = x[1-c, im, j]; q3 = x[1-c, i, jp]; q4 = x[1-c, i, jm]
                if o == 0:
                    for k in range(1, H): nb[k] = ia2*(q1[k]+q2[k]+q3[k]+q4[k]+q[k]+q[k-1])
                    nb[0] = ia2*(q1[0]+q2[0]+q3[0]+q4[0]+q[0]+q[H-1])
                else:
                    for k in range(H-1): nb[k] = ia2*(q1[k]+q2[k]+q3[k]+q4[k]+q[k]+q[k+1])
                    nb[H-1] = ia2*(q1[H-1]+q2[H-1]+q3[H-1]+q4[H-1]+q[H-1]+q[0])
                mx += _row(x[c, i, j], g[c, i, j], b[c, i, j], nb, idl2, K0, ia6, r, ti)
    return mx
@njit(fastmath=True, error_model='numpy', cache=True)
def _evolve(g, b, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, snapl, snapf, tabmax):
    ia2 = np.float32(1/a**2); r = np.float32(r); l = li; tab = np.zeros((tabmax, 8)); nt = 0; ns = 0; x = g.copy(); N = g.size
    gf = g.ravel(); xf = x.ravel(); gmax = 1.0
    while l < lmax-1e-9 and nt < tabmax:
        d = min(dl, frac*l, lmax-l); idl2 = np.float32(1/d**2); n = 0; t = max(tol*d, 3e-7*gmax)
        while n < maxsweep:
            m = _sweep(x, g, b, ia2, idl2, r, np.float32(1/t)); n += 1
            if m < 1: break
        l += d; a1 = a2 = a3 = a4 = a5 = 0.0; act = 0; gmax = 0.0; di = 1/d
        for k in range(N):
            v = float(xf[k]); w = (float(gf[k])-v)*di; a1 += v; v2 = v*v; a2 += v2; a3 += w; a4 += w*w; a5 += v2*v2
            act += w > 1e-4; gmax = max(gmax, abs(v))
        g[:] = x
        tab[nt, 0] = l; tab[nt, 1] = a1/N; tab[nt, 2] = a2/N; tab[nt, 3] = a3/N; tab[nt, 4] = a4/N; tab[nt, 5] = a5/N; tab[nt, 6] = act/N; tab[nt, 7] = n; nt += 1
        if ns < len(snapl) and l >= snapl[ns]-1e-6: snapf[ns] = g; ns += 1
        if a3/N < stop_rate: break
    return tab[:nt]
def run(L, a, r, h, seed, lmax, dl=0.02, li=0.5, frac=0.01, tol=2e-3, maxsweep=20000, snaps=(), stop_rate=0.0, s=None):
    """table columns: l, <g>, <g^2>, <-dg/dl>, <(dg/dl)^2>, <g^4>, fraction of moving sites, sweeps"""
    if s is None: s = np.random.default_rng(seed).standard_normal((L, L, L), dtype=np.float32)*np.float32(a**-1.5)
    g = np.float32(4/li**2)+s*np.float32(li**4/112); g = pack(g); b = pack(s+np.float32(h))
    sl = np.array(sorted(snaps), float); sf = np.zeros((max(1, len(sl)), *g.shape), np.float32) if len(sl) else np.zeros((1, 1, 1, 1, 1), np.float32)
    tab = _evolve(g, b, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, sl, sf, int(1000+lmax/dl+2*max(0, np.log(lmax/li))/frac))
    return tab, sf, g
def job(a):
    t, sf, g = run(*a[:-1], **a[-1]); return t
def pool(n=16):
    import multiprocessing as mp; return mp.get_context('fork').Pool(n)
def curves(jobs, grid, p):
    """(njobs, len(grid), 7): columns 1..7 of the table interpolated on grid"""
    return np.array([np.array([np.interp(grid, t[:, 0], t[:, c]) for c in range(1, 8)]).T for t in p.imap(job, jobs, chunksize=1)])
