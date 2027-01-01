"""Equation (U) on a periodic hypercubic lattice in d = 2..5: same scheme as lattice_sor.py (implicit Euler, red-black projected SOR, active rows).
Storage (2, L^(d-1), L/2): sublattice, row (all coordinates but the last), position in the row.
usage (finite-size runs): lattice_nd.py out.npz nproc d L a nsamp lmax r1,.. h1,.. [seed0] [kin]"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import sys, time; import numpy as np
from numba import njit
def geometry(d, L):
    I = np.indices((L,)*(d-1)).reshape(d-1, -1); R = I.shape[1]; w = L**np.arange(d-2, -1, -1); nb = []
    for k in range(d-1):
        for s in (1, -1): J = I.copy(); J[k] = (J[k]+s) % L; nb.append(w@J)
    return np.stack(nb, 1).astype(np.int32), (I.sum(0) & 1).astype(np.int8)
def pack(A):
    L = A.shape[-1]; B = A.reshape(-1, L); par = np.indices(A.shape[:-1]).reshape(A.ndim-1, -1).sum(0) & 1; out = np.empty((2, len(B), L//2), A.dtype); r = np.arange(len(B))
    for c in range(2):
        o = (par+c) & 1
        for m in range(L//2): out[c, :, m] = B[r, 2*m+o]
    return out
def unpack(B, d):
    L = 2*B.shape[2]; n = B.shape[1]; A = np.empty((n, L), B.dtype); par = np.indices((L,)*(d-1)).reshape(d-1, -1).sum(0) & 1; r = np.arange(n)
    for c in range(2):
        o = (par+c) & 1
        for m in range(L//2): A[r, 2*m+o] = B[c, :, m]
    return A.reshape((L,)*d)
@njit(fastmath=True, error_model='numpy', cache=True)
def _row(x, g, b, xo, nbr, row, sh, nb, ia2, idl2, K0, iad, r, ti, om):
    H = x.shape[0]; m = np.float32(0); two = np.float32(2); three = np.float32(3); zero = np.float32(0); four = np.float32(4); q = xo[row]
    if sh == 0:
        for k in range(1, H): nb[k] = q[k]+q[k-1]
        nb[0] = q[0]+q[H-1]
    else:
        for k in range(H-1): nb[k] = q[k]+q[k+1]
        nb[H-1] = q[H-1]+q[0]
    for j in range(0, nbr.shape[1], 2):
        q1 = xo[nbr[row, j]]; q2 = xo[nbr[row, j+1]]
        for k in range(H): nb[k] += q1[k]+q2[k]
    for k in range(H):
        go = g[k]; g2 = go*go; R = iad*go-ia2*nb[k]+(r+g2)*go-b[k]; R = R if R > zero else zero
        K = K0+three*g2; A = idl2-three*go; D = K*K+four*A*R; y = two*R/(K+np.sqrt(D if D > zero else zero))
        y -= (R-y*(K+y*(A+y)))/(-K-y*(two*A+three*y)); y -= (R-y*(K+y*(A+y)))/(-K-y*(two*A+three*y))          # two Newton steps for the full cubic  R - K y - A y^2 - y^3 = 0
        xo_ = x[k]; e = go-y-xo_; xn = xo_+om*e; x[k] = xn if xn < go else go; e = e*ti; e = e*e; e = e*e; m += e*e
    return m
@njit(fastmath=True, error_model='numpy', cache=True)
def _evolve(g, b, nbr, par, d_, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, snapl, snapf, tabmax, om, nfull, kin):
    ia2 = np.float32(1/a**2); r = np.float32(r); om = np.float32(om); l = li; tab = np.zeros((tabmax, 8)); nt = 0; ns = 0; x = g.copy(); N = g.size; R = g.shape[1]; H = g.shape[2]; nz = nbr.shape[1]
    gmax = 4/li**2; nb = np.empty(H, np.float32); w0 = np.zeros_like(g); dp = 1.0; act = np.ones((2, R), np.uint8); mov = np.ones((2, R), np.uint8); K0 = np.float32(2*d_)*ia2+r; iad = np.float32(2*d_)*ia2
    A = np.zeros((2, R, 6))
    while l < lmax-1e-9 and nt < tabmax:
        d = min(dl, frac*l, lmax-l); idl2 = np.float32(1/d**2); th = max(tol*d, 3e-7*gmax); ti = np.float32(1/th); ex = np.float32(d/dp); dp = d; tot = 0; di = 1/d; Kd = K0
        if kin == 1: idl2 = np.float32(0); Kd = np.float32(K0+1/d)
        if nt % nfull == 0: act[:] = 1; mov[:] = 1
        for c in range(2):
            for i in range(R):
                if mov[c, i]:
                    act[c, i] = 1; act[1-c, i] = 1
                    for j in range(nz): act[1-c, nbr[i, j]] = 1
                    for k in range(H): x[c, i, k] = g[c, i, k]-ex*w0[c, i, k]
        touched = act.copy()
        for sw in range(maxsweep):
            n = 0
            for c in range(2):
                for i in range(R):
                    if act[c, i] == 0: continue
                    act[c, i] = 0; touched[c, i] = 1; n += 1
                    if _row(x[c, i], g[c, i], b[c, i], x[1-c], nbr, i, (par[i]+c) & 1, nb, ia2, idl2, Kd, iad, r, ti, om) >= 1:
                        act[c, i] = 1; act[1-c, i] = 1
                        for j in range(nz): act[1-c, nbr[i, j]] = 1
            tot += n
            if n == 0: break
        l += d; gm = 0.0
        for c in range(2):
            for i in range(R):
                if touched[c, i] == 0: continue
                a1 = a2 = a3 = a4 = a5 = 0.0; na = 0; m = 0.0
                for k in range(H):
                    z = float(x[c, i, k]); y = float(g[c, i, k])-z; w0[c, i, k] = y; g[c, i, k] = x[c, i, k]; y *= di; a1 += z; z2 = z*z; a2 += z2; a3 += y; a4 += y*y; a5 += z2*z2; na += y > 1e-3; m = max(m, abs(y)); gm = max(gm, abs(z))
                A[c, i, 0] = a1; A[c, i, 1] = a2; A[c, i, 2] = a3; A[c, i, 3] = a4; A[c, i, 4] = a5; A[c, i, 5] = na; mov[c, i] = m*d > 0.1*th
        if nt % nfull == 0: gmax = gm
        s = np.zeros(6)
        for c in range(2):
            for i in range(R):
                for k in range(6): s[k] += A[c, i, k]
                if touched[c, i] and mov[c, i] == 0:
                    A[c, i, 2] = 0.0; A[c, i, 3] = 0.0; A[c, i, 5] = 0.0
                    for k in range(H): w0[c, i, k] = np.float32(0)
        tab[nt, 0] = l
        for k in range(6): tab[nt, k+1] = s[k]/N
        tab[nt, 7] = tot/(2*R); nt += 1
        if ns < len(snapl) and l >= snapl[ns]-1e-6: snapf[ns] = g; ns += 1
        if s[2]/N < stop_rate and nt % nfull == 1: break
    return tab[:nt]
def noise(d, L, a, seed): return pack(np.random.default_rng(seed).standard_normal((L,)*d, dtype=np.float32)*np.float32(a**(-d/2)))
def run(d, L, a, r, h, seed, lmax, dl=0.1, li=0.5, frac=0.01, tol=5e-4, maxsweep=100000, snaps=(), stop_rate=0.0, s=None, om=1.4, nfull=10, kin=0, g_start=None):
    s = noise(d, L, a, seed) if s is None else s; g = np.float32(4/li**2)+s*np.float32(li**4/112); b = s+np.float32(h); nbr, par = geometry(d, L); sl = np.array(sorted(snaps), float)
    if g_start is not None: g = np.full_like(g, g_start)
    sf = np.zeros((max(1, len(sl)), *g.shape), np.float32) if len(sl) else np.zeros((1, 1, 1, 1), np.float32); n = int(1000+lmax/dl+2*max(0, np.log(lmax/li))/frac)
    return _evolve(g, b, nbr, par, d, r, a, li, lmax, dl, frac, tol, maxsweep, stop_rate, sl, sf, n, om, nfull, kin), sf, g
if __name__ == '__main__':
    A = sys.argv; out, nproc, d, L, a, ns, lmax = A[1], int(A[2]), int(A[3]), int(A[4]), float(A[5]), int(A[6]), float(A[7]); rs = [float(v) for v in A[8].split(',')]; hs = [float(v) for v in A[9].split(',')]
    s0 = int(A[10]) if len(A) > 10 else 0; kin = int(A[11]) if len(A) > 11 else 0; run(d, 4, a, 0, 0, 1, 1.0, kin=kin)
    grid = np.concatenate([np.arange(0.5, 10, 0.1), np.arange(10, lmax+0.01, 0.5)]); import multiprocessing as mp
    def one(j):
        r, h, sd = j; t0 = time.time(); t, _, _ = run(d, L, a, r, h, sd, lmax, stop_rate=2e-6, kin=kin); c = np.array([np.interp(grid, t[:, 0], t[:, k]) for k in range(1, 7)], np.float32); late = grid > t[-1, 0]; c[2, late] = 0; c[3, late] = 0; c[5, late] = 0
        k = np.where(t[:, 3] > 1e-4)[0]; return c, t[k[-1], 0] if len(k) else 0.0, t[-1, 0], time.time()-t0
    sh = (len(rs), len(hs), ns); D = np.zeros((*sh, 6, len(grid)), np.float32); T = np.zeros(sh); E = T.copy(); t0 = time.time()
    with mp.get_context('fork').Pool(nproc) as p:
        for n, (c, tl, te, w) in enumerate(p.imap(one, [(r, h, s0+s) for r in rs for h in hs for s in range(ns)], chunksize=1)):
            i, k = divmod(n, len(hs)*ns); j, s = divmod(k, ns); D[i, j, s] = c; T[i, j, s] = tl; E[i, j, s] = te
            if s == ns-1:
                m = D[i, j, :, 0, -1]; q = lambda x: D[i, j, :, 0, np.argmin(abs(grid-x))].mean()
                print(f"d={d} L={L} a={a} r={rs[i]:.3f} h={hs[j]:.4f} m_end={m.mean():+.4f} sd={m.std():.4f} [{m.min():+.3f},{m.max():+.3f}] l_last={T[i,j].mean():.1f}+-{T[i,j].std():.1f} <g>(3,5,10,20)={q(3):+.3f} {q(5):+.3f} {q(10):+.3f} {q(20):+.3f} [{time.time()-t0:.0f}s]", flush=True)
                np.savez(out, d=d, L=L, a=a, rs=rs, hs=hs, grid=grid, D=D, T=T, E=E, kin=kin, s0=s0)
