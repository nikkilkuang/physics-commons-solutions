"""Illustration in floating point (not a step of the proof, and not a proof): the slope P'(alpha) and the period L(alpha) of the slow orbit for 16 values of c.

python3 period_slope.py PROCESSES
Newton's method in Fourier space for alpha <= 2.8, time integration for 2.9 <= alpha <= 12.  Printed for every c: the smallest value of P' - 4 and of (P' - 4) / (1 - c)^2 and where it is taken, the value at alpha = 12
with the limit 1/c, and whether L increases along the grid for alpha <= 6 (above, its growth is smaller than the accuracy for c near 1).
Check: the terms of first order in s of (3.3) give (P' - 4) / (1 - c)^2 -> (8 / (5 pi)) / (c + (3/5 - 2/(5 pi)) (1 - c)^2) at the Hopf point; the last column compares this limit with the value at alpha = 1.5712."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import family_fourier as ff
from compare_tail import orbit

h = 1e-3


def one(c):
    period = lambda x: 2 * np.pi / ff.full(x)[0].real
    x, par, rows = ff.hopf(c), np.pi / 2, []
    for a in np.concatenate([[1.5712], np.arange(1.575, 2.81, 0.025)]):
        x, par = ff.follow(x, "alpha", par, a, c), a
        P, right = period(x), period(ff.follow(x, "alpha", a, a + h, c))
        if a - h > np.pi / 2:
            slope = (right - period(ff.follow(x, "alpha", a, a - h, c))) / (2 * h)
        else:  # one-sided difference next to the Hopf point
            slope = (-3 * P + 4 * right - period(ff.follow(x, "alpha", a, a + 2 * h, c))) / (2 * h)
        rows.append((a, P / a, slope))
    for a in np.concatenate([np.arange(2.9, 6.01, 0.1), np.arange(6.5, 12.1, 0.5)]):
        lower, upper = (orbit(a + e, c, n=800, rounds=14)[1] for e in (-2 * h, 2 * h))
        rows.append((a, (lower + upper) / (2 * a), (upper - lower) / (4 * h)))
    a, L, slope = np.array(rows).T
    K = (slope - 4) / (1 - c) ** 2
    i = K.argmin()
    exact = 8 / (5 * np.pi) / (c + (0.6 - 0.4 / np.pi) * (1 - c) ** 2)
    return c, slope.min() - 4, K[i], a[i], K[-1], bool((np.diff(L[a < 6.05]) > 0).all()), K[0] - exact


if __name__ == "__main__":
    np.seterr(over="ignore")
    C = (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 0.98, 0.99)
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        R = list(pool.map(one, C))
    for c, low, k, where, last, up, diff in R:
        print("c = %.2f: min (P' - 4) = %.2e; min (P' - 4)/(1 - c)^2 = %.4f at alpha = %.4f; at alpha = 12: %.4f (1/c = %.4f); L increases for alpha <= 6: %s; first value - limit at the Hopf point: %.4f" % (c, low, k, where, last, 1 / c if c else np.inf, up, diff))
    print("%d values of c; smallest (P' - 4)/(1 - c)^2: %.4f; L increases in all cases: %s" % (len(R), min(r[2] for r in R), all(r[5] for r in R)))
