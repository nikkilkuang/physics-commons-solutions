"""Theorem 1(a).  (i) number of critical points of F_n on the principal sheet in Re u>0 and Re u<0 (argument
               principle, random C, Re C>0);
(ii) critical points on the other sheets, equation (3.3): 2 pi (1+Q) = C u + 2 n arctan u (the branes wind Q
     extra times in total around the horizon):
     Re F_Q(u_Q) - Re F(u_0) with F_Q = F + 2 pi Q u (+ imaginary constant).  They have weight 0; the table
         shows what including them would do.
"""

import numpy as np
from thimble_lib import F, u0


def Fp(u, n, C, Q=0):
    return 2 * np.pi * (1 + Q) - C * u - n * (np.log(1 + 1j * u) - np.log(1 - 1j * u)) / 1j


def count(n, C, side, R=1e4, eps=1e-9, N=120001):
    y = np.sinh(np.linspace(-1, 1, N) * np.arcsinh(R / 1e-3)) * 1e-3
    ph = np.linspace(np.pi / 2, -np.pi / 2, 20001)
    z = np.concatenate([side * eps + 1j * y, side * np.cos(ph) * R + 1j * np.sin(ph) * R])
    a = np.unwrap(np.angle(Fp(z, n, C)))
    return abs(round((a[-1] - a[0]) / (2 * np.pi)))


def uQ(n, B, tau, Q):  # continuation in tau from the real solution at tau=0 (exists for 1+Q>0)
    lo, hi = 0.0, 1e6
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 * np.pi * (1 + Q) - B * m - 2 * n * np.arctan(m) > 0 else (lo, m)
    u = complex(lo)
    for t in np.linspace(0, tau, 400)[1:]:
        for _ in range(60):
            C = B + 1j * t
            du = Fp(u, n, C, Q) / (-C - 2 * n / (1 + u * u))
            u -= du
            if abs(du) < 1e-14 * (1 + abs(u)):
                break
    return u


rng = np.random.default_rng(0)
for n in (1, 2, 3, 5, 8):
    r = {
        (count(n, C, 1), count(n, C, -1))
        for C in (B * (1 + 1j * np.tan(rng.uniform(-1.5, 1.5))) for B in 10 ** rng.uniform(-1.5, 1.5, 40))
    }
    print('n=%d: 40 random C, (critical points in Re u>0, in Re u<0) =' % n, r)
for n, B, tau in ((2, 0.5, 0.0), (2, 0.5, 1.5), (3, 0.3, 2.0), (1, 1.0, 2.0)):
    C = B + 1j * tau
    a = u0(n, B, tau)
    f0 = complex(F(a, n, C)).real
    row = []
    for Q in (1, 2, 4):
        u = uQ(n, B, tau, Q)
        assert abs(Fp(u, n, C, Q)) < 1e-8
        row.append(
            'Q=%d: u=%.3f%+.3fi  Re F_Q-Re F_0=%.3f'
            % (Q, u.real, u.imag, (complex(F(u, n, C)) + 2 * np.pi * Q * u).real - f0)
        )
    print('n=%d B=%.1f tau=%.1f: u_0=%.4f%+.4fi, Re F_0=%.4f | ' % (n, B, tau, a.real, a.imag, f0), ' ; '.join(row))
