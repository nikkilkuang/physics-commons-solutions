"""Example of Section 7: a linear horseshoe with four symbols which is not transitive.

Expansion rate l1 for the symbols 1,2 and l2 > l1 for 3,4; all transitions are allowed except {3,4} -> {1,2}.
(1) s0 = zero of the pressure s -> log(spectral radius of (T_ij l_i^{-s})) equals log 2 / log l1.
(2) Covering exponent of T itself: the number of words of length n that start with 3, weighted by (product of rates)^{-s},
    stays bounded and bounded below exactly at s = log 2 / log l2; this is the dimension of T on an unstable leaf in rectangle 3.
So the dimension of T on unstable leaves depends on the leaf, and only the upper bound by s0 holds for all leaves.
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import numpy as np
from scipy.optimize import brentq

T = np.array([[1, 1, 1, 1], [1, 1, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]], float)   # T[i, j] = 1: i may be followed by j


def weight(s, l1, l2):
    return np.diag([l1 ** -s, l1 ** -s, l2 ** -s, l2 ** -s]) @ T


def s0(l1, l2):
    return brentq(lambda s: np.log(np.abs(np.linalg.eigvals(weight(s, l1, l2))).max()), 1e-6, 2)


def leaf_exponent(first, l1, l2, n=200):
    """Growth rate in n of the weighted number of words of length n starting with `first`, as a function of s; return its zero."""
    def rate(s):
        v, log = np.ones(4), 0.0
        W = weight(s, l1, l2)
        logs = []
        for k in range(n):
            v = W @ v
            c = v[first]
            logs.append(log + np.log(c))
            m = v.max(); v = v / m; log += np.log(m)
        return (logs[-1] - logs[n // 2 - 1]) / (n - n // 2)
    return brentq(rate, 1e-6, 2)


for l1, l2 in [(3.0, 7.0), (2.5, 9.0), (4.0, 5.0)]:
    a, b = s0(l1, l2), leaf_exponent(2, l1, l2)
    c = leaf_exponent(0, l1, l2)
    print(f'rates {l1}, {l2}: s0 = {a:.4f} (log2/log l1 = {np.log(2)/np.log(l1):.4f}); '
          f'leaf in rectangle 3: {b:.4f} (log2/log l2 = {np.log(2)/np.log(l2):.4f}); leaf in rectangle 1: {c:.4f}')
    assert abs(a - np.log(2) / np.log(l1)) < 1e-6
    assert abs(b - np.log(2) / np.log(l2)) < 1e-6
    assert abs(c - a) < 2e-2 and b < a
print('OK')
