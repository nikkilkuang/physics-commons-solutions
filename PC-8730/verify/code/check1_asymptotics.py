"""Theorem 1(d): exact Z_n(B+i tau) versus the single-saddle formula.  Exact value: Gauss-Legendre along the
traced thimble (double precision, no cancellation).  Independent check: trapezoidal rule on the ORIGINAL real
contour in mpmath with enough digits.
"""

import numpy as np, mpmath as mp, sys
from thimble_lib import *


def exact_on_thimble(n, C, M, us, ls):
    L, y = thimble(n, C, us, -1, M=M, h=0.002)
    R, _ = thimble(n, C, us, +1, M=M, h=0.002)
    return path_integral(np.concatenate([L[::-1], R[1:]]), n, C, M, ls), y


def trapezoid_real(n, C, M, ls, dps, h):
    mp.mp.dps = dps
    Cm = mp.mpc(C.real, C.imag)
    M = mp.mpf(M)
    us = u0(n, C.real, 0.0).real
    U = us + float(mp.sqrt(2 * dps * 2.4 / (M * C.real))) + 1
    N = int(U / h) + 1
    h = mp.mpf(h)
    tot = mp.mpc(0)
    for k in range(1, N + 1):  # integrand(u)+integrand(-u) with the even part factored
        u = k * h
        g = mp.exp(n * 2 * mp.re(mp.loggamma(M * (1 + 1j * u) - mp.mpf(1) / 2)) - Cm * M * u * u / 2 - ls)
        tot += u * g * (mp.exp(2 * mp.pi * M * u) - mp.exp(-2 * mp.pi * M * u))
    return tot * h


def exact_real_mp(n, C, M, ls, dps):
    """halve the step until two successive trapezoid values agree to 1e-10 (the integrand is analytic:
    convergence is exponential)"""
    h = 0.04
    a = trapezoid_real(n, C, M, ls, dps, h)
    while True:
        h /= 2
        b = trapezoid_real(n, C, M, ls, dps, h)
        if abs(a - b) < mp.mpf(10) ** (-10) * abs(b):
            return b, h
        a = b


if __name__ == '__main__':
    case = int(sys.argv[1])
    n, B, tau = ((1, 1.0, 2.0), (2, 0.5, 1.5), (3, 0.3, 2.0), (2, 0.2, 5.0))[case]
    C = B + 1j * tau
    us = u0(n, B, tau)
    row = []
    for M in (5, 10, 20, 40, 80, 160):
        s = saddle(n, C, M, us)
        I, y = exact_on_thimble(n, C, M, us, s.real)
        r = I / np.exp(1j * s.imag)
        row.append('%.5f%+.5fi' % (r.real, r.imag))
    print(
        'n=%d B=%.2f tau=%.2f u0=%.4f%+.4fi y_cross=%.3f  exact/saddle, M=5,10,20,40,80,160:'
        % (n, B, tau, us.real, us.imag, y),
        row,
    )
    for M, dps in ((5, 40), (10, 60)):
        s = saddle(n, C, M, us)
        a, _ = exact_on_thimble(n, C, M, us, s.real)
        b, h = exact_real_mp(n, C, M, mp.mpf(s.real), dps)
        print(
            '   M=%d: |thimble/real-line(mpmath, %d digits, converged step %.3g) - 1| = %.1e'
            % (M, dps, h, abs(complex(b) / a - 1))
        )
