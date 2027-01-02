"""Husimi function of a squeezed state (solution.md, Section 5.3): for kappa in SL(2,R) with singular values s, 1/s,
 sup_rho |<Met(kappa) phi_0, phi_rho>|^2 = 2/(s+1/s) (<= 2/s), attained at rho = 0.
Method: Met(kappa) phi_0 is the Gaussian state with covariance kappa kappa^T/2 (h = 1); it is built on a grid in x from its
Lagrangian parameter: for kappa = [[a,b],[c,d]], Met(kappa)phi_0 = c0 exp(i Gamma x^2/2), Gamma = (c+i d)/(a+i b)."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import numpy as np
rng = np.random.default_rng(2); x = np.linspace(-60, 60, 60001); dx = x[1]-x[0]
phi0 = np.pi**-.25*np.exp(-x**2/2); err = 0; viol = -1
for _ in range(60):
    t, p, q = rng.uniform(0, 2.2), *rng.uniform(0, 2*np.pi, 2)
    R = lambda u: np.array([[np.cos(u), -np.sin(u)], [np.sin(u), np.cos(u)]])
    k = R(p)@np.diag([np.exp(t), np.exp(-t)])@R(q); (a, b), (c, d) = k
    G = (c+1j*d)/(a+1j*b); assert G.imag > 0
    u = (G.imag/np.pi)**.25*np.exp(.5j*G*x**2); s = np.linalg.norm(k, 2)
    o0 = abs((u*phi0).sum()*dx)**2; err = max(err, abs(o0-2/(s+1/s)))
    for _ in range(20):
        x0, xi0 = rng.normal(size=2)*3
        o = abs((u*np.pi**-.25*np.exp(-(x-x0)**2/2)*np.exp(-1j*xi0*x)).sum()*dx)**2; viol = max(viol, o-o0)
print("max |overlap(0) - 2/(s+1/s)| =", err); print("max of overlap(rho)-overlap(0), should be <= 0:", viol)
assert err < 1e-8 and viol < 1e-12; print("OK")
