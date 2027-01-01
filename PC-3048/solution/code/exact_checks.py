"""Numerical checks of the exact statements of Sec. 9 on small lattices (d = 3, a = 1)."""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import numpy as np, lattice_sor as F
NOS = np.zeros(0), np.zeros((1, 1, 1, 1, 1), np.float32); L, a = 16, 1.0
def evolve(g, b, r, kin, T, dl, tol=5e-5):
    g = g.copy(); F._evolve_act(g, b, r, a, 1e6, 1e6+T, dl, 1.0, tol, 100000, 0.0, *NOS, int(T/dl)+100, 1.4, 1, kin); return g
def force(g, b, r):
    from lattice_fast import unpack
    u, s = unpack(g).astype(float), unpack(b).astype(float); return sum(2*u-np.roll(u, 1, k)-np.roll(u, -1, k) for k in range(3))/a**2+r*u+u**3-s
for r, h in ((0.0, 0.0), (0.0, -0.1), (-0.65, -0.05)):
    for seed in (1, 2):
        s = F.noise(L, a, seed); up = F.run(L, a, r, h, seed, 60.0, dl=0.05, tol=5e-5, s=s)[2]; lo = -F.run(L, a, r, -h, seed, 60.0, dl=0.05, tol=5e-5, s=-s)[2]
        g1 = F.run(L, a, r, h, seed, 2.0, dl=0.02, tol=5e-5, s=s)[2]; b = s+np.float32(h); M = 0.0; ok = -9.0; gu = g1.copy(); fr = g1.copy(); tr = 0.0
        # comparison: g(l1+l) <= f(l1 + l/sqrt(M)),  f = zero-temperature relaxation started from g(l1), l1 = 2
        U = [gu]; ls = [0.0]
        for k in range(20): gu = evolve(gu, b, r, 0, 1.0, 0.01); U.append(gu.copy()); ls.append(k+1.0); M = max(M, force(gu, b, r).max())
        M = max(M, force(g1, b, r).max()); fs = [g1.copy()]
        for k in range(20): fr = evolve(fr, b, r, 1, 1/np.sqrt(M), 0.005); M = max(M, force(fr, b, r).max()); fs.append(fr.copy())
        ok = max(float((u-f).max()) for u, f in zip(U[1:], fs[1:])); end = evolve(fs[-1], b, r, 1, 3000.0, 0.5)
        print(f'r={r:+.2f} h={h:+.2f} sample {seed}: max|upper-lower branch| = {np.abs(up-lo).max():.1e};  max|final(U)-final(relaxation)| = {np.abs(end-up).max():.1e};  static residual {np.abs(force(up, b, r)).max():.1e};  '
              f'max over sites and times of g_U(l1+l)-f(l1+l/sqrt(M)) = {ok:+.1e} (M={M:.2f}); means at l1+5: {U[5].mean():+.3f} <= {fs[5].mean():+.3f}', flush=True)
