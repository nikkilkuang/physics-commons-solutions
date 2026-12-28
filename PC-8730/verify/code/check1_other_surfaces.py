"""Section 2, "Only disks have saddles": surfaces with handles or extra connections, at fixed emission times.

A boundary circle with m branes and boundary length b that is glued to the rest along a closed geodesic of length l
gives T(l) = int_0^oo ds cos(l s)/pi gamma(s)^m exp(-b s^2/2).
(i)  Two circles joined to an annulus: the critical points have s_1=s_2=s and (b_1+b_2) s = (m_1+m_2) (log gamma)'(s), i.e.
     C u + 2 m arctan u = 0 with C=C_1+C_2, m=m_1+m_2 in the scaling of Section 3.  Number of solutions with Re u != 0
     (argument principle, random C with Re C>0).
(ii) Exact amplitudes of the annulus, int l dl T_1 T_2, and of the disk with one handle, int l dl V_{1,1}(l) T(l),
     V_{1,1}=(l^2+4 pi^2)/48, divided by gamma(0)^m and by the contribution of the edge l=s=0 of the moduli space
     (b -> b + 2 m psi'(mu-1/2), Gaussian integrals).  The ratio tends to 1: nothing else contributes.
(iii) Critical points at which branes wind.  With the lengths l_a and boost angles x_a of the branes as variables a circle
     has the exponent (2.4), in the scaling of Section 3
     S = -C u^2/2 + i u (l+2X) - sum_a [l_a + 4 e^{-l_a/2} cosh x_a],   X = sum_a x_a.
     Checked: gradient 0 at the critical points named in the text; their height relative to the edge point l=u=x_a=0;
     the largest Re S on the contour u in i(l+2X)/C + R, l>=0 is the value at the edge point.
"""

import numpy as np
from scipy.special import loggamma, polygamma

rng = np.random.default_rng(1)


def count(m, C, R=1e4, eps=1e-9, N=120001):
    y = np.sinh(np.linspace(-1, 1, N) * np.arcsinh(R / 1e-3)) * 1e-3
    ph = np.linspace(np.pi / 2, -np.pi / 2, 20001)
    z = np.concatenate([eps + 1j * y, np.cos(ph) * R + 1j * np.sin(ph) * R])
    f = C + 2 * m * (np.log(1 + 1j * z) - np.log(1 - 1j * z)) / (2j * z)  # even in u, so Re u<0 is the same
    a = np.unwrap(np.angle(f))
    return abs(round((a[-1] - a[0]) / (2 * np.pi)))


r = {count(m, B * (1 + 1j * np.tan(x))) for m in (1, 2, 3, 5, 8)
     for B, x in zip(10 ** rng.uniform(-1.5, 1.5, 40), rng.uniform(-1.5, 1.5, 40))}
print('annulus, 200 random (m,C): number of critical points with Re u>0 =', r)


def T(l, m, b, mu):
    w = 1 / np.sqrt((b + 2 * m * polygamma(1, mu - 0.5)).real)
    s = np.linspace(0, 14 * w, 6001)
    lg = 2 * loggamma(mu - 0.5 + 1j * s).real - 2 * loggamma(mu - 0.5)
    g = np.exp(m * lg - b * s * s / 2)
    g[0] *= 0.5
    return np.cos(np.outer(l, s)) @ g * (s[1] - s[0]) / np.pi


def exact(ms, bs, mu):
    bt = [b + 2 * m * polygamma(1, mu - 0.5) for m, b in zip(ms, bs)]
    L = 14 / np.sqrt(sum((1 / b).real for b in bt))
    x, w = np.polynomial.legendre.leggauss(400)
    l, w = L * (x + 1) / 2, L * w / 2
    t = [T(l, m, b, mu) for m, b in zip(ms, bs)]
    if len(ms) == 2:
        return (w * l) @ (t[0] * t[1]), np.sqrt(bt[0]) * np.sqrt(bt[1]) / (2 * np.pi * (bt[0] + bt[1]))
    return (w * l * (l * l + 4 * np.pi**2) / 48) @ t[0], (2 * bt[0] ** 2 + 4 * np.pi**2 * bt[0]) / (48 * np.sqrt(2 * np.pi * bt[0]))


a, e = exact((0, 0), (0.7 + 0.4j, 0.3 - 0.9j), 5.0)
print('annulus without branes against the closed formula: relative error %.1e' % abs(a / e - 1))
for name, ms, Cs in (('annulus', (1, 1), (0.5 + 1.5j, 0.8 - 0.7j)), ('annulus', (2, 1), (1 - 2j, 0.5 + 1.0j)), ('handle', (3,), (1.5 + 2j,))):
    out = []
    for M in (10, 40, 160, 640):
        a, e = exact(ms, [C / M for C in Cs], float(M))
        out.append('M=%d: %.5f%+.5fi' % (M, (a / e).real, (a / e).imag))
    print('%s, branes %s, C=%s: exact/edge  ' % (name, ms, Cs) + '  '.join(out))


def S(l, u, x, L, C):
    return -C * u * u / 2 + 1j * u * (l + 2 * x.sum()) - (L + 4 * np.exp(-L / 2) * np.cosh(x)).sum()


