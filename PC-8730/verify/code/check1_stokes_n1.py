"""n=1: the window of Theorem 1(c).
Part 1: the thimble reaches the line of poles iff 0<|tau|<pi and Im F_1(u0) < -2 pi + |tau|/2: boundary curve,
        critical B,
        comparison with traced thimbles.
Part 2: inside the window  int_R = int_J - 2 pi i (sum of residues of the poles that J passes),
        with the exact integrand; J is continued through the gap between two poles by the descent curve of F
            on the left.
Part 3: the same with int_R computed along the real line in multiprecision arithmetic (it has large
        cancellations).
"""

import numpy as np, mpmath as mp
from scipy.optimize import brentq
from scipy.special import gammaln
from thimble_lib import *

crit = lambda B, tau: complex(F(u0(1, B, tau), 1, B + 1j * tau)).imag - (-2 * np.pi + tau / 2)


def window(B):
    ts = np.linspace(0.01, np.pi, 120)
    v = [crit(B, t) for t in ts]
    r = [brentq(lambda t: crit(B, t), ts[i], ts[i + 1]) for i in range(len(ts) - 1) if v[i] * v[i + 1] < 0]
    return r


for B in (0.1, 0.2, 0.3, 0.4, 0.5, 0.55, 0.6):
    print('B=%.2f Stokes window in tau:' % B, ['%.4f' % x for x in window(B)])
f = lambda B: min(crit(B, t) for t in np.linspace(0.05, 3.1, 150))
Bc = brentq(f, 0.4, 0.8, xtol=1e-6)
ts = np.linspace(0.05, 3.1, 3000)
tc = ts[np.argmin([crit(Bc, t) for t in ts])]
print('critical B_c (no window for B>B_c): %.5f at tau=%.4f' % (Bc, tc))
# compare criterion with traced thimbles
rng = np.random.default_rng(3)
bad = 0
for _ in range(40):
    B = rng.uniform(0.05, 0.9)
    tau = rng.uniform(0.05, 6)
    us = u0(1, B, tau)
    thimble.last_cross = None
    L, y = thimble(1, B + 1j * tau, us, -1, M=2.0)
    hits = abs(y) >= 1
    pred = (tau < np.pi) and crit(B, tau) < 0
    if hits != pred:
        bad += 1
        print('mismatch', B, tau, y, crit(B, tau))
print('criterion vs traced thimble: mismatches =', bad, 'of 40')


def seg(a, b, n):
    return a + (b - a) * np.linspace(0, 1, n + 1)


def left_path(C, yc, M, Re_drop, h=0.002, lmax=60000):
    """steepest descent of F (principal branch) from -i yc into Re u<0; fails if it returns to the pole line"""
    z = -1j * yc - 1e-9
    F0 = complex(F(z, 1, C))
    pts = [-1j * yc, z]

    def v(z):
        g = -np.conj(complex(dF(z, 1, C)))
        return g / abs(g)

    for _ in range(lmax):
        hh = h * max(1.0, abs(z))
        k1 = v(z)
        k2 = v(z + hh / 2 * k1)
        k3 = v(z + hh / 2 * k2)
        k4 = v(z + hh * k3)
        zn = z + hh / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        zn = zn - 1j * (complex(F(zn, 1, C)).imag - F0.imag) / complex(dF(zn, 1, C))
        assert zn.real < 0, 'returned to the imaginary axis'
        z = zn
        pts.append(z)
        if M * (F0.real - complex(F(z, 1, C)).real) > Re_drop and z.imag > 0:
            break
    return np.array(pts)


def residue(j, C, M, ls):
    """residue of the exact integrand at u = -i(1+(j-1/2)/M)"""
    u = -1j * (1 + (j - 0.5) / M)
    return (
        u
        * np.exp(2 * np.pi * M * u - C * M * u * u / 2 + loggamma(M * (1 + 1j * u) - 0.5) - gammaln(j + 1) - ls)
        * (-1) ** j
        / (-1j * M)
    )


