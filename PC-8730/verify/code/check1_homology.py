"""Theorem 1(b), usage: check1_homology.py n   (n>=2)
(i)  the traced thimble of u_0 crosses the imaginary axis inside the gap |Im u|<1 (random B, tau, M);
(ii) int_R = int_thimble for the exact Gamma-function integrand.
"""

import numpy as np, sys
from thimble_lib import *


def partA(n, trials=12, seed=1):
    rng = np.random.default_rng(seed + 100 * n)
    mx = 0
    mr = 0
    for _ in range(trials):
        B = 10 ** rng.uniform(-1.3, 0.8)
        tau = B * np.tan(rng.uniform(0.05, 1.45))
        C = B + 1j * tau
        M = rng.uniform(3, 12)
        us = u0(n, B, tau)
        thimble.last_cross = None
        L, y = thimble(n, C, us, -1, M=M)
        R, _ = thimble(n, C, us, +1, M=M)
        assert y is not None and abs(y) < 1, (n, B, tau, M, y)
        ls = saddle(n, C, M, us).real
        J = path_integral(np.concatenate([L[::-1], R[1:]]), n, C, M, ls)
        I = real_line(n, C, M, ls, N=9000)
        mx = max(mx, abs(y))
        mr = max(mr, abs(J / I - 1))
    print('n=%d trials=%d  max |y_cross| = %.4f (<1)   max |int_J/int_R - 1| = %.2e' % (n, trials, mx, mr), flush=True)


if __name__ == '__main__':
    partA(int(sys.argv[1]))
