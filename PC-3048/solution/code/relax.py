"""Relaxation of the scaled A3 equation (U) from g = +infinity at fixed (r,h) in d = 3, many noise samples.
usage: relax.py out.npz nproc L a nsamp lmax r1,r2,.. h1,h2,.. [seed0] [dl] [tol] [snap times, comma separated or '-'] [antithetic 0/1] [stop: mean velocity at which a run ends, default 2e-6]
Saved: curves D[ir,ih,sample,col,time] with col = <g>, <g^2>, <-g'>, <g'^2>, <g^4>, moving fraction;   last time of motion T;
spectra at the snapshot times:  R[..,snap,bin] = Re <g_q s_-q>/(L a)^d (response function dg_q/ds_q, since <s_q s_-q> = V),  C = <|g_q|^2>/V."""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time; import numpy as np, lattice_sor as F, lattice_fast as P
def spectra(g, s, a):
    """radially averaged response and correlation; bins of width 2 pi/(L a), first bin = q=0"""
    L = g.shape[0]; V = (L*a)**3; G = np.fft.rfftn(g.astype(np.float64)-g.mean())*a**3; S = np.fft.rfftn(s.astype(np.float64)-s.mean())*a**3
    k = np.fft.fftfreq(L)*L; kz = np.arange(L//2+1); K = np.sqrt(k[:, None, None]**2+k[None, :, None]**2+kz[None, None, :]**2); w = np.full(K.shape, 2.0); w[:, :, 0] = 1; w[:, :, -1] = 1
    b = np.rint(K).astype(int).ravel(); nb = L//2+1; n = np.bincount(b, w.ravel(), nb)[:nb]; f = lambda X: np.bincount(b, (w*X).ravel(), nb)[:nb]/n/V
    return f((G*S.conj()).real), f(np.abs(G)**2)
if __name__ == '__main__':
    A = sys.argv; out, nproc, L, a, ns, lmax = A[1], int(A[2]), int(A[3]), float(A[4]), int(A[5]), float(A[6]); rs = [float(v) for v in A[7].split(',')]; hs = [float(v) for v in A[8].split(',')]
    s0 = int(A[9]) if len(A) > 9 else 0; dl = float(A[10]) if len(A) > 10 else 0.1; tol = float(A[11]) if len(A) > 11 else 5e-4
    snaps = [] if len(A) <= 12 or A[12] == '-' else [float(v) for v in A[12].split(',')]; anti = len(A) > 13 and A[13] == '1'; stop = float(A[14]) if len(A) > 14 else 2e-6
    grid = np.concatenate([np.arange(0.5, 10, 0.1), np.arange(10, lmax+0.01, 0.5)]); F.run(8, a, 0, 0, 1, 1.0)
    def one(j):
        r, h, sd = j; s = F.noise(L, a, sd//2 if anti else sd)*np.float32(-1 if anti and sd % 2 else 1)
        t, sf, g = F.run(L, a, r, h, sd, lmax, dl=dl, tol=tol, om=1.4, stop_rate=stop, snaps=snaps, s=s)
        c = np.array([np.interp(grid, t[:, 0], t[:, k]) for k in range(1, 7)], np.float32); late = grid > t[-1, 0]; c[2, late] = 0; c[3, late] = 0; c[5, late] = 0
        k = np.where(t[:, 3] > 1e-4)[0]; S = P.unpack(s) if snaps else None; sp = [spectra(P.unpack(sf[i] if t[-1, 0] >= v-1e-6 else g), S, a) for i, v in enumerate(sorted(snaps))]
        return c, t[k[-1], 0] if len(k) else 0.0, t[-1, 0], np.array(sp, np.float32) if snaps else None, t[:, 7].sum()
    sh = (len(rs), len(hs), ns); D = np.zeros((*sh, 6, len(grid)), np.float32); T = np.zeros(sh); E = T.copy(); SP = np.zeros((*sh, len(snaps), 2, L//2+1), np.float32) if snaps else np.zeros(1); t0 = time.time()
    jobs = [(r, h, s0+s) for r in rs for h in hs for s in range(ns)]
    with P.pool(nproc) as p:
        for n, (c, tl, te, sp, w) in enumerate(p.imap(one, jobs, chunksize=1)):
            i, k = divmod(n, len(hs)*ns); j, s = divmod(k, ns); D[i, j, s] = c; T[i, j, s] = tl; E[i, j, s] = te
            if snaps: SP[i, j, s] = sp
            if s == ns-1:
                m = D[i, j, :, 0, -1]; q = lambda x: D[i, j, :, 0, np.argmin(abs(grid-x))].mean()
                print(f"L={L} a={a} r={rs[i]:.3f} h={hs[j]:.4f} m_end={m.mean():+.4f} sd={m.std():.4f} [{m.min():+.3f},{m.max():+.3f}] l_last={T[i,j].mean():.1f}+-{T[i,j].std():.1f} (max {T[i,j].max():.1f}) <g>(3,5,10,20)={q(3):+.3f} {q(5):+.3f} {q(10):+.3f} {q(min(20,lmax)):+.3f} [{time.time()-t0:.0f}s]", flush=True)
                np.savez(out, L=L, a=a, rs=rs, hs=hs, grid=grid, D=D, T=T, E=E, SP=SP, snaps=np.array(sorted(snaps)), dl=dl, tol=tol, s0=s0, anti=anti)
