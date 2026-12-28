"""Theorem 2(b,c) beyond the simplest case.  f_m = D y^m, scaling mu = M, beta M fixed.

part 1  blocks of size >= 3: the exact amplitude int dE prod_B f_|B|(E) against its saddle point E_pi with the one-loop
        factor (weight +1).  The exponent is linear in the relative emission times, so this is also the expansion
        around the joint saddle (E_pi, tau_B = i sigma_B) of (4.2).  Printed as well: the scaled component lengths
        M b_B.  If all are positive the geometry may be integrated before the times (Section 4, "Geometry first or
        emission times first").
part 2  sharp against smooth emission window for {12}{3}: A_pi(T)/A_pi(infinity) with
        chi^2 = (box of length T) * (Gaussian of width w).  Each emission time integral gives
        FT[chi^2](E_{B(a)}-E_{B(a-1)}), hence
          ratio = int d omega/(2 pi) 4 sin^2(omega T/2)/(T omega^2) e^{-w^2 omega^2} h(omega)/h(0),
          h(omega) = int dE f_2(E+omega) f_1(E).

usage: check2_window.py 1 | 2 M betaM
"""

import os, sys

for v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ.setdefault(v, '1')
import numpy as np
from scipy.special import loggamma
from scipy.optimize import brentq


def lgam(s, mu):
    return 2 * np.real(loggamma(mu - 0.5 + 1j * s))  # log of |Gamma(mu-1/2+is)|^2


def lsinh(s):
    return 2 * np.pi * s + np.log1p(-np.exp(-4 * np.pi * s)) - np.log(2)


def part1():
    x, w = np.polynomial.legendre.leggauss(1500)
    for blocks, bM in (((3, 1), 0.05), ((3, 1), 0.3), ((4, 2, 1), 0.1), ((4, 2, 1), 1.0), ((5, 1), 0.02)):
        n, k = sum(blocks), len(blocks)
        u = brentq(lambda u: 2 * np.pi * k - n * bM * u - 2 * n * np.arctan(u), 1e-9, 2 * np.pi * k / (n * bM) + 10)
        bB = [(2 * np.pi - 2 * m * np.arctan(u)) / u for m in blocks]
        conc = ['yes' if b + 2 * m / (1 + u * u) > 0 else 'NO' for b, m in zip(bB, blocks)]
        out = []
        for M in (5, 10, 20, 40, 80, 160):
            # log of the integrand in s
            G = lambda s: np.log(s) + k * lsinh(s) + n * (lgam(s, M) - bM / M * s * s / 2)
            s0 = M * u
            d = 1e-3 * s0
            g1 = lambda s: (G(s + d) - G(s - d)) / (2 * d)
            sp = brentq(g1, 0.2 * s0, 5 * s0)
            g2 = (G(sp + d) - 2 * G(sp) + G(sp - d)) / d**2
            L = 8 * s0
            s = L * (x + 1) / 2
            v = G(s)
            ex = (np.exp(v - G(sp)) * w).sum() * L / 2
            out.append(ex / np.sqrt(2 * np.pi / -g2))
        print(
            'blocks %-9s beta M=%.2f: u_pi=%.4f, M b_B = %s, log f_B concave at E_pi: %s;   exact/(saddle + one loop), M=5..160: %s'
            % (blocks, bM, u, ' '.join('%.3f' % b for b in bB), ' '.join(conc), ' '.join('%.4f' % o for o in out))
        )


def part2(M, bM):
    beta = bM / M
    smax = 6 * M + 20.0
    x, wg = np.polynomial.legendre.leggauss(1200)
    Em = smax**2 / 2
    l0 = lgam(0.0, M)
    lf = lambda m, E: lsinh(np.sqrt(2 * E)) + m * (lgam(np.sqrt(2 * E), M) - l0 - beta * E)

    def logh(o):
        lo = max(0.0, -o)
        e = lo + (Em - lo) * ((x + 1) / 2) ** 2
        v = lf(2, e + o) + lf(1, e)
        m = v.max()
        return m + np.log((np.exp(v - m) * (Em - lo) * (x + 1) / 2 * wg).sum())

    om = np.linspace(-0.9 * Em, 0.9 * Em, 4001)
    lh = np.array([logh(o) for o in om]) - logh(0.0)
    sig = -(logh(1e-3) - logh(-1e-3)) / 2e-3  # mean of -(log f_2)' = sigma_{12}
    print(
        'M=%g beta M=%g: max log h(omega)/h(0) = %.2f at omega = %.1f; sigma_{12}/beta = %.3f'
        % (M, bM, lh.max(), om[lh.argmax()], sig / beta)
    )
    p = np.logspace(-7, np.log10(om[-1]), 60001)
    for Tb in (100, 1000, 10000):
        T = Tb * beta
        out = []
        for wb in (0, 0.5, 1, 2):
            s = 0.0
            for sg in (1, -1):
                r = np.exp(np.interp(sg * p, om, lh) - (wb * beta * p) ** 2) - 1
                k = np.where(p * T > 200, 0.5, np.sin(p * T / 2) ** 2)
                s += np.trapezoid(4 * k / (T * p * p) * r, p)
            out.append(1 + s / (2 * np.pi))
        print(
            '   T = %5d beta: A(T)/A(inf) for w/beta = 0 (sharp), 0.5, 1, 2: %s'
            % (Tb, ' '.join('%.4f' % v if v < 1e3 else '%.3e' % v for v in out))
        )


if __name__ == '__main__':
    part1() if sys.argv[1] == '1' else part2(float(sys.argv[2]), float(sys.argv[3]))
