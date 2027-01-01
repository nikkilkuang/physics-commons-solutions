"""Upper hysteresis branch of (U) (maximal static solution) followed quasi-statically for decreasing h, fast version of upper_branch.py:
zero-temperature relaxation with implicit steps d < 1/|r| (each step has a unique solution, so the field never leaves the maximal branch), active rows only.
Records for every sample the field and the size of the largest jump of <g>, and m(h).
usage: branch_sor.py out.npz nproc L a nsamp r1,r2,.. hstart dh mstop [seed0]     (fields hstart, hstart-dh, ... until <g> < mstop)"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time; import numpy as np, lattice_sor as F, lattice_fast as P
NOS = np.zeros(0), np.zeros((1, 1, 1, 1, 1), np.float32)
def settle(g, b, r, a, d, tol=3e-4, stop=1e-6, om=1.4):
    t = F._evolve_act(g, b, r, a, 1e6, 1e6+4e4*d, d, 1.0, tol, 100000, stop, *NOS, 40100, om, 10, 1); return t[-1, 1], len(t), t[:, 7].sum()
def branch(L, a, r, seed, hstart, dh, mstop, nmax=400):
    s = F.noise(L, a, seed); g = F.run(L, a, r, hstart, seed, 6.0, tol=5e-4, s=s)[2]; d = 0.8/max(abs(r), 0.5); H = [hstart]; M = []; W = 0    # start: dynamics (U) with small steps
    while True:
        m, n, w = settle(g, s+np.float32(H[-1]), r, a, d); M.append(m); W += w
        if m < mstop or len(H) >= nmax: return np.array(H), np.array(M), W
        H.append(H[-1]-dh)
def pad(X):
    n = max(len(x) for x in X); return np.array([np.concatenate([x, np.full(n-len(x), np.nan)]) for x in X], np.float32)
if __name__ == '__main__':
    A = sys.argv; out, nproc, L, a, ns = A[1], int(A[2]), int(A[3]), float(A[4]), int(A[5]); rs = [float(v) for v in A[6].split(',')]; hstart, dh, mstop = map(float, A[7:10]); s0 = int(A[10]) if len(A) > 10 else 0
    branch(8, a, -0.5, 0, 0.1, 0.05, -0.3)
    def one(j): t = time.time(); return (*branch(L, a, j[0], j[1], hstart, dh, mstop), time.time()-t)
    J = np.zeros((len(rs), ns)); HJ = J.copy(); MB = J.copy(); MA = J.copy(); curves = []; t0 = time.time()
    with P.pool(nproc) as p:
        for n, (H, M, W, cpu) in enumerate(p.imap(one, [(r, s0+s) for r in rs for s in range(ns)], chunksize=1)):
            i, s = divmod(n, ns); D = -np.diff(M); k = D.argmax(); J[i, s] = D[k]; HJ[i, s] = 0.5*(H[k]+H[k+1]); MB[i, s] = M[k]; MA[i, s] = M[k+1]; curves.append(np.array([H, M]))
            if s == ns-1:
                e = lambda x: x.std()/max(1, ns-1)**.5
                print(f"L={L} a={a} r={rs[i]:.3f} n={ns}: jump {J[i].mean():.4f} +- {e(J[i]):.4f} [{J[i].min():.3f},{J[i].max():.3f}] rms {np.sqrt((J[i]**2).mean()):.4f}  h_jump {HJ[i].mean():+.5f} +- {e(HJ[i]):.5f} (sd {HJ[i].std():.5f})  m before {MB[i].mean():.3f} after {MA[i].mean():.3f}  cpu/run {cpu:.0f}s [{time.time()-t0:.0f}s]", flush=True)
                np.savez(out, L=L, a=a, rs=rs, J=J, HJ=HJ, MB=MB, MA=MA, hstart=hstart, dh=dh, s0=s0, HC=pad([c[0] for c in curves]), MC=pad([c[1] for c in curves]))
