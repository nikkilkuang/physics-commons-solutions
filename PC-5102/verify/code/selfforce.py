"""Radial self-force from interface data.   For a helically symmetric field   F_r = (1/2) d_r H ,  H=(u^t)^2 h_ab k^a k^b, k = d_t + Omega d_phi  (BL r at fixed t,phi).
Mode-sum regularisation: with the Killing extension of k the numerator of the singular field is constant up to O(delta x^2), so H^S = 2 mu/rho and
B' = -(1/2pi) int Q/S0^{3/2} dbeta with S0 = P_AB dx^A dx^B, Q = d_r of the cubic part of rho^2 (Barack-Ori expansion).
Lorenz gauge:  F_r^LG - F_r^HCG = (1/2)(u^t)^2 xi^r d_r^2(k.k)  for the periodic/stationary part of xi."""

import numpy as np
from scipy.integrate import quad
from discretize import *
from orbit import *
from coeffs import geometry, IDX


def metric_eq(a, r):
    """equatorial BL metric functions and r-derivatives: (tt, tp, pp, thth, rr)"""
    g = np.array([-(1 - 2 / r), -2 * a / r, r * r + a * a + 2 * a * a / r, r * r, r * r / (r * r - 2 * r + a * a)])
    d = np.array([-2 / r**2, 2 * a / r**2, 2 * r - 2 * a * a / r**2, 2 * r])
    return g, d


def B_dr(a, r0):
    Om, ut = circular(1.0, a, r0)
    g, d = metric_eq(a, r0)
    up = ut * (g[1] + Om * g[2])
    Pp, Pth = g[2] + up**2, g[3]
    Qp = d[2] / 2 + up * ut * (d[1] + Om * d[2])
    Qth = d[3] / 2
    return -quad(
        lambda b: (Qth * np.sin(b) ** 2 + Qp * np.cos(b) ** 2) / (Pth * np.sin(b) ** 2 + Pp * np.cos(b) ** 2) ** 1.5,
        0,
        2 * np.pi,
        epsabs=1e-14,
        epsrel=1e-13,
    )[0] / (2 * np.pi)


def dH_modes(md, uI, uIx, r0, lout):
    """l-modes at the particle of H and of d_r H (BL, one-sided [outside, inside]) for this m"""
    M, a = md.M, md.a
    Om, ut = circular(M, a, r0)
    ct, w = md.tab.ct, md.tab.w
    st = np.sqrt(1 - ct**2)
    m = md.m
    D = r0 * r0 - 2 * M * r0 + a * a
    rm = md.tab.rm
    kv = {"T": np.ones_like(st), "+": 1j * Om * (r0 - M + 1j * a) * st, "-": -1j * Om * (r0 - M - 1j * a) * st, "Z": 0 * st}
    dk = {"T": 0 * st, "+": 1j * Om * st, "-": -1j * Om * st, "Z": 0 * st}
    f = np.zeros(len(ct), complex)
    g = np.zeros((2, len(ct)), complex)
    for i, ((i0, i1, mu, ls), (A, B)) in enumerate(zip(md.blk, md.comps)):
        if not ls:
            continue
        c = 1 if A == B else 2
        K = kv[A] * kv[B]
        dK = dk[A] * kv[B] + kv[A] * dk[B]
        b = md.B[i]
        f += c * K * (uI[i0:i1] @ b) / r0
        for s in (0, 1):
            g[s] += c * (dK * (uI[i0:i1] @ b) / r0 + K * (-(uIx[s, i0:i1] @ b) / r0**3 - (uI[i0:i1] @ b) / r0**2))
    dtau = (r0**2 + a * a) / D - 2 - 2 * M / (r0 - rm) - 2 * M / r0
    g = g + 1j * m * (a / D - Om * dtau) * f  # fixed (tau,phit) -> fixed (t,phi)
    ls = list(range(abs(m), lout + 1))
    Th = legendre(m, ls, ct)[0]
    T0 = legendre(m, ls, np.array([0.0]))[0][:, 0]
    H = np.zeros(lout + 1, complex)
    dH = np.zeros((2, lout + 1), complex)
    H[abs(m) :] = ut**2 * ((Th * w) @ f) * T0
    dH[:, abs(m) :] = ut**2 * ((g * w) @ Th.T) * T0
    return H, dH


def xir_modes(o, xI, r0, lout, a):
    """l-modes at the particle of xi^r = g^{rb} xi_b (BL r) from interface values of the one-form channels"""
    ct, w = o.tab.ct, o.tab.w
    ge = geometry(np.full(len(ct), r0), ct, 1.0, a)
    gi = np.array(ge["gi"], float)
    dx = np.array(ge["dy"][1], float)
    m = o.m  # dy[1]=grad x (chart components)
    vec = -(r0**2) * np.einsum("ap,abp->bp", dx, gi)
    EC = {"T": [1, 0, 0, 0], "+": [0, 1, 1j, 0], "-": [0, 1, -1j, 0], "Z": [0, 0, 0, 1]}
    f = np.zeros(len(ct), complex)
    for i, ((i0, i1, mu, ls), (A,)) in enumerate(zip(o.blk, o.comps)):
        if ls:
            f += (np.array(EC[A]) @ vec) * (xI[i0:i1] @ o.B[i]) / r0
    ls = list(range(abs(m), lout + 1))
    Th = legendre(m, ls, ct)[0]
    T0 = legendre(m, ls, np.array([0.0]))[0][:, 0]
    out = np.zeros(lout + 1, complex)
    out[abs(m) :] = ((Th * w) @ f) * T0
    return out


def d2kk(a, r0, Om):
    """second r-derivative of k.k at r0"""
    return 4 / r0**3 + 2 * Om * (-4 * a / r0**3) + Om**2 * (2 + 4 * a * a / r0**3)


def recoil_interface(md, O, Hmap, r0, w, t):
    """Interface values (u, one-sided u_x, xi), times e^{i Omega t}, of the m=1 recoil left over by a switch-on of width w, at slice time t:
    h_rec = -beta L_K g - d L_d g with the closed-form amplitudes of Theorem 3, and the part of xi that it generates: the solution
    xi = xi_0 + t xi_1 of box xi_a = -H_a[h_rec] (unique, because the one-form operator has no zero mode for m=1).
    Hmap: LocalMap of h -> H_a[h]."""
    from blocksolve import BlockLU
    from evolve import TurnOn
    from exact_modes import exact
    from secular import recoil_circular

    a = md.a
    beta, d = recoil_circular(a, r0, TurnOn(w))
    b0, b1 = exact(md, "boost")
    u0, u1 = -beta * b0 - d * exact(md, "trans")[0], -beta * b1
    rows = [p * O.nx for p, l in enumerate(O.lq) if l == 0]  # regularity rows at x=0 of the static operator
    lu, z = BlockLU(O, 0.0, static=True), []
    for s in (lambda: -Hmap(u1), lambda: -Hmap(u0) - 0.5 * (O.pencil(1.0) @ z[0] - O.pencil(-1.0) @ z[0])):
        rhs = np.array(s(), complex)
        rhs[rows] = 0.0
        z.append(lu.solve(rhs))
    ph = np.exp(1j * circular(1.0, a, r0)[0] * t)
    u = u0 + t * u1
    return md.interface(u) * ph, md.interface_dx(u, u1, 0 * u) * ph, O.interface(z[1] + t * z[0]) * ph
