"""Duration of the largest avalanche on the upper hysteresis branch of (U), for the two kinetics that share all static states:
   kin = 0: (dg/dl)^2 = force  (equation (U));      kin = 1: -dg/dl = force  (zero-temperature relaxation of the random-field problem).
For each noise sample h is lowered quasi-statically (branch_sor.settle); the state before the largest jump is kept, the jump is located again with
steps dh/nref, and from the state just before it the field is lowered by one more small step and the motion is followed in time with either kinetics.
usage: avalanche.py out.npz nproc L a nsamp r hstart dh mstop nref lmax [seed0]"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time; import numpy as np, lattice_sor as F, lattice_fast as P
from branch_sor import settle, NOS
def sweep(g, s, r, a, d, h, dh, n, mstop):
    """lower h by dh at most n times; return state, field and step index just before the largest drop of <g>, the drop, and the last state"""
    m0 = settle(g, s+np.float32(h), r, a, d)[0]; best = (-1.0, None, None)
    for k in range(n):
        old = g.copy(); h1 = h-dh; m = settle(g, s+np.float32(h1), r, a, d)[0]
        if m0-m > best[0]: best = (m0-m, old, h)
        h, m0 = h1, m
        if m < mstop: break
    return best
def follow(g, s, h, r, a, kin, lmax, dl=0.1, tol=5e-4, stop=2e-7):
    g = g.copy(); m0 = float(g.mean()); t = F._evolve_act(g, s+np.float32(h), r, a, 1e6, 1e6+lmax, dl, 1.0, tol, 100000, stop, *NOS, int(lmax/dl)+100, 1.4, 10, kin)
    return np.concatenate([[0], t[:, 0]-1e6]), np.concatenate([[0], m0-t[:, 1]]), g
if __name__ == '__main__':
    A = sys.argv; out, nproc, L, a, ns, r = A[1], int(A[2]), int(A[3]), float(A[4]), int(A[5]), float(A[6]); hstart, dh, mstop = map(float, A[7:10]); nref = int(A[10]); lmax = float(A[11]); s0 = int(A[12]) if len(A) > 12 else 0
    d = 0.8/max(abs(r), 0.5); grid = np.unique(np.concatenate([np.arange(0, 20, 0.2), np.geomspace(20, lmax, 200)]))
    def one(seed):
        t0 = time.time(); s = F.noise(L, a, seed); g = F.run(L, a, r, hstart, seed, 6.0, tol=5e-4, s=s)[2]
        J, gb, hb = sweep(g, s, r, a, d, hstart, dh, 1000, mstop); t1 = time.time()
        J2, gc, hc = sweep(gb, s, r, a, d, hb, dh/nref, 2*nref, -9); C = []; T = []
        for kin in (0, 1):
            t, D, ge = follow(gc, s, hc-dh/nref, r, a, kin, lmax); C.append(np.interp(grid, t, D)); T.append([np.interp(q*D[-1], D, t) for q in (0.1, 0.5, 0.9, 0.99)]+[t[-1], D[-1]])
        return J, hb, J2, hc, np.array(C), np.array(T), t1-t0, time.time()-t1
    F.run(8, a, 0, 0, 1, 1.0); t0 = time.time()
    with P.pool(nproc) as p: R = p.map(one, range(s0, s0+ns), chunksize=1)
    J, HB, J2, HC = (np.array([x[i] for x in R]) for i in range(4)); C = np.array([x[4] for x in R]); T = np.array([x[5] for x in R])
    np.savez(out, L=L, a=a, r=r, J=J, HB=HB, J2=J2, HC=HC, C=C, T=T, grid=grid, dh=dh, nref=nref, s0=s0); e = lambda x: x.std()/max(1, ns-1)**.5
    print(f"L={L} a={a} r={r} n={ns}: jump {J.mean():.4f}+-{e(J):.4f}, refined {J2.mean():.4f}+-{e(J2):.4f}; h {HC.mean():+.5f}", end='')
    for k in (0, 1): print(f" | kin={k}: t10={T[:,k,0].mean():.1f}+-{e(T[:,k,0]):.1f} t50={T[:,k,1].mean():.1f}+-{e(T[:,k,1]):.1f} t90={T[:,k,2].mean():.1f}+-{e(T[:,k,2]):.1f} t99={T[:,k,3].mean():.1f}+-{e(T[:,k,3]):.1f} end={T[:,k,4].mean():.0f} jump={T[:,k,5].mean():.4f}", end='')
    print(f" [{np.mean([x[6] for x in R]):.0f}+{np.mean([x[7] for x in R]):.0f}s per run, {time.time()-t0:.0f}s]", flush=True)
