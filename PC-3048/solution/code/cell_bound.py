"""Check of the density bound (9.3) for unit cells (Sec. 9(vi), step 5), lattice constant a << 1, r = 0:
   P( int eta_j^2 g^2 < c^2 for all j in S ) <= eps1^|S| ,   eps1 = 2 c (2 pi)^(-1/2) (pi^2 d + 3 c^2),   S = one cell, two neighbouring cells,
where g solves -lap g + g^3 = s (white noise of unit strength) and eta_j = 2^(d/2) prod sin(pi x_i) in cell j.
d = 1: chain of 2^17 cells; d = 2: 4 samples of 64 x 64 cells.  Newton iteration, zero boundary values (the bound holds for any boundary values)."""
import numpy as np
from scipy.linalg import solveh_banded
import scipy.sparse as sp, scipy.sparse.linalg as sl
def newton(step, s):
    g = np.zeros_like(s)
    for _ in range(100):
        d = step(g); m = abs(d).max(); g += d*min(1, 1/m)
        if m < 1e-10: return g
    raise RuntimeError('no convergence')
def chain(a, cells, rng):
    n = int(round(cells/a)); s = rng.standard_normal(n)*a**-.5; up = np.full(n, -1/a**2)
    def step(g): Lg = 2*g; Lg[1:] -= g[:-1]; Lg[:-1] -= g[1:]; return solveh_banded(np.array([up, 2/a**2+3*g*g]), s-Lg/a**2-g**3)
    return newton(step, s)
def plane(a, cells, rng):
    n = int(round(cells/a)); s = rng.standard_normal(n*n)/a; D = sp.diags([-1, 2, -1], [-1, 0, 1], (n, n))/a**2; I = sp.identity(n); A = (sp.kron(D, I)+sp.kron(I, D)).tocsc()
    return newton(lambda g: sl.spsolve(A+sp.diags(3*g*g), s-A@g-g**3), s).reshape(n, n)
rng = np.random.default_rng(3); C = (0.02, 0.05, 0.1, 0.2)
for d, a in ((1, 1/8), (1, 1/32), (2, 1/8)):
    k = int(round(1/a)); e = 2**.5*np.sin(np.pi*(np.arange(k)+0.5)*a); I = []
    for _ in range(1 if d == 1 else 4):
        g = chain(a, 2**17, rng) if d == 1 else plane(a, 64, rng)
        I.append(((g.reshape(-1, k)*e)**2).sum(1)*a if d == 1 else np.einsum('ikjl,k,l->ij', g.reshape(64, k, 64, k)**2, e*e, e*e)*a*a)
    I = np.array(I); print(f'd={d} a={a:.4f}: mean int eta^2 g^2 = {I.mean():.4f}')
    for c in C:
        b = I < c*c; eps = 2*c/(2*np.pi)**.5*(np.pi**2*d+3*c*c); pr = (b[..., 1:] & b[..., :-1]).mean()
        print(f'   c={c:.2f}: P(cell)={b.mean():.5f} <= {eps:.4f};  P(two neighbours)={pr:.6f} <= {eps**2:.5f}', '' if eps < 1 else ' (bound > 1)')
