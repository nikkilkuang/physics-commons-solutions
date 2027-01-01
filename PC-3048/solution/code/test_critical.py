"""Full-memory model of fpoly_lattice.py (additive noise, mu4 = 0) against the scaled equation (U), same noise sample, d = 3, no fit parameter.
Log time of the full model: l_hat(t) = 2 sqrt(g0/g_MF(t)), with g_MF the noise-free run at the A3 point ((U) without noise: g = 4/l^2).
usage: test_critical.py nproc L a r h1,h2,.. seeds g0,g0,.. lmax [out.npz]"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, multiprocessing as mp; import numpy as np, fpoly_lattice as Q, lattice_sor as F
mu3 = 1/3
def mfrun(g0, lmax):
    f, V, S, _ = Q.model(mu3); l0 = np.sqrt(np.pi**2/6/(mu3*g0)); nd = int((lmax*l0*1.05+16)/np.log(2)); o, _ = Q.run(1, 3, 0.0, [0.0], V, S, ndouble=nd); return 2*np.sqrt(g0/((o[:, 1]-f)/(1-f))), nd, l0
def full(j):
    L, a, r, h, sd, g0, lmax = j; t0 = time.time(); lh, nd, l0 = mfrun(g0, lmax); unit = mu3*g0**3; f, V, S, _ = Q.model(mu3, mu1=r*mu3*g0**2, sigma=h*unit)
    s = np.random.default_rng(sd).standard_normal((L, L, L), dtype=np.float32)*np.float32(a**-1.5); o, _ = Q.run(L, 3, mu3*g0**2/a**2/(1-f)**2, s*unit, V, S, ndouble=nd, tol=1e-10*min(1, g0/0.1))
    return lh, (o[:, 1]-f)/(1-f)/g0, o[:, 3]*(l0/(1-f)/g0)**2, time.time()-t0
def mini(j):
    L, a, r, h, sd, lmax = j; t, _, _ = F.run(L, a, r, h, sd, lmax, dl=0.02, frac=0.005, tol=3e-4); return t[:, 0], t[:, 1], t[:, 4], 0.0
if __name__ == '__main__':
    A = sys.argv; np_, L, a, r = int(A[1]), int(A[2]), float(A[3]), float(A[4]); hs = [float(v) for v in A[5].split(',')]; seeds = [int(v) for v in A[6].split(',')]; g0s = [float(v) for v in A[7].split(',')]; lmax = float(A[8])
    F.run(8, a, 0, 0, 1, 1.0); f, V, S, _ = Q.model(mu3); Q.run(4, 3, 0.01, np.zeros(64), V, S, ndouble=2); t0 = time.time(); cs = [(h, sd) for h in hs for sd in seeds]
    with mp.get_context('fork').Pool(np_) as p:
        a1 = p.map_async(full, [(L, a, r, h, sd, g0, lmax) for g0 in sorted(g0s) for h, sd in cs], chunksize=1); b1 = p.map_async(mini, [(L, a, r, h, sd, lmax) for h, sd in cs], chunksize=1); FU = a1.get(); MI = b1.get()
    pts = [x for x in (1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40) if x <= lmax]; sw = lambda l, m: np.interp(0, -m, l) if m[-1] < 0 else np.nan
    print(f'L={L} a={a} r={r}: <g>/g0 at l = '+' '.join('%6g' % x for x in pts)+' | l(<g>=0)   [%.0fs]' % (time.time()-t0)); save = {}
    for i, (h, sd) in enumerate(cs):
        for k, g0 in reversed(list(enumerate(sorted(g0s)))):
            l, m, v2, cpu = FU[k*len(cs)+i]; print(f'h={h:+.3f} sample {sd} full g0={g0:<6g}    '+' '.join('%6.3f' % np.interp(x, l, m) for x in pts)+f' | {sw(l, m):6.2f}   (final {m[-1]:+.3f}, cpu {cpu:.0f}s)'); save[f'full_{h}_{sd}_{g0}'] = np.array([l, m, v2], np.float32)
        l, m, v2, _ = MI[i]; print(f'h={h:+.3f} sample {sd} equation (U)      '+' '.join('%6.3f' % np.interp(x, l, m) for x in pts)+f' | {sw(l, m):6.2f}   (final {m[-1]:+.3f})', flush=True); save[f'mini_{h}_{sd}'] = np.array([l, m, v2], np.float32)
    if len(A) > 9: np.savez(A[9], **save)
