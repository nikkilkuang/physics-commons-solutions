"""Sec. 9(vii), test 3: is the static force proportional to the velocity in (U), F_s = Lambda v?  (d = 3, lattice constant 1)
For each noise sample: (1) relaxation of (U) from g = +infinity at fixed (r, h): m(l) = <g>, v(l) = -dm/dl;  (2) quasi-static descending branch m_s(h') for h' from h + 0.4 down to h, steps that shrink in proportion to h' - h;
static force F_s(l) = h_s(m(l)) - h, with h_s the inverse function of m_s, same sample.  Printed: v, F_s/v and F_s/v^2, both averaged over the samples in bins of v.
usage: friction_law.py ../data/friction_<name>.npz nproc L r h seed0 nsamp [lmax]      stored output: friction_law.out"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, numpy as np
import lattice_sor as F, lattice_fast as P
NOS = np.zeros(0), np.zeros((1, 1, 1, 1, 1), np.float32)


def settle(g, b, r, d, tol, stop): return F._evolve_act(g, b, r, 1., 1e6, 1e6+4e4*d, d, 1.0, tol, 100000, stop, *NOS, 40100, 1.4, 10, 1)[-1, 1]


def sample(a):
    L, r, h, seed, lmax = a; s = F.noise(L, 1., seed); t = F.run(L, 1., r, h, seed, lmax, dl=.05, tol=1e-4, stop_rate=2e-8, s=s)[0]
    H = h+.4*10**(-np.arange(0, 5.01, .05)); H = np.append(H, h); g = F.run(L, 1., r, H[0], seed, 6., tol=1e-4, s=s)[2]; d = .8/max(abs(r), .5)
    M = np.array([settle(g, s+np.float32(x), r, d, 2e-5, 2e-8) for x in H]); return t[:, 0], t[:, 1], t[:, 3], H, M


if __name__ == '__main__':
    A = sys.argv; out, nproc, L, r, h, s0, ns = A[1], int(A[2]), int(A[3]), float(A[4]), float(A[5]), int(A[6]), int(A[7]); lmax = float(A[8]) if len(A) > 8 else 200.; t0 = time.time()
    with P.pool(nproc) as p: R = p.map(sample, [(L, r, h, s, lmax) for s in range(s0, s0+ns)], chunksize=1)
    vb = 10**np.arange(-6, .01, .25); Q = np.full((ns, len(vb)), np.nan); X = []
    for k, (l, m, v, H, M) in enumerate(R):
        o = np.argsort(M); mu, j = np.unique(M[o], return_index=True); hs = np.interp(m, mu, H[o][j], left=np.nan, right=np.nan); Fs = hs-h; i0 = np.argmax(l > 2.); lv = np.log(np.maximum(v[i0:], 1e-12)); f = Fs[i0:]; X.append((l[-1], m[-1], M[-1]))
        for q, x in enumerate(np.log(vb)):                                                         # last passage of v through x
            w = np.where((lv[:-1] >= x) & (lv[1:] < x))[0]
            if len(w): w = w[-1]; Q[k, q] = f[w]+(f[w+1]-f[w])*(lv[w]-x)/(lv[w]-lv[w+1])
    np.savez(out, L=L, r=r, h=h, s0=s0, vb=vb, Fs=Q, end=np.array(X)); print(f'L={L} r={r} h={h}: {ns} samples, {time.time()-t0:.0f} s;  end of the runs l={np.mean([x[0] for x in X]):.0f}; <g> at the end {np.mean([x[1] for x in X]):.6f}, static {np.mean([x[2] for x in X]):.6f}')
    print('      v         F_s          F_s/v  (error)      F_s/v^2')
    for q in range(len(vb))[::-1]:
        x = Q[:, q]; ok = np.isfinite(x) & (x > 0)
        if ok.sum() >= max(2, ns//2): e = x[ok].std(ddof=1)/ok.sum()**.5; print(f'  {vb[q]:.2e}  {x[ok].mean():.3e}   {x[ok].mean()/vb[q]:.4f} ({e/vb[q]:.4f})   {x[ok].mean()/vb[q]**2:.4g}')
