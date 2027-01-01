"""Maximal static solution of  -lap g + r g + g^3 = h + s(x)  followed quasi-statically for decreasing h (upper hysteresis branch).
Gauss-Seidel from above with a step that never overshoots the local root, hence monotone convergence to the maximal solution.
usage: upper_branch.py out.npz nproc L a nsamp r1,r2,.. hmax hmin dh [seed0]"""
import os; os.environ['NUMBA_NUM_THREADS'] = '1'; os.environ['OMP_NUM_THREADS'] = '1'
import sys, time, numpy as np, lattice_fast as F
from numba import njit
@njit(fastmath=True, error_model='numpy', cache=True)
def _srow(x, b, nb, K0, ia6, r, ti):
    m = np.float32(0); zero = np.float32(0); three = np.float32(3)
    for k in range(x.shape[0]):
        g = x[k]; R = ia6*g-nb[k]+(r+g*g)*g-b[k]; R = R if R > zero else zero
        z = abs(g)+R/K0; y = R/(K0+three*z*z); x[k] = g-y; e = y*ti; e = e*e; e = e*e; m += e*e
    return m
@njit(fastmath=True, error_model='numpy', cache=True)
def _ssweep(x, b, ia2, r, ti):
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
                mx += _srow(x[c, i, j], b[c, i, j], nb, K0, ia6, r, ti)
    return mx
@njit(fastmath=True, error_model='numpy', cache=True)
def _descend(x, s, r, a, hs, tol, maxsweep):
    ia2 = np.float32(1/a**2); r = np.float32(r); n = len(hs); m = np.zeros(n); m2 = np.zeros(n); sw = np.zeros(n); xf = x.ravel(); N = x.size; b = s.copy()
    for t in range(n):
        b[:] = s+np.float32(hs[t]); k = 0
        while k < maxsweep:
            e = _ssweep(x, b, ia2, r, np.float32(1/tol)); k += 1
            if e < 1: break
        u = v = 0.0
        for i in range(N): u += xf[i]; v += float(xf[i])**2
        m[t] = u/N; m2[t] = v/N; sw[t] = k
    return m, m2, sw
def branch(L, a, r, seed, hs, tol=3e-6, maxsweep=100000):
    s = np.random.default_rng(seed).standard_normal((L, L, L), dtype=np.float32)*np.float32(a**-1.5); sp = F.pack(s)
    x = np.full_like(sp, 6.0); return _descend(x, sp, r, a, hs, tol, maxsweep)
if __name__ == '__main__':
    out, nproc, L, a, ns = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    rs = [float(v) for v in sys.argv[6].split(',')]; hmax, hmin, dh = map(float, sys.argv[7:10]); s0 = int(sys.argv[10]) if len(sys.argv) > 10 else 0
    hs = np.concatenate([np.linspace(1.0, hmax, 6)[:-1], np.arange(hmax, hmin-1e-12, -dh)]); branch(8, a, 0.0, 0, hs)
    def one(j): return branch(L, a, j[0], j[1], hs)
    M = np.zeros((len(rs), ns, len(hs))); M2 = M.copy(); t0 = time.time()
    with F.pool(nproc) as p:
        for n, (m, m2, sw) in enumerate(p.imap(one, [(r, s0+s) for r in rs for s in range(ns)], chunksize=1)):
            i, s = divmod(n, ns); M[i, s] = m; M2[i, s] = m2
            if s == ns-1:
                d = -np.diff(M[i], axis=1); J = d.max(1); hj = hs[1:][d.argmax(1)]
                print(f"L={L} a={a} r={rs[i]:.3f}: largest jump {J.mean():.4f} +- {J.std()/ns**.5:.4f} (min {J.min():.3f} max {J.max():.3f}) at h={hj.mean():.4f} sd {hj.std():.4f}  [{time.time()-t0:.0f}s]", flush=True)
                np.savez(out, L=L, a=a, rs=rs, hs=hs, M=M, M2=M2)
