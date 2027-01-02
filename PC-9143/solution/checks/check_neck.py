"""Illustration of Theorem 6 for two different ends of type (C) (solution.md, §8.1); not used in the proof.

Surface g = dr^2 + f(r)^2 dtheta^2 on R x S^1, f = (1 + r^2 A(r)^2)^(1/2), A = 5/4 + (3/4) tanh r, V = 0, E = 1: two cones with the slopes 1/2 (r -> -inf) and
2 (r -> inf), joined by a neck; f' has the sign of r, and f is holomorphic in |arg(+-r)| < w0.  K_1 = the two closed orbits over r = 0; d = 0 and
P_1(s) = -2 s f''(0)^(1/2) = -(5/2) s, so the threshold |P_1(1)|/2 is 5/4.  Theorem 6 says: N_h(gamma) <= C h^eps0 < 1, that is N_h(gamma) = 0, for every gamma < 5/4 and small h.
Test: resonances by complex scaling at both ends, r -> r + i om sgn(r) G(|r|), mode by mode (P_m = -h^2 d^2/dr^2 + h^2 m^2/f^2 + h^2 q, q = (f^(1/2))''/f^(1/2));
fourth-order finite differences; the scaling parameter and the grid are varied.  All modes with h|m| <= 8 are computed.  (For h|m| > 8 the symbol of the scaled
operator is nowhere equal to 1: h^2 m^2/f^2 > 1.7 for |r| <= 3, where f <= 6.1, and the imaginary part is negative for |r| > 3.)  Completeness: for every mode the
computed eigenvalues are those next to 1 - i(5/4)h, and the farthest one is more than 1.61 h away, so no eigenvalue in |Re z - 1| <= h, -h <= Im z <= 0 is missed.
Printed: number of resonances with |Re z - 1| <= h, -gamma h <= Im z <= 0 for gamma = 1.0 and 1.5, the largest Im z/h in |Re z - 1| <= h, and the largest one among the modes
different from m = +-1/h (these deeper eigenvalues still depend on omega and on the grid; only their absence from Im z >= -1.5 h is used).  For h = 1/m the mode m should give Im z/h -> -5/4 (barrier top), so 5/4 cannot be raised."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_v] = '1'     # one BLAS thread per process; the modes are distributed over processes
from multiprocessing import Pool
import numpy as np
import sympy as sp
from scipy.sparse import diags
from scipy.sparse.linalg import LinearOperator, eigs, splu

r = sp.symbols('r')
A = sp.Rational(5, 4) + sp.Rational(3, 4)*sp.tanh(r)
F2 = 1 + r**2*A**2                                                      # f^2
q_ = sp.diff(F2, r, 2)/(4*F2) - sp.Rational(3, 16)*(sp.diff(F2, r)/F2)**2     # (f^(1/2))''/f^(1/2) in terms of f^2
f2, q, d1 = (sp.lambdify(r, e, 'numpy') for e in (F2, q_, sp.diff(F2, r)))
THR, R1 = 1.25, 3.
CASES = ((.1, .3, 30), (.1, .2, 40), (.05, .3, 20), (.05, .2, 30), (.025, .3, 20), (.0125, .3, 20))      # h, omega, grid points per wavelength


def G(t):
    s = np.maximum(t - R1, 1e-9); e = np.exp(-1/s)
    return s*e, e*(1 + 1/s), e/s**3                                     # G = 0 for t <= R1 (to all digits near R1), G', G''


def spectrum(h, m, om, ppw):
    """the eigenvalues of the scaled operator P_m next to 1 - i THR h, as (z-1)/h, all of them in a disc of radius > 1.61 around -i THR"""
    L = max(9 + 40*h, 2*h*m + 4)                                        # in the left cone (slope 1/2) the turning point is at |r| ~ 2hm
    n = int(2*L*ppw/(2*np.pi*h)); x = np.linspace(-L, L, n+2)[1:-1]; dx = x[1]-x[0]
    g, dg, ddg = G(abs(x)); z = x + 1j*om*np.sign(x)*g; dz = 1 + 1j*om*dg; ddz = 1j*om*np.sign(x)*ddg
    a = -h*h/dz**2/(12*dx**2); b = h*h*ddz/dz**3/(12*dx)                # -h^2 (1/z' d/dx)^2 = -h^2 z'^-2 d^2/dx^2 + h^2 z'' z'^-3 d/dx
    M = diags([-a[2:]+b[2:], 16*a[1:]-8*b[1:], -30*a + h*h*m*m/f2(z) + h*h*q(z), 16*a[:-1]+8*b[:-1], -a[:-2]-b[:-2]], [-2, -1, 0, 1, 2], format='csc')
    s = 1-1j*THR*h; lu = splu(M - s*diags([np.ones(n)], [0], format='csc'), permc_spec='NATURAL')      # five diagonals
    inv = LinearOperator((n, n), matvec=lambda v: lu.solve(v.astype(complex)), dtype=complex)
    for k in (6, 12, 24):
        w = (eigs(M, k=k, sigma=s, OPinv=inv, ncv=40+k, return_eigenvectors=False, tol=1e-10, v0=np.ones(n, complex)) - 1)/h
        if abs(w + 1j*THR).max() > 1.61: return w
    raise RuntimeError(f'incomplete: h = {h}, m = {m}')


def job(t):
    (h, om, ppw), ms = t
    try: return [(m, spectrum(h, m, om, ppw)) for m in ms]
    except Exception as e: raise RuntimeError(f'{type(e).__name__}: {e}') from None      # picklable


if __name__ == '__main__':
    ff = F2**sp.Rational(1, 2)
    assert abs(sp.N((sp.diff(sp.sqrt(ff), r, 2)/sp.sqrt(ff) - q_).subs(r, sp.Rational(7, 10)), 30)) < 1e-25
    assert sp.simplify(sp.diff(ff, r, 2).subs(r, 0)) == sp.Rational(25, 16)     # f''(0) = (5/4)^2
    x = np.linspace(1e-3, 30, 30001); assert d1(x).min() > 0 and d1(-x).max() < 0 and 64/f2(np.linspace(-R1, R1, 2001)).max() > 1.7
    tasks = [(c, list(range(i, int(8/c[0])+1, max(1, int(.25/c[0]))))) for c in CASES for i in range(max(1, int(.25/c[0])))]      # interleaved blocks of modes
    tasks.sort(key=lambda t: t[0][2]*len(t[1])/t[0][0], reverse=True)
    with Pool(6) as pool: out = pool.map_async(job, tasks, chunksize=1).get(timeout=250)
    res = {c: {} for c in CASES}
    for (c, _), o in zip(tasks, out): res[c].update(o)
    print("    h    omega  points/wavelength  modes m   N_h(1.0)  N_h(1.5)  largest Im z/h   same, m != +-1/h     mode m = 1/h: z = 1 + h(x+iy), (x, y)")
    for c in CASES:
        h, om, ppw = c; N1 = N2 = 0; top = other = -99.
        assert sorted(res[c]) == list(range(int(8/h)+1))
        for m, w in res[c].items():
            v = w[abs(w.real) <= 1]; mult = 1 if m == 0 else 2                  # m and -m
            assert (v.imag < 0).all()
            N1 += mult*int((v.imag >= -1.0).sum()); N2 += mult*int((v.imag >= -1.5).sum())
            if len(v):
                top = max(top, v.imag.max())
                if m != round(1/h): other = max(other, v.imag.max())
        w = res[c][round(1/h)]; first = w[np.argmin(abs(w+1j*THR))]
        print(f"{h:7.4f} {om:5.2f} {ppw:12d} {len(res[c]):13d} {N1:9d} {N2:9d} {top:14.4f} {other:16.2f}                 ({first.real:.4f}, {first.imag:.4f})")
        assert N1 == 0 and N2 == 2 and abs(first.imag+THR) < 2*h and abs(top-first.imag) < 1e-9 and other < -1.5
    tops = [max(w[abs(w.real) <= 1].imag.max() for w in res[c].values() if (abs(w.real) <= 1).any()) for c in CASES]
    assert max(abs(a-b) for a, b in zip(tops, (-1.251, -1.251, -1.250, -1.250, -1.250, -1.250))) < 6e-4      # the numbers quoted in §8.8
    print("PASS: no resonance with Im z >= -h although |P_1(1)|/2 = 1.25; the first ones lie near Im z = -1.25 h and come from m = +-1/h only")
