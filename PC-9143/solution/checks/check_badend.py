"""Illustration of Proposition 7 (solution.md, §8.10); the numerical part is not used in the proof.

Surface g = dr^2 + f(r)^2 dtheta^2 on R x S^1 with f = exp(r^2) for r <= 1/2, f' > 0 for r > 0, f = r+1 for r >= 2; V = 0, E = 1.
Part 1 (computer algebra): the potential q for both explicit pieces, the eigenvalues +-2 sqrt2 of the linearized flow, the error formula for w_j.
Part 2: for every m with sqrt2 <= h|m| <= 2 we compute
  (i)  the resonances of P_m = -h^2 d^2/dr^2 + h^2 m^2/f^2 + h^2 q with |Re z - 1| < h, -h/100 < Im z <= 0, as eigenvalues of the operator
       obtained by complex scaling for r > 2.2, as in part (C) of the proof of Lemma 8.1,
  (ii) the eigenvalues of the Dirichlet operator P_m^- on (-infinity, 1/5) in the same window,
and compare them: equal numbers, distances far below h.  The total number (m and -m) should grow like h^-2.
Discretization: fourth-order finite differences, 30 points per wavelength, repeated with 45 points except for h = 0.02; the counts must agree.
Usage: python3 check_badend.py [--long]   (--long adds h = 0.02)"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')     # few BLAS threads, also when the script is run alone
import sys, numpy as np
from multiprocessing import Pool
from scipy.linalg import eig_banded
from scipy.sparse import diags
from scipy.sparse.linalg import eigs
import sympy as sp

# ---- the function f: e^{r^2} for r <= 1/2, r+1 for r >= 2, increasing in between: log-derivative interpolated smoothly -----------------
def bump(t):                       # smooth step 0 -> 1 on [0,1]
    t = np.clip(t, 0, 1); a = np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.); b = np.where(t < 1, np.exp(-1/np.maximum(1-t, 1e-300)), 0.)
    return a/(a+b)
_t = np.linspace(0.5, 2, 20001)
# f' = (1-s) * 2 r e^{r^2}|_{capped} + s * 1 + c0 * bell, with c0 fixed so that f(2) = 3
def _fp(r, c0):
    s = bump((r-0.5)/0.6); rr = np.minimum(r, 1.1)
    bell = bump((r-0.5)/0.5)*bump((2-r)/0.5)
    return (1-s)*2*rr*np.exp(rr**2) + s + c0*bell
def _int(y): return np.concatenate([[0], np.cumsum((y[1:]+y[:-1])/2)*(_t[1]-_t[0])])
_A = _int(_fp(_t, 0))[-1]; _B = _int(_fp(_t, 1))[-1] - _A
_c0 = (3 - np.exp(0.25) - _A)/_B
_fpv = _fp(_t, _c0); _fv = np.exp(0.25) + _int(_fpv)
assert _fpv.min() > 0 and abs(_fv[-1]-3) < 1e-12
def inv_f2(r):                     # 1/f(r)^2 (exp(-2 r^2) on the left, no overflow)
    return np.where(r <= .5, np.exp(-2*np.minimum(r, .5)**2), np.where(r >= 2, 1/(np.maximum(r, 2)+1)**2, 1/np.interp(r, _t, _fv)**2))
_sq = np.sqrt(_fv); _q = np.gradient(np.gradient(_sq, _t, edge_order=2), _t, edge_order=2)/_sq
def q_real(r):
    return np.where(r <= .5, 1+r**2, np.where(r >= 2, -0.25/(np.maximum(r, 2)+1)**2, np.interp(r, _t, _q)))

R1, PHI = 2.2, 0.35
def contour(r):                    # r_omega = r + i*omega*G(r), G smooth, 0 for r<=R1, linear later;  returns value and derivative
    s = np.maximum(r-R1, 0); G = np.where(s > 0, s*np.exp(-1/np.maximum(s, 1e-12)), 0); dG = np.where(s > 0, np.exp(-1/np.maximum(s, 1e-12))*(1+1/np.maximum(s, 1e-12)), 0)
    return r+1j*PHI*G, 1+1j*PHI*dG

def second(x):                     # second derivative of the contour function, for the first-order term
    e = 1e-5; return (contour(x+e)[1]-contour(x-e)[1])/(2*e)

def fd4(n, dx):                    # fourth-order central differences D1, D2 (the functions are exponentially small at both ends of the grid)
    o = np.ones(n)
    D2 = diags([-o[2:], 16*o[1:], -30*o, 16*o[1:], -o[2:]], [-2, -1, 0, 1, 2], format='csr')/(12*dx**2)
    D1 = diags([o[2:], -8*o[1:], 8*o[1:], -o[2:]], [-2, -1, 1, 2], format='csr')/(12*dx)
    return D1, D2

def resonances(h, m, n_per):
    left = -1.25/h - 2; right = R1 + 9 + 40*h
    n = int((right-left)*n_per/(2*np.pi*h)); r = np.linspace(left, right, n+2); dx = r[1]-r[0]; x = r[1:-1]
    z, dz = contour(x); ddz = second(x); D1, D2 = fd4(n, dx)
    W = np.where(x < 2, h*h*m*m*inv_f2(x) + h*h*q_real(x), h*h*(m*m-0.25)/np.where(x < 2, 1, z+1)**2)
    A = (-h*h*(diags(1/dz**2) @ D2 - diags(ddz/dz**3) @ D1) + diags(W)).tocsc()       # -h^2 (1/r') d/dr (1/r') d/dr + W
    k = int(1.6*2*h/(4*h*h)) + 12
    return eigs(A, k=min(k, n-3), sigma=1-0.002j*h, return_eigenvectors=False, tol=1e-11, v0=np.random.default_rng(1).normal(size=n).astype(complex))

def dirichlet(h, m, n_per):
    left = -1.25/h - 2; d2 = 0.2
    n = int((d2-left)*n_per/(2*np.pi*h)); r = np.linspace(left, d2, n+2); dx = r[1]-r[0]; x = r[1:-1]
    b = np.zeros((3, n)); b[0] = 30*h*h/(12*dx**2) + h*h*m*m*inv_f2(x) + h*h*q_real(x); b[1, :-1] = -16*h*h/(12*dx**2); b[2, :-2] = h*h/(12*dx**2)
    return eig_banded(b, lower=True, eigvals_only=True, select='v', select_range=(1-1.5*h, 1+1.5*h))

def job(a):
    try: return job_(a)
    except Exception as e: raise RuntimeError(f'{a}: {type(e).__name__}: {e}') from None      # ARPACK errors cannot be pickled

def job_(a):
    h, m, n_per = a
    z = resonances(h, m, n_per); lam = dirichlet(h, m, n_per)
    box = z[(abs(z.real-1) < h) & (z.imag > -h/100)]
    inside = lam[abs(lam-1) < h]
    dist = max([min(abs(lam-w)) for w in box] + [0.])
    return m, len(box), len(inside), dist, (box.imag.min() if len(box) else 0.), (box.imag.max() if len(box) else 0.)

if __name__ == "__main__":
    # symbolic part: q for the two explicit pieces, eigenvalues of the linearization, error formula for w_j
    r, h, m = sp.symbols('r h m', positive=True)
    fl = sp.exp(r**2); assert sp.simplify(sp.diff(sp.sqrt(fl), r, 2)/sp.sqrt(fl) - (1+r**2)) == 0
    fr = r+1; assert sp.simplify(sp.diff(sp.sqrt(fr), r, 2)/sp.sqrt(fr) + sp.Rational(1, 4)/(r+1)**2) == 0
    assert sp.Matrix([[0, 2], [2*sp.diff(fl, r, 2).subs(r, 0), 0]]).eigenvals() == {2*sp.sqrt(2): 1, -2*sp.sqrt(2): 1}
    chi, S = sp.Function('chi')(r), sp.Function('S')(r)
    w = chi*sp.exp(sp.I*S/h); W = h**2*m**2*sp.exp(-2*r**2) + h**2*(1+r**2)
    lhs = (-h**2*sp.diff(w, r, 2) + (W-1)*w)*sp.exp(-sp.I*S/h)
    rhs = h**2*m**2*sp.exp(-2*r**2)*chi - sp.I*h*(2*sp.diff(S, r)*sp.diff(chi, r) + sp.diff(S, r, 2)*chi) - h**2*sp.diff(chi, r, 2)
    assert sp.simplify(sp.expand(lhs - rhs - (sp.diff(S, r)**2 - 1 + h**2*(1+r**2))*chi)) == 0
    print("symbolic identities of the proof of Proposition 7: ok")
    hs = [0.2, 0.1, 0.05, 0.03] + ([0.02] if '--long' in sys.argv else [])
    ms = lambda hh: range(int(np.ceil(np.sqrt(2)/hh-1e-9)), int(np.floor(2/hh+1e-9))+1)
    tasks = [(hh, mm, 30) for hh in hs for mm in ms(hh)] + [(hh, mm, 45) for hh in hs[:4] for mm in ms(hh)]
    with Pool(4) as pool: res = pool.map_async(job, tasks, chunksize=1).get(timeout=250)
    tot = {}
    for (hh, mm, npw), (m_, nb, ni, dist, im0, im1) in zip(tasks, res):
        t = tot.setdefault((hh, npw), [0, 0, 0., 0., 0]); t[0] += 2*nb; t[1] += 2*ni; t[2] = max(t[2], dist); t[3] = min(t[3], im0); t[4] += 1
        assert im1 < 1e-9, "eigenvalue in the upper half plane"
    print("   h   points/wavelength  resonances  Dirichlet eigenvalues  max distance    min Im z    resonances*h^2")
    for (hh, npw), t in tot.items():
        print(f"{hh:6.3f} {npw:10d} {t[0]:15d} {t[1]:17d} {t[2]:20.2e} {t[3]:13.2e} {t[0]*hh*hh:12.3f}")
        assert t[0] >= 0.4/hh**2 and t[0] == t[1] and t[2] < 1e-3*hh
    assert all(tot[(hh, 30)][0] == tot[(hh, 45)][0] for hh in hs[:4]), 'count depends on the grid'
    weyl = 2 - 2**0.5     # Weyl's law for -h^2 d^2/dr^2 + h^2 r^2 on a half line: density 1/(4h^2), window 2h, 2(2-sqrt2)/h values of m
    print(f"Weyl's law predicts the limit 2 - sqrt2 = {weyl:.3f} for the last column")
    assert abs(tot[(hs[-1], 30)][0]*hs[-1]**2/weyl - 1) < 0.1
    print("PASS: the resonances with sqrt2 <= h|m| <= 2 follow the Dirichlet eigenvalues; their number grows like h^-2 although d = 0")