rng = np.random.default_rng(11)
k = 0
worst = 0
below = True
while k < 12:
    B = rng.uniform(0.05, 0.55)
    tau = rng.uniform(0.05, 1.8)
    if crit(B, tau) >= 0:
        continue
    k += 1
    M = [2.0, 4.0, 8.0, 16.0][k % 4]
    C = B + 1j * tau
    us = u0(1, B, tau)
    ls = float((M * complex(F(us, 1, C))).real) + (2 * M - 2) * np.log(M) - 2 * M
    R, _ = thimble(1, C, us, +1, M=M, Re_drop=45, h=0.002)
    L, y = thimble(1, C, us, -1, M=M, Re_drop=45, h=0.002)
    jc = max(0, int(round(M * (abs(y) - 1))))
    yc = 1 + jc / M  # middle of a gap between two poles
    j = np.where(L.real < 0.05)[0][0]
    left = left_path(C, yc, M, 45)
    pJ = np.concatenate([left[::-1], np.concatenate([L[:j], seg(L[j], -1j * yc, 400)[1:]])[::-1][1:], R[1:]])
    # a path homologous to R in the cut plane, without the large cancellations of the real line
    i = np.where((left[:-1].imag < 0) & (left[1:].imag >= 0))[0][0]
    xm = left[i + 1]
    j = np.where(L.real < 0.3)[0][0]
    z = L[j]
    pR = np.concatenate(
        [
            left[i + 1 :][::-1],
            seg(xm, -0.4j, 400)[1:],
            seg(-0.4j, z.real - 0.4j, 60)[1:],
            seg(z.real - 0.4j, z, 300)[1:],
            L[:j][::-1],
            R[1:],
        ]
    )
    IJ = path_integral(pJ, 1, C, M, ls)
    IR = path_integral(pR, 1, C, M, ls)
    Rs = 2j * np.pi * sum(residue(q, C, M, ls) for q in range(jc + 1))
    bound = np.exp(M * (complex(F(-1j * yc + 1e-12, 1, C)).real - complex(F(us, 1, C)).real))
    mis = abs(IJ - Rs - IR) / abs(IR)
    worst = max(worst, mis)
    below &= abs(Rs / IR) < bound
    print(
        'B=%.3f tau=%.3f M=%2g: J crosses at y1=%.3f, passes %2d poles; |residues/integral| %.1e, exp(M(r(y1)-Re F(u0))) %.1e; mismatch %.0e'
        % (B, tau, M, abs(y), jc + 1, abs(Rs / IR), bound, mis)
    )
print('decomposition inside the window: largest mismatch %.1e; residues below the bound: %s' % (worst, below))


def real_line_mp(C, M, ls, a=0.6):
    """trapezoidal rule on the real line (exponentially accurate); working precision above the cancellation"""
    B = C.real
    top = M * 2 * np.pi**2 / B
    mp.mp.dps = int(top / 2.3) + 40
    Cm = mp.mpc(C.real, C.imag)
    Mm = mp.mpf(M)
    half = mp.mpf(1) / 2
    h = mp.mpf(2 * np.pi * a / (top + M * abs(C.imag) * a * 2 * np.pi / B * 1.5 + 100))
    U = 2 * np.pi / B + np.sqrt(2 * (top + 80) / (M * B))
    s = mp.mpc(0)
    for k in range(-int(U / float(h)) - 1, int(U / float(h)) + 2):
        u = k * h
        s += u * mp.exp(
            2 * mp.pi * Mm * u - Cm * Mm * u * u / 2 + 2 * mp.re(mp.loggamma(Mm * (1 + 1j * u) - half)) - mp.mpf(ls)
        )
    return complex(s * h)


for B, tau, M in ((0.458, 1.011, 2.0), (0.234, 0.945, 2.0), (0.3, 0.9, 2.0)):
    C = B + 1j * tau
    us = u0(1, B, tau)
    ls = float((M * complex(F(us, 1, C))).real) + (2 * M - 2) * np.log(M) - 2 * M
    R, _ = thimble(1, C, us, +1, M=M, Re_drop=45, h=0.002)
    L, y = thimble(1, C, us, -1, M=M, Re_drop=45, h=0.002)
    jc = max(0, int(round(M * (abs(y) - 1))))
    yc = 1 + jc / M
    j = np.where(L.real < 0.05)[0][0]
    left = left_path(C, yc, M, 45)
    pJ = np.concatenate([left[::-1], np.concatenate([L[:j], seg(L[j], -1j * yc, 400)[1:]])[::-1][1:], R[1:]])
    I = real_line_mp(C, M, ls)
    IJ = path_integral(pJ, 1, C, M, ls)
    Rs = 2j * np.pi * sum(residue(q, C, M, ls) for q in range(jc + 1))
    print(
        'B=%.3f tau=%.3f M=%g: real line %.12f%+.12fi; J alone differs by %.1e, J - residues by %.1e'
        % (B, tau, M, I.real, I.imag, abs(IJ - I) / abs(I), abs(IJ - Rs - I) / abs(I))
    )
