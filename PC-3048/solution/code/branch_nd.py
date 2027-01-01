"""Quasi-static descending branch of (U) in d = 2..5 (same procedure as branch_sor.py, lattice code of lattice_nd.py).
usage: branch_nd.py out.npz nproc d L a nsamp r1,r2,.. hstart dh mstop [seed0]     (fields hstart, hstart-dh, ... until <g> < mstop)"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, multiprocessing as mp; import numpy as np, lattice_nd as F
from branch_sor import pad
NOS = np.zeros(0), np.zeros((1, 1, 1, 1), np.float32)
def branch(d, L, a, r, seed, hstart, dh, mstop, nmax=400, tol=3e-4, stop=1e-6, om=1.4):
    s = F.noise(d, L, a, seed); g = F.run(d, L, a, r, hstart, seed, 6.0, tol=5e-4, s=s)[2]; dl = 0.8/max(abs(r), 0.5); H = [hstart]; M = []; nbr, par = F.geometry(d, L)
    while True:
        m = F._evolve(g, s+np.float32(H[-1]), nbr, par, d, r, a, 1e6, 1e6+4e4*dl, dl, 1.0, tol, 100000, stop, *NOS, 40100, om, 10, 1)[-1, 1]; M.append(m)
        if m < mstop or len(H) >= nmax: return np.array(H), np.array(M)
        H.append(H[-1]-dh)
if __name__ == '__main__':
    A = sys.argv; out, nproc, d, L, a, ns = A[1], int(A[2]), int(A[3]), int(A[4]), float(A[5]), int(A[6]); rs = [float(v) for v in A[7].split(',')]; hstart, dh, mstop = map(float, A[8:11]); s0 = int(A[11]) if len(A) > 11 else 0
    branch(d, 4, a, -0.5, 0, 0.1, 0.05, -0.3); J = np.zeros((len(rs), ns)); HJ = J.copy(); MB = J.copy(); MA = J.copy(); curves = []; t0 = time.time()
    def one(j): t = time.time(); return (*branch(d, L, a, j[0], j[1], hstart, dh, mstop), time.time()-t)
    with mp.get_context('fork').Pool(nproc) as p:
        for n, (H, M, cpu) in enumerate(p.imap(one, [(r, s0+s) for r in rs for s in range(ns)], chunksize=1)):
            i, s = divmod(n, ns); D = -np.diff(M); k = D.argmax(); J[i, s] = D[k]; HJ[i, s] = 0.5*(H[k]+H[k+1]); MB[i, s] = M[k]; MA[i, s] = M[k+1]; curves.append(np.array([H, M]))
            if s == ns-1:
                e = lambda x: x.std()/max(1, ns-1)**.5
                print(f"d={d} L={L} a={a} r={rs[i]:.3f} n={ns}: jump {J[i].mean():.4f} +- {e(J[i]):.4f} [{J[i].min():.3f},{J[i].max():.3f}] rms {np.sqrt((J[i]**2).mean()):.4f}  h_jump {HJ[i].mean():+.5f} +- {e(HJ[i]):.5f} (sd {HJ[i].std():.5f})  m before {MB[i].mean():.3f} after {MA[i].mean():.3f}  cpu/run {cpu:.0f}s [{time.time()-t0:.0f}s]", flush=True)
                np.savez(out, d=d, L=L, a=a, rs=rs, J=J, HJ=HJ, MB=MB, MA=MA, hstart=hstart, dh=dh, s0=s0, HC=pad([c[0] for c in curves]), MC=pad([c[1] for c in curves]))
