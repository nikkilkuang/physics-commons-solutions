"""Closed-form amplitudes of the zero modes excited by the switch-on of the source (solution.md, Theorem 3; M = mu = 1).

    m=0, even sector : delta J_H = int chi' (X_- u_Y - Y_- u_X) dtau - L                    change of the hole's spin
    m=1, even sector : beta^- = 2 int chi' u_+ dtau                                         recoil velocity
                       d^-    = -2 int chi' (T_out u_+ + X_-^- u_T/2) dtau - (i a + 11/3) beta^-     displacement
    m=0, odd sector  : beta_Z = int chi' u_Z dtau,   d_Z = -int chi' (T_out u_Z + Z u_T) dtau - (11/3) beta_Z
    m=1, odd sector  : c = -(i/a) int chi' (X_-^- u_Z - 2 Z u_+) dtau                       tilt of the hole's spin (a != 0)

(X_-, Y_-, T_out) is the outgoing harmonic chart; the final state is  h = h_qp + delta J_H d_a g|_X  (m=0 even),
h = h_qp - beta L_K g - d L_d g  (m=1 even, m=0 odd),  h = h_qp + c L_X g  with  X = Z d_- - (X^+/2) d_Z  (m=1 odd)."""

import numpy as np
from coeffs import geometry
from orbit import circular


def outgoing_chart(a, r, tau):
    """T_out and (X_- + i Y_-)/sin(theta) at radius r and slice time tau, in the frame rotated to phit=0"""
    rp, rm = 1 + np.sqrt(1 - a * a), 1 - np.sqrt(1 - a * a)
    v = tau + 2 * r + 2 * np.log(r) + 2 * np.log(r - rm)
    if a == 0:
        rs, dphi = r + 2 * np.log(r - 2), 0.0
    else:
        rs = r + (2 * rp * np.log(r - rp) - 2 * rm * np.log(r - rm)) / (rp - rm)
        dphi = -2 * a / (rp - rm) * np.log((r - rp) / (r - rm))
    return v - 2 * rs + r + 2 * np.log(r - rm), (r - 1 - 1j * a) * np.exp(1j * dphi)


def circular_velocity(a, r0):
    """covariant chart components (u_T, u_X, u_Y, u_Z) of the circular equatorial orbit at phit=0"""
    Om, ut = circular(1.0, a, r0)
    g = np.array(geometry(np.array([r0]), np.array([0.0]), 1.0, a)["g"][..., 0], float)
    return ut * g @ np.array([1, -Om * a, Om * (r0 - 1), 0])


def deltaJ_circular(a, r0):
    """delta J_H for a circular orbit: independent of the switch-on"""
    ul = circular_velocity(a, r0)
    Xm = outgoing_chart(a, r0, 0.0)[1]
    return (Xm.real - (r0 - 1)) * ul[2] - (Xm.imag - a) * ul[1]


def nodes(chi, n):
    """trapezoidal rule on the support (0, 2*chi.t0) of chi' (spectrally accurate for a smooth compactly supported integrand): times and weights*chi'"""
    t = 2 * chi.t0 * np.arange(1, n) / n
    return t, np.array([chi.d(s) for s in t]) * 2 * chi.t0 / n


def recoil_circular(a, r0, chi, n=2000):
    """(beta^-, d^-) for a circular orbit with phit = Omega*tau and a switch-on chi supported in (0, 2*chi.t0)"""
    Om, ul = circular(1.0, a, r0)[0], circular_velocity(a, r0)
    up = 0.5 * (ul[1] - 1j * ul[2])
    t, w = nodes(chi, n)
    w = w * np.exp(-1j * Om * t)
    Tout, Xm = outgoing_chart(a, r0, t)
    beta = 2 * up * w.sum()
    dip = (w * (Tout * up + 0.5 * np.conj(Xm) * ul[0])).sum()
    return beta, -2 * dip - (1j * a + 11 / 3) * beta


def deposits(orbit, chi, m, n=800):
    """any bound geodesic (generic.Geodesic): total angular momentum J put in; (beta, d) for m=1 (even sector) or the Z direction (m=0, odd sector); tilt c (m=1, odd sector)"""
    from generic import covariant

    a = orbit.a
    J = beta = dip = tilt = 0
    for s, c in zip(*nodes(chi, n)):
        if c < 1e-18:
            continue
        r, z, u, ph = orbit.at(s)
        ul = covariant(a, r, z, u)[0]
        Tout, Xm = outgoing_chart(a, r, s)
        Xm = Xm * np.sqrt(1 - z * z)
        J += c * (Xm.real * ul[2] - Xm.imag * ul[1])
        if m == 1:
            up, e = 0.5 * (ul[1] - 1j * ul[2]), np.exp(-1j * ph)
            beta += 2 * c * up * e
            dip += 2 * c * (Tout * up + 0.5 * np.conj(Xm) * ul[0]) * e
            tilt += c * (np.conj(Xm) * ul[3] - 2 * (r - 1) * z * up) * e
        else:
            beta += c * ul[3]
            dip += c * (Tout * ul[3] + (r - 1) * z * ul[0])
    return J, beta, -dip - (11 / 3 + (1j * a if m == 1 else 0)) * beta, -1j / a * tilt if a else np.nan