def grad(l, u, x, L, C):
    """derivatives with respect to u, x_a, l_a, and (last) l"""
    e = 4 * np.exp(-L / 2)
    return np.concatenate([[-C * u + 1j * (l + 2 * x.sum())], 2j * u - e * np.sinh(x), -1 + e * np.cosh(x) / 2, [1j * u]])


def brane(u, j):
    """critical x_a, l_a for given u and winding numbers j_a"""
    x = 1j * (np.arctan(complex(u)) + np.pi * np.array(j))
    return x, 2 * np.log(2 * np.cosh(x))


def solve(C, m, p):
    """solution of C u + 2 m arctan u = p with Re u>0, continued from Im C=0"""
    u = complex(p / (C.real + 2 * m))
    for t in np.linspace(0, 1, 201):
        c = complex(C.real, t * C.imag)
        for _ in range(200):
            d = (c * u + 2 * m * np.arctan(u) - p) / (c + 2 * m / (1 + u * u))
            u -= d if abs(d) < 0.5 * abs(u) else 0.5 * abs(u) * d / abs(d)
            if abs(d) < 1e-14 * (1 + abs(u)):
                break
    assert u.real > 0 and abs(C * u + 2 * m * np.arctan(u) - p) < 1e-9
    return u


def edge(m):
    return -m * (2 * np.log(2) + 2)


phi = lambda u: (1 + 1j * u) * np.log(1 + 1j * u) + (1 - 1j * u) * np.log(1 - 1j * u)
w = h = 0
for _ in range(100):  # one circle with its own geodesic: s=0
    m = int(rng.integers(1, 6))
    C = complex(10 ** rng.uniform(-1.5, 1), rng.uniform(-6, 6))
    j = rng.integers(-2, 3, m)
    x, L = brane(0, j)
    l = -2j * np.pi * j.sum()
    w = max(w, abs(grad(l, 0, x, L, C)).max())
    h = max(h, abs(S(l, 0, x, L, C).real - edge(m)))
print('winding branes, circle with its own geodesic, s=0, l=-2 pi i sum j_a, 100 cases: |gradient| %.0e, |height - edge| %.0e' % (w, h))
w = d = 0
low = 1e9
for _ in range(200):  # two circles glued to each other: u_1=u, u_2=-u
    m = rng.integers(1, 5, 2)
    Cs = [complex(10 ** rng.uniform(-1.5, 1), rng.uniform(-6, 6)) for _ in range(2)]
    q = int(rng.integers(1, 4))
    u = solve(Cs[0] + Cs[1], int(m.sum()), 2 * np.pi * q)
    j1, j2 = rng.integers(-2, 3, m[0]), rng.integers(-2, 3, m[1])
    j2[0] += q + j1.sum() - j2.sum()  # sum j2 - sum j1 = q
    x1, L1 = brane(u, j1)
    x2, L2 = brane(-u, j2)
    l = -1j * Cs[0] * u - 2 * x1.sum()
    g1, g2 = grad(l, u, x1, L1, Cs[0]), grad(l, -u, x2, L2, Cs[1])
    w = max(w, max(abs(g1[:-1]).max(), abs(g2[:-1]).max(), abs(g1[-1] + g2[-1])) / (1 + abs(l)))
    H = (S(l, u, x1, L1, Cs[0]) + S(l, -u, x2, L2, Cs[1])).real - edge(m.sum())
    V = 2 * np.pi * q * u - (Cs[0] + Cs[1]) * u * u / 2 + m.sum() * phi(u)
    d = max(d, abs(H - V.real) / (1 + abs(V)))
    low = min(low, H)
print('winding branes, two circles, s != 0, 200 cases: |gradient| %.0e, |height - edge - Re V(2 pi q)| %.0e, smallest height - edge %.3f' % (w, d, low))
w = 0
for B, tau in ((0.3, 0.7), (1.0, 2.5), (2.0, 0.4)):  # real critical points: b_1, b_2 = beta +- i tau, one brane each
    u = solve(complex(B), 1, 2 * np.pi)
    x1, L1 = brane(u, [-1])
    x2, L2 = brane(-u, [1])
    l = tau * u
    g1, g2 = grad(l, u, x1, L1, complex(B, tau)), grad(l, -u, x2, L2, complex(B, -tau))
    w = max(w, abs(g1[:-1]).max(), abs(g2[:-1]).max(), abs(g1[-1] + g2[-1]))
print('real critical points u=u_0(B), l=|tau| u for C=B+-i tau: |gradient| %.0e' % w)
top = -1e9
for _ in range(100000):
    sc = 10 ** rng.uniform(-3, 1)
    l = abs(rng.normal()) * sc
    r = 0
    for C, m in ((0.5 + 1.5j, 2), (0.8 - 0.7j, 1)):
        x = rng.normal(size=m) * sc
        L = 2 * np.log(2) + rng.normal(size=m) * min(sc, 3)
        r += S(l, 1j * (l + 2 * x.sum()) / C + rng.normal() * sc, x, L, C).real - edge(m)
    top = max(top, r)
print('largest Re S - edge at 100000 random points of the contour (two circles): %.1e' % top)
print('PASS' if h < 1e-9 and d < 1e-8 and low > 0 and top <= 0 and w < 1e-9 and r is not None else 'FAIL')
