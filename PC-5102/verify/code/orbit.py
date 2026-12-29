"""circular equatorial geodesics of Kerr and the delta-source in the harmonic chart"""

import numpy as np
from coeffs import COMP, IDX, EV, geometry
from discretize import legendre


def circular(M, a, r0):
    s = np.sqrt(r0**3 / M)
    Om = 1 / (a + s)
    ut = (a + s) / np.sqrt(s * s - 3 * r0**2 + 2 * a * s)
    return Om, ut


def jump_vector(mode, r0):
    """jump of u_x (inner minus outer side) per channel for unit particle mass, at phase 0"""
    M, a = mode.M, mode.a
    Om, ut = circular(M, a, r0)
    ge = geometry(np.array([r0]), np.array([0.0]), M, a)
    g = np.array(ge["g"][..., 0], float)
    X, Y = r0 - M, a
    k = np.array([1, -Om * Y, Om * X, 0])
    ul = ut * g @ k
    S = EV @ (np.outer(ul, ul) + g / 2) @ EV.T
    S = np.array(S, complex)
    D0 = r0**2 - 2 * M * r0 + a * a
    J = np.zeros(mode.nf, complex)
    for (i0, i1, mu, ls), (A, B) in zip(mode.blk, mode.comps):
        if ls:
            J[i0:i1] = legendre(mu, ls, np.array([0.0]))[0][:, 0] * (-8 * r0 / ut * S[IDX[A], IDX[B]]) * r0**2 / D0
    return J


def hkk_modes(mode, uI, r0, lout):
    """l-modes (for this m) at the particle of H=(u^t)^2 h_ab k^a k^b, from the interface values uI"""
    M, a = mode.M, mode.a
    Om, ut = circular(M, a, r0)
    ct, w = mode.tab.ct, mode.tab.w
    st = np.sqrt(1 - ct**2)
    Xp = (r0 - M + 1j * a) * st
    kv = {"T": np.ones_like(st), "+": 1j * Om * Xp, "-": -1j * Om * np.conj(Xp), "Z": 0 * st}
    f = np.zeros(len(ct), complex)
    for i, ((i0, i1, mu, ls), (A, B)) in enumerate(zip(mode.blk, mode.comps)):
        if ls:
            f += (1 if A == B else 2) * kv[A] * kv[B] * (uI[i0:i1] @ mode.B[i]) / r0
    ls = [l for l in range(abs(mode.m), lout + 1)]
    Th = legendre(mode.m, ls, ct)[0]
    T0 = legendre(mode.m, ls, np.array([0.0]))[0][:, 0]
    out = np.zeros(lout + 1, complex)
    out[abs(mode.m) :] = ut**2 * ((Th * w) @ f) * T0
    return out
