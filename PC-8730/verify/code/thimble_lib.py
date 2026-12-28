"""Shared routines for the block integral of JT gravity with EOW branes at complex boundary length.

Z_n(B,tau) = int_R du u exp(2 pi M u - C M u^2/2) [Gamma(M(1+iu)-1/2) Gamma(M(1-iu)-1/2)]^n ,  C = B + i
    tau, (s = M u, M = brane mass mu; constant prefactors dropped)
F_n(u) = 2 pi u - C u^2/2 + n[(1+iu)log(1+iu)+(1-iu)log(1-iu)]   (semiclassical exponent / M)
"""

import numpy as np
from scipy.special import loggamma


def F(u, n, C):
    u = np.asarray(u, dtype=complex)
    return 2 * np.pi * u - C * u * u / 2 + n * ((1 + 1j * u) * np.log(1 + 1j * u) + (1 - 1j * u) * np.log(1 - 1j * u))


def dF(u, n, C):
    u = np.asarray(u, dtype=complex)
    return 2 * np.pi - C * u + 1j * n * (np.log(1 + 1j * u) - np.log(1 - 1j * u))


def d2F(u, n, C):
    return -C - 2 * n / (1 + u * u)


def u0(n, B, tau):
    """analytic continuation in tau of the unique real critical point at tau=0"""
    lo, hi = 0.0, 1e6
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if (2 * np.pi - B * mid - 2 * n * np.arctan(mid)) > 0:
            lo = mid
        else:
            hi = mid
    u = complex(lo)
    steps = 40 + int(20 * abs(tau) / B)
    for t in np.linspace(0, tau, steps + 1)[1:]:
        for _ in range(50):
            du = complex(dF(u, n, B + 1j * t) / d2F(u, n, B + 1j * t))
            u -= du
            if abs(du) < 1e-15 * (1 + abs(u)):
                break
    return u


def thimble(n, C, us, side, h=0.004, Re_drop=60.0, M=1.0, lmax=60000):
    """steepest-descent half path from us; side=+1 (towards Re u -> +inf) or -1. Returns array of points.
    Stops when M*(Re F(us)-Re F) > Re_drop, or when the path reaches the imaginary axis with |Im u|>=1 (brane
        cut)."""
    th = (np.pi - np.angle(d2F(us, n, C))) / 2
    d = np.exp(1j * th)
    if d.real * side < 0:
        d = -d
    F0 = complex(F(us, n, C))

    def v(z):
        g = -np.conj(complex(dF(z, n, C)))
        return g / abs(g)

    z = us + 1e-5 * d
    pts = [us, z]
    for _ in range(lmax):
        hh = h * max(1.0, abs(z))
        k1 = v(z)
        k2 = v(z + hh / 2 * k1)
        k3 = v(z + hh / 2 * k2)
        k4 = v(z + hh * k3)
        zn = z + hh / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        # project back on Im F = const (Newton step along gradient of Im F)
        Fz = complex(F(zn, n, C))
        g = complex(dF(zn, n, C))
        zn = zn - 1j * (Fz.imag - F0.imag) / g if abs(g) > 1e-12 else zn
        if z.real * zn.real <= 0 and side < 0 and z.real > 0:
            s = z.real / (z.real - zn.real)
            y = (z + s * (zn - z)).imag
            pts.append(1j * y)
            if abs(y) >= 1:
                return np.array(pts), y
            ycross = y
            z = zn
            pts.append(zn)
            pts_cross = ycross
            thimble.last_cross = ycross
            continue
        z = zn
        pts.append(z)
        # stop once the integrand has dropped by exp(-Re_drop); on the left side only after the imaginary axis
        # was crossed
        if M * (F0.real - complex(F(z, n, C)).real) > Re_drop and (side > 0 or z.real < 0):
            break
    return np.array(pts), getattr(thimble, 'last_cross', None) if side < 0 else None


def logintegrand(u, n, C, M):
    u = np.asarray(u, dtype=complex)
    return (
        np.log(u)
        + 2 * np.pi * M * u
        - C * M * u * u / 2
        + n * (loggamma(M * (1 + 1j * u) - 0.5) + loggamma(M * (1 - 1j * u) - 0.5))
    )


def integrand_scaled(u, n, C, M, logscale):
    u = np.asarray(u, dtype=complex)
    return u * np.exp(
        2 * np.pi * M * u
        - C * M * u * u / 2
        + n * (loggamma(M * (1 + 1j * u) - 0.5) + loggamma(M * (1 - 1j * u) - 0.5))
        - logscale
    )


GL = np.polynomial.legendre.leggauss(8)


def path_integral(pts, n, C, M, logscale):
    """composite 8-point Gauss-Legendre along the polyline pts (analytic integrand => path details
    irrelevant)"""
    a = pts[:-1]
    b = pts[1:]
    x, w = GL
    U = (a[:, None] + b[:, None]) / 2 + (b - a)[:, None] / 2 * x[None, :]
    return np.sum(integrand_scaled(U, n, C, M, logscale) * w[None, :] * ((b - a) / 2)[:, None])


def real_line(n, C, M, logscale, Umax=None, N=6000):
    B = C.real
    if Umax is None:
        us = u0(n, B, 0.0).real
        Umax = us + 14 / np.sqrt(M * B) + 2.0
    pts = np.linspace(-Umax, Umax, N + 1).astype(complex)
    return path_integral(pts, n, C, M, logscale)


def saddle(n, C, M, us):
    """leading saddle value incl. one-loop factor and Stirling prefactor; returns (log value)"""
    # Gamma(M(1+iu)-1/2)Gamma(M(1-iu)-1/2) ~ 2 pi M^(2M-2) e^(-2M) (1+u^2)^(-1)
    # exp(M[(1+iu)log(1+iu)+(1-iu)log(1-iu)])
    pre = n * (np.log(2 * np.pi) + (2 * M - 2) * np.log(M) - 2 * M)
    return (
        pre
        + np.log(us)
        - n * np.log(1 + us * us)
        + M * complex(F(us, n, C))
        + 0.5 * np.log(2 * np.pi / (-M * d2F(us, n, C)))
    )
