"""Direct solution of (E) with the full memory kernel J, d = 3, at the value of mu3 g0 of the square-well A3 point (0.1345, i.e. l0 = 3.5), against the scaled
equation (U) (limit g0 -> 0) with the same noise.  Solver of fpoly_lattice.py (full memory integral), with the kernel
   (1-f) V_x(phi) = f + y + y^2 + (1-mu3) y^3 + y^4 + y^5 + sigma + s_x - mu1 y,   phi = f + (1-f) y,
for which the static equation is exactly  sigma + s_x = -(1-f)^2 kap lap y + mu1 y + mu3 y^3 + y^6/(1-y).  With g = y this is (E) up to terms of relative order g0 in the kernel J.
Only the product mu3 g0 matters in (E); mu3 = 4 is chosen (largest value with a monotonic kernel), so that g0 = 0.034.  Time: l = ln(t/t0)/l0, with t0 from the two-term critical law of the noise-free run,
mu3 g = 4 zeta(2)/x^2 + 24 zeta(3) ln(x)/x^3, x = ln(t/t0).
usage: full_e.py nproc L a r h1,h2,.. npairs lmax [mu3g0] [out.npz]
npairs: number of antithetic pairs of noise samples (s, -s).  Printed: averages over all samples; B = -d<g>/dl where <g> = 0, window: interval of l in which the slope stays
within 20 % of B; mean field: the same code without noise and gradient."""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, multiprocessing as mp; import numpy as np, fpoly_lattice as Q, lattice_sor as F
from scipy.optimize import brentq
from scipy.ndimage import uniform_filter1d
mu3 = 4.0; z2, z3 = np.pi**2/6, 1.2020569
def model(g0, r=0.0, h=0.0, f=1/3):
    Y = np.poly1d([1/(1-f), -f/(1-f)]); V = (f+Y+Y**2+(1-mu3)*Y**3+Y**4+Y**5+h*mu3*g0**3-r*mu3*g0**2*Y)/(1-f); return f, V.coeffs[::-1].copy(), np.array([1/(1-f), 0, 0, 0, 0, 0])
def origin(g0):
    """ln t0 of the noise-free critical run"""
    f, V, S = model(g0); o, _ = Q.run(1, 3, 0.0, [0.0], V, S, ndouble=400); g = (o[:, 1]-f)/(1-f); l = np.log(o[:, 0]); th = lambda x: (4*z2/x**2+24*z3*np.log(x)/x**3)/mu3
    k = [np.argmin(abs(l-v)) for v in (60, 120, 240)]; return [brentq(lambda q: th(l[i]-q)-g[i], -30, 30) for i in k]
def full(j):
    L, a, r, h, sd, g0, lmax, lt0 = j; f, V, S = model(g0, r, h); unit = mu3*g0**3; l0 = np.sqrt(z2/(mu3*g0)); nd = int((lmax*l0+lt0-np.log(1e-4))/np.log(2))+1
    if L == 1: s = np.array([0.0])
    else: s = np.random.default_rng(sd//2).standard_normal((L, L, L), dtype=np.float32)*np.float32((-1)**sd*a**-1.5)
    o, _ = Q.run(L, 3, mu3*g0**2/a**2/(1-f)**2, s*unit, V, S, ndouble=nd, tol=1e-10*min(1, g0/0.1)); return (np.log(o[:, 0])-lt0)/l0, (o[:, 1]-f)/(1-f)/g0
def mini(j):
    L, a, r, h, sd, lmax = j; t, _, _ = F.run(L, a, r, h, sd, lmax, dl=0.02, frac=0.005, tol=3e-4, s=F.noise(L, a, sd//2)*np.float32((-1)**sd)); return t[:, 0], t[:, 1]
def U0(h, r, fine):
    """(U) without noise"""
    g, l, out = 4/0.05**2, 0.05, []
    while l < fine[-1]:
        q = lambda x: np.sqrt(max(0.0, x**3+r*x-h)); d = min(0.002*max(l, 0.5), 0.02); k1 = q(g); k2 = q(g-d*k1/2); k3 = q(g-d*k2/2); k4 = q(g-d*k3); out.append((l, g)); g -= d*(k1+2*k2+2*k3+k4)/6; l += d
        if k1 < 1e-9: break
    o = np.array(out); return np.interp(fine, o[:, 0], o[:, 1])
def window(g, fine, w=0.2):
    s = uniform_filter1d(-np.gradient(g, fine), 21); c = np.where(g < 0)[0]
    if len(c) == 0: return (np.nan,)*4
    i = j = c[0]; B = s[c[0]]
    while i > 0 and abs(s[i]/B-1) < w: i -= 1
    while j < len(s)-1 and abs(s[j]/B-1) < w: j += 1
    return B, fine[c[0]], fine[j]-fine[i], g[i]-g[j]
if __name__ == '__main__':
    A = sys.argv; np_, L, a, r = int(A[1]), int(A[2]), float(A[3]), float(A[4]); hs = [float(v) for v in A[5].split(',')]; ns = 2*int(A[6]); lmax = float(A[7]); g0 = (float(A[8]) if len(A) > 8 else 0.1345)/mu3
    F.run(8, a, 0, 0, 1, 1.0); Q.run(4, 3, 0.01, np.zeros(64), *model(g0)[1:], ndouble=2); t0 = time.time(); lt = origin(g0); lt0 = lt[-1]; fine = np.arange(0.3, lmax, 0.005)
    print(f'L={L} a={a} r={r}: mu3 g0 = {mu3*g0:.4f}, l0 = {np.sqrt(z2/(mu3*g0)):.3f}, ln t0 = '+' '.join('%.3f' % v for v in lt)+f', {ns} samples (antithetic pairs)')
    with mp.get_context('fork').Pool(np_) as p:
        a1 = p.map_async(full, [(L, a, r, h, sd, g0, lmax, lt0) for h in hs for sd in range(ns)], chunksize=1); b1 = p.map_async(mini, [(L, a, r, h, sd, lmax) for h in hs for sd in range(ns)], chunksize=1); FU = a1.get(); MI = b1.get()
    pts = [x for x in (1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40) if x <= lmax]; save = dict(fine=fine, hs=hs, r=r, a=a, L=L, mu3g0=mu3*g0)
    print('      h                    <g>/g0 at l ='+' '.join('%6g' % x for x in pts)+' |  B     B/sqrt|h|  l(<g>=0)  window  its height')
    for i, h in enumerate(hs):
        C = np.array([[np.interp(fine, *q[i*ns+k]) for k in range(ns)] for q in (FU, MI)]); m0 = np.interp(fine, *full((1, a, r, h, 0, g0, lmax, lt0))); u0 = U0(h, r, fine)
        for nm, g in (('(E), full kernel', C[0].mean(0)), ('(U)', C[1].mean(0)), ('(E), mean field', m0), ('(U), mean field', u0)):
            w = window(g, fine); print(f'{h:8.3f} {nm:>18s}         '+' '.join('%6.3f' % np.interp(x, fine, g) for x in pts)+f' | {w[0]:.4f} {w[0]/abs(h)**.5 if h else np.nan:7.3f} {w[1]:9.2f} {w[2]:8.2f} {w[3]:8.3f}', flush=True)
        save[f'E_{h}'] = C[0].astype(np.float32); save[f'U_{h}'] = C[1].astype(np.float32); save[f'E0_{h}'] = m0; save[f'U0_{h}'] = u0
    print(f'{time.time()-t0:.0f} s')
    if len(A) > 9: np.savez_compressed(A[9], **save)
