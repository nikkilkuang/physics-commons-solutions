"""Checks of the two functional-analytic facts behind the counting step (solution.md, Section 5.1).
 (1) T(w)^{-1} <= T(1/w) for anti-Wick operators T(w) = (2 pi h)^{-1} int w(rho)|phi_rho><phi_rho| d rho
 (2) ||S A S^{-1}||_HS^2 <= (2 pi h)^{-2} int int w(rho')/w(rho) |<A phi_rho, phi_rho'>|^2,  S = T(w)^{1/2}.
Discretisation: L^2(R) is truncated to the span of the first n Hermite functions (h = 1); there the coherent states are
phi_z = exp(-|z|^2/2) sum z^k/sqrt(k!) e_k and (1/pi) int |phi_z><phi_z| d^2z = identity. Both inequalities hold exactly for
the compression to any subspace (the proof only uses a resolution of the identity), so the discretised test is meaningful.
Runs in a few seconds."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import numpy as np
rng = np.random.default_rng(1)
n, L, m = 12, 7.0, 71                                  # basis size, half-width of the z-grid, grid points per direction
x = np.linspace(-L, L, m); dx = x[1]-x[0]
Z = (x[:, None] + 1j*x[None, :]).ravel()
k = np.arange(n); logf = np.cumsum(np.log(np.maximum(k, 1)))
with np.errstate(divide="ignore"):
    Phi = np.exp(-abs(Z)**2/2 - logf[:, None]/2 + k[:, None]*np.log(abs(Z)+1e-300))*np.exp(1j*k[:, None]*np.angle(Z))
W0 = dx*dx/np.pi
print("resolution of identity, error:", np.abs(Phi@Phi.conj().T*W0 - np.eye(n)).max())
worst1, worst2 = np.inf, -np.inf
for trial in range(25):
    # rough random weights: products of distance-type functions and of random cell functions, spanning many decades
    a, b = rng.normal(size=2)*2
    w = ((np.abs(Z.real-a)+0.05)/(np.abs(Z.imag-b)+0.05))**(rng.uniform(0, 3))*np.exp(rng.normal(size=Z.size)*rng.uniform(0, 1.5))
    T = (Phi*w)@Phi.conj().T*W0; Ti = (Phi/w)@Phi.conj().T*W0
    worst1 = min(worst1, np.linalg.eigvalsh(Ti-np.linalg.inv(T)).min()/np.linalg.norm(Ti, 2))
    ev, U = np.linalg.eigh(T); S = (U*np.sqrt(ev))@U.conj().T; Si = (U/np.sqrt(ev))@U.conj().T
    A = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); A *= np.exp(-rng.uniform(0, .3)*np.abs(k[:, None]-k[None, :]))
    lhs = np.linalg.norm(S@A@Si)**2
    K = np.abs(Phi.conj().T@A@(Phi*np.sqrt(1/w)))**2     # |<A phi_rho, phi_rho'>|^2 / w(rho)
    rhs = W0*W0*(w@K.sum(axis=1))
    worst2 = max(worst2, lhs/rhs)
print("min eigenvalue of T(1/w)-T(w)^{-1} (relative), should be >= -1e-10:", worst1)
print("max of ||S A S^-1||_HS^2 / bound, should be <= 1:", worst2)
assert worst1 > -1e-9 and worst2 <= 1+1e-9
print("OK")
