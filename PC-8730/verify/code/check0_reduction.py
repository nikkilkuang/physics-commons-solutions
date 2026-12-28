"""Section 2: the integrals over real renormalized slice/brane lengths ell that reduce the path integral on the
contour to one integral over s.

 (i)   brane [1911.11977, appendix on Z_n]:
          int_R dl e^{(1/2-mu) l} K_{2is}(4 e^{-l/2}) = 2^{-2 mu} |Gamma(mu-1/2+is)|^2
 (ii)  asymptotic segment of COMPLEX length b, Re b > 0, tested on wave packets in s:
          int_R dl e^{l/2} phi_b(l) 2 K_{2is}(4 e^{-l/2}) = e^{-b s^2/2},
          phi_b(l) = 4 e^{-l/2} int_0^inf ds' rho(s') e^{-b s'^2/2} K_{2is'}(4 e^{-l/2})
       The l-integral converges on the REAL l axis for every Re b > 0: real-time segments need no rotation of ell.
 (iii) unfolding, for complex B:
          4 pi^2 int_0^inf ds rho(s) e^{-B s^2/2} |Gamma|^{2n} = int_R ds s e^{2 pi s} e^{-B s^2/2} |Gamma|^{2n}

K_{2is}(x) = int_0^inf dt e^{-x cosh t} cos(2 s t); all integrands analytic, uniform grids (trapezoid rule).
"""

import numpy as np
from scipy.special import loggamma

rho = lambda s: s * np.sinh(2 * np.pi * s) / (2 * np.pi**2)


def K(s, l, dt=0.02, T=60.0):
    t = np.arange(0, T, dt)
    w = np.full(t.size, dt)
    w[0] /= 2
    return np.cos(2 * np.outer(s, t)) @ (w[:, None] * np.exp(-4 * np.exp(-l / 2)[None, :] * np.cosh(t)[:, None]))


for mu, s in ((1.5, 0.3), (2.5, 1.1), (4.0, 2.0)):
    l = np.arange(-12, 90, 0.05)
    I = 0.05 * np.sum(np.exp((0.5 - mu) * l) * K(np.array([s]), l)[0])
    print(
        '(i)   mu=%.1f s=%.1f  ratio-1 = %.1e'
        % (mu, s, I / (2 ** (-2 * mu) * np.exp(2 * loggamma(mu - 0.5 + 1j * s).real)) - 1)
    )
ds = 0.02
l = np.arange(-10, 110, 0.05)


def test(b, s0, smax):
    s = np.arange(ds / 2, smax, ds)
    Ks = K(s, l)
    g = s * np.exp(-8 * (s - s0) ** 2)
    phi = 4 * np.exp(-l / 2) * ds * ((rho(s) * np.exp(-b * s * s / 2)) @ Ks)
    tst = ds * ((rho(s) * g * 2) @ Ks)
    return abs(0.05 * np.sum(np.exp(l / 2) * phi * tst) / (ds * np.sum(rho(s) * g * np.exp(-b * s * s / 2))) - 1)


# the weight exp(2 pi s - Re b s^2/2) peaks at s = 2 pi/Re b, so the grid in s must extend well beyond that
# point
for b, s0 in ((2.0, 0.7), (2.0 + 3.0j, 0.7), (1.5 - 4.0j, 1.2), (2.0 + 8.0j, 1.0)):
    print(
        '(ii)  b=%s: wave packet at s=%.1f, |ratio-1| for s-cutoff 6, 9, 12:' % (b, s0),
        ' '.join('%.1e' % test(b, s0, c) for c in (6.0, 9.0, 12.0)),
    )
x = np.arange(0.005, 40, 0.01)
for n, mu, B in ((1, 2.0, 1 + 2j), (3, 1.5, 0.5 - 1j)):
    G = lambda s: np.exp(2 * n * loggamma(mu - 0.5 + 1j * s).real - B * s * s / 2)
    a = 4 * np.pi**2 * 0.01 * np.sum(rho(x) * G(x))
    y = np.concatenate([-x[::-1], x])
    c = 0.01 * np.sum(y * np.exp(2 * np.pi * y) * G(y))
    print('(iii) n=%d mu=%.1f B=%s: |ratio-1| = %.1e' % (n, mu, B, abs(a / c - 1)))
