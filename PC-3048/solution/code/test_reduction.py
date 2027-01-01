"""Full schematic MCT lattice model (convolution memory) versus the minimal scaled equation, same noise realisation, d = 3.
No fit parameter: the log-time variable is defined by the noise-free run, l_hat(t) = 2 sqrt(g0/g_MF(t)).
usage: test_reduction.py nproc L a"""
import os; os.environ['NUMBA_NUM_THREADS'] = '1'
import sys, numpy as np, multiprocessing as mp, time
import f123_lattice as Q, lattice_fast as F
np_, L, a = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); mu3 = 1/3; par = Q.a3_params(mu3); f = par[0]; grid = np.array([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7.])
def full(j):
    g0, h, seed, amp = j; xi0 = 1/a; Gam = mu3*g0**2*xi0**2; kap = Gam/(1-f)**2; unit = mu3*g0**3
    s = np.random.default_rng(seed).standard_normal((L, L, L), dtype=np.float32)*np.float32(a**-1.5)
    l0 = np.sqrt(np.pi**2/6/(mu3*g0)); nd = int((9*l0+12)/np.log(2))
    mf, _ = Q.run(1, 3, 0.0, [0.0], par, ndouble=nd); lh = 2*np.sqrt(g0/((mf[:, 1]-f)/(1-f)))
    o, last = Q.run(L, 3, kap, amp*s*unit/((1-f)*f), par, dsig=h*unit, ndouble=nd)
    return np.interp(grid, lh, (o[:, 1]-f)/(1-f)/g0)
def mini(j):
    h, seed, amp = j; s = np.random.default_rng(seed).standard_normal((L, L, L), dtype=np.float32)*np.float32(a**-1.5)
    t, _, _ = F.run(L, a, 0.0, h, 0, 7.5, dl=0.01, frac=0.005, tol=1e-3, s=amp*s); return np.interp(grid, t[:, 0], t[:, 1])
F.run(8, a, 0, 0, 1, 1.0); Q.run(4, 3, 0.01, np.zeros(64), par, ndouble=2)
g0s = (0.4, 0.2, 0.1, 0.05); hs = (0.0, -0.3); seeds = (0, 1)
with mp.get_context('fork').Pool(np_) as p:
    t0 = time.time(); A = p.map_async(full, [(g0, h, sd, 1.0) for h in hs for sd in seeds for g0 in g0s], chunksize=1); B = p.map_async(mini, [(h, sd, 1.0) for h in hs for sd in seeds]+[(h, 0, 0.0) for h in hs], chunksize=1)
    A = np.array(A.get()).reshape(len(hs), len(seeds), len(g0s), -1); B = np.array(B.get()); C = B[len(hs)*len(seeds):]; B = B[:len(hs)*len(seeds)].reshape(len(hs), len(seeds), -1)
print('scaled <g>/g0 on l_hat =', ' '.join('%7.1f' % v for v in grid), ' [%.0fs]' % (time.time()-t0))
for i, h in enumerate(hs):
    print('h=%.1f  minimal eq., no noise ' % h, ' '.join('%7.3f' % v for v in C[i]))
    for k, sd in enumerate(seeds):
        for m, g0 in enumerate(g0s): print('   seed %d full model g0=%.3f' % (sd, g0), ' '.join('%7.3f' % v for v in A[i, k, m]))
        print('   seed %d minimal equation  ' % sd, ' '.join('%7.3f' % v for v in B[i, k]), flush=True)
