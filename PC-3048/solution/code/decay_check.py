#!/usr/bin/env python3
"""Check of Sec. 9(vi)(C) in d = 1: (U) with r = h = 0, Gaussian noise, start 4/l^2, three lattice constants, same white noise, each sample together with its negative.
Prints (1) step 9: the smallest Lambda >= 1 with |Z| <= Lambda (T = infinity: b = 2 + Lambda) and the maximum of g(.,1) - (4+b+Z), which has to be negative;
       (2) step 10: smallest and largest force of g0 = 4+b+Z, the start of the comparison solution (positive, and bounded for a -> 0);
       (3) step 10: maximum over sites and times of g(1+l) - f(1+l/sqrt(M)), which has to be <= 0;
       (4) <g>(l), average over the pair, so that the final state has mean 0; local exponent -dln<g>/dln l: grows without bound, mean field has 2.
usage: decay_check.py [length]"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import sys
import numpy as np
from numba import njit


@njit(cache=True)
def step(g, s, a, dt, root, tol):
    """implicit step of dg/dl = -sqrt(max(0,R)) (root = True) or dg/dl = -R (root = False), R = -g'' + g^3 - s, by Gauss-Seidel with exact local solution"""
    n = g.size; x = g.copy(); i2 = 1 / a ** 2
    for sweep in range(20000):
        e = 0.0
        for col in range(2):
            for i in range(col, n, 2):
                nb = (x[i - 1] + x[(i + 1) % n]) * i2 + s[i]; K = 2 * i2
                if root:
                    if K * g[i] + g[i] ** 3 - nb <= 0: y = g[i]
                    else:                                  # (g-y)^2/dt^2 = K y + y^3 - nb, unique root below g
                        hi = g[i]; lo = g[i] - 1.0
                        while (g[i] - lo) ** 2 / dt ** 2 < K * lo + lo ** 3 - nb: lo -= 2 * (g[i] - lo)
                        y = min(max(x[i], lo), hi)
                        for q in range(100):
                            f = (g[i] - y) ** 2 / dt ** 2 - (K * y + y ** 3 - nb); fp = -2 * (g[i] - y) / dt ** 2 - K - 3 * y * y
                            if f > 0: lo = y
                            else: hi = y
                            z = y - f / fp; z = z if lo < z < hi else 0.5 * (lo + hi)
                            if abs(z - y) < 1e-14 * (1 + abs(y)): break
                            y = z
                else:
                    y = x[i]
                    for q in range(50):
                        f = (y - g[i]) / dt + K * y + y ** 3 - nb; z = y - f / (1 / dt + K + 3 * y * y)
                        if abs(z - y) < 1e-14 * (1 + abs(y)): break
                        y = z
                e = max(e, abs(y - x[i])); x[i] = y
        if e < tol: return x
    return x


def relax(g, s, a, grid, root, tol=1e-9):
    out = [g.copy()]
    for l0, l1 in zip(grid[:-1], grid[1:]): g = step(g, s, a, l1 - l0, root, tol); out.append(g.copy())
    return out


def one(s, a, b, l0=0.05, lmax=7.0):
    n = s.size; q = 2 * np.pi * np.fft.rfftfreq(n); Z = np.fft.irfft(np.fft.rfft(s) / ((2 - 2 * np.cos(q)) / a ** 2 + 1), n); g0 = 4 + b + Z
    R0 = -(np.roll(g0, 1) + np.roll(g0, -1) - 2 * g0) / a ** 2 + g0 ** 3 - s; M = R0.max(); g1 = relax(np.full(n, 4 / l0 ** 2), s, a, np.geomspace(l0, 1, 240), True)[-1]
    grid = np.arange(1, lmax + 1e-4, 0.02); G = relax(g1, s, a, grid, True); F = relax(g0, s, a, 1 + (grid - 1) / np.sqrt(M), False)
    return grid, np.array([x.mean() for x in G]), (g1 - g0).max(), R0.min(), M, max((x - y).max() for x, y in zip(G, F))


if __name__ == '__main__':
    Len = int(sys.argv[1]) if len(sys.argv) > 1 else 512; fine = np.random.default_rng(5).standard_normal(Len * 8) * np.sqrt(8.0)       # white noise in cells of size 1/8
    for a in (0.5, 0.25, 0.125):
        s = fine.reshape(-1, int(round(8 * a))).mean(1); q = 2 * np.pi * np.fft.rfftfreq(s.size); Z = np.fft.irfft(np.fft.rfft(s) / ((2 - 2 * np.cos(q)) / a ** 2 + 1), s.size); Lam = max(1.0, np.abs(Z).max())
        A, B = one(s, a, 2 + Lam), one(-s, a, 2 + Lam); grid = A[0]; m = (A[1] + B[1]) / 2
        print(f'a={a}: Lambda={Lam:.2f}  max[g(1)-(4+b+Z)]={max(A[2], B[2]):+.2f}  forces of g0: {min(A[3], B[3]):.0f} ... {max(A[4], B[4]):.0f}  max[g(1+l)-f(1+l/sqrt M)]={max(A[5], B[5]):+.4f}')
        k = [int(round((l - 1) / 0.02)) for l in (1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6)]; f = lambda v, fmt: ' '.join(fmt % x for x in v)
        print('   l              ' + f(grid[k], '%9.1f')); print('   <g>            ' + f(m[k], '%9.5f')); print('   4/l^2          ' + f(4 / grid[k] ** 2, '%9.5f'))
        print('   local exponent ' + f([-np.log(m[i + 10] / m[i - 10]) / np.log(grid[i + 10] / grid[i - 10]) if m[i + 10] > 1e-7 else np.nan for i in k], '%9.1f'), flush=True)
