"""step map S of the s-stage Radau IIA method from the poles of its stability function, plain double precision (no use of stability_certificate.main)"""
import numpy as np
import scipy.linalg as sl
from discretize import Mode, cached_tables
from freq import EDGES, NC, NN


def mode(m, J, g, a=0.6):
    return Mode(cached_tables(1.0, a, 8.0, g, nth=max(48, J + 20), nc=NC, edges=EDGES), m, J, NN)


def poles(s):
    """alpha_i = eigenvalues of the Radau matrix, rho_i from R(z) = e_s^T (1 - z A)^-1 1 (own route: collocation matrix from Gauss-Radau nodes)"""
    P = np.polynomial.polynomial
    p = np.polynomial.legendre.Legendre.basis(s) - np.polynomial.legendre.Legendre.basis(s - 1)  # zeros: Radau nodes with right end point
    c = np.sort((p.roots().real + 1) / 2)
    c[-1] = 1.0
    A = np.zeros((s, s))
    for j in range(s):
        q = np.array([1.0])
        for i in range(s):
            if i != j:
                q = P.polymul(q, np.array([-c[i], 1.0]) / (c[j] - c[i]))
        A[:, j] = P.polyval(c, P.polyint(q))
    w, V = np.linalg.eig(A)
    return w, V[-1] * np.linalg.solve(V, np.ones(s))


def step_map(md, h, s=5):
    M0, M1, M2 = md.matrices()
    n = md.n
    B = np.zeros((md.nq, md.nx, md.nq, md.nx), complex)
    i = np.arange(md.nx)
    for p in range(md.nq):
        for q in range(md.nq):
            B[p, i, q, i] = M0[p, q]
    M0 = B.reshape(n, n)
    S = np.zeros((2 * n, 2 * n), complex)
    S[:n, :n] = np.eye(n)
    al, rho = poles(s)
    for a, r in zip(al, rho):
        l = 1 / (h * a)
        lu = sl.lu_factor(l * l * M0 + l * M1 + M2, check_finite=False)
        Z, V = sl.lu_solve(lu, M2, check_finite=False), sl.lu_solve(lu, M0, check_finite=False)
        S[:n, :n] -= r * Z
        S[n:, :n] -= r * l * Z
        S[:n, n:] += r * l * V
        S[n:, n:] += r * l * l * V
    return S
