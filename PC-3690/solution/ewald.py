"""Split Mellin sums for the rank-one and rank-two SL(5) series.

H is a positive definite determinant-one Gram matrix. The fast path uses
double precision. See solution.md for the subtraction and truncation bounds.
"""
from itertools import combinations
from math import ceil, floor, gcd, pi, sqrt, exp, erfc
import ctypes

import mpmath as mp
import numpy as np
from numba import njit
from numba.extending import get_cython_function_address
from scipy import special

PAIRS = np.array(list(combinations(range(5), 2)), dtype=np.int64)


def xi(s):
    return mp.gamma(s / 2) * mp.zeta(s) / mp.pi ** (s / 2)


with mp.workdps(45):
    X5, X4, X2 = map(float, [xi(5), xi(4), xi(2)])
    Z5 = float(mp.zeta(5))
    XI_FP = float((mp.euler - mp.log(4 * mp.pi)) / 2)
    CONST1 = -0.2 - XI_FP
    CONST2 = -5 / 8 - X2 * (0.2 + XI_FP) - float(mp.diff(xi, 2))


def normalize(gram):
    return np.asarray(gram, float) / np.linalg.det(gram) ** 0.2


def examples():
    b = np.eye(5)
    b[-1, :-1] = -1
    b[-1, -1] = 2
    d = normalize(b.T @ b)
    a = normalize(np.eye(5) + np.ones((5, 5)))
    # A5 plus a fundamental weight: paper (2.18)-(2.20).
    c = np.full((5, 5), 1.0)
    c[np.diag_indices(5)] = 4
    c[0, :] = c[:, 0] = -4
    c[0, 0] = 10
    plus = normalize(c)
    return {'D5': d, 'D5dual': np.linalg.inv(d), 'Z5': np.eye(5),
            'A5': a, 'A5dual': np.linalg.inv(a),
            'A5plus2': plus, 'A5plus3': np.linalg.inv(plus)}


def generic():
    r = np.random.default_rng(3690)
    v = np.eye(5) + np.triu(r.uniform(-0.32, 0.32, (5, 5)))
    return normalize(v.T @ v)


@njit(cache=True)
def lattice_vectors(upper, radius):
    """Enumerate the integer ellipsoid, one representative modulo sign."""
    n = len(upper)
    squared = radius * radius * (1 + 2e-13)
    coords = np.zeros(n, dtype=np.int64)
    hi = np.zeros(n, dtype=np.int64)
    used = np.zeros(n + 1)
    centers = np.zeros(n)
    idx = n - 1
    rows = []
    descend = True
    while idx < n:
        if descend:
            offset = 0.
            for j in range(idx + 1, n):
                offset += upper[idx, j] * coords[j]
            centers[idx] = -offset / upper[idx, idx]
            width = sqrt(max(0., squared - used[idx + 1])) / upper[idx, idx]
            coords[idx] = ceil(centers[idx] - width - 1e-12)
            hi[idx] = floor(centers[idx] + width + 1e-12)
        if coords[idx] > hi[idx]:
            idx += 1
            if idx < n:
                coords[idx] += 1
            descend = False
            continue
        used[idx] = used[idx + 1] + (upper[idx, idx] * (coords[idx] - centers[idx])) ** 2
        if idx > 0:
            idx -= 1
            descend = True
            continue
        for j in range(n):
            if coords[j]:
                if coords[j] > 0:
                    rows.append(coords.copy())
                break
        coords[0] += 1
        descend = False
    arr = np.empty((len(rows), n), dtype=np.int64)
    for i, row in enumerate(rows):
        arr[i] = row
    return arr


@njit(cache=True)
def reduced_planes(vec, lens, prod, area):
    """One unit of mass per sublattice, including non-saturated lattices."""
    qs = []
    weights = []
    eps = 5e-12
    for i in range(len(vec)):
        a = lens[i]
        if a > area * 2 / sqrt(3.) * (1 + eps):
            break
        max_b = (area * area / a + a / 4) * (1 + eps)
        for j in range(len(vec)):
            b = lens[j]
            if b > max_b:
                break
            if b < a * (1 - eps) or i == j:
                continue
            dot = 0.
            for k in range(5):
                dot += prod[i, k] * vec[j, k]
            if 2 * abs(dot) > a * (1 + eps) or a * b - dot * dot > area * area * (1 + eps):
                continue
            equal = abs(a - b) <= a * eps
            edge = abs(2 * abs(dot) - a) <= a * eps
            denominator = 6 if equal and edge else (2 if equal or edge else 1)
            q = np.empty(10, dtype=np.int64)
            for k in range(10):
                x, y = PAIRS[k]
                q[k] = vec[i, x] * vec[j, y] - vec[i, y] * vec[j, x]
            qs.append(q)
            weights.append(1. / denominator)
    arr = np.empty((len(qs), 10), dtype=np.int64)
    wt = np.empty(len(qs))
    for i, q in enumerate(qs):
        arr[i] = q
        wt[i] = weights[i]
    return arr, wt


def basis_weight_charges(metric, area, vq):
    """Gauss candidates and wall weights used by the archived numerical searches."""
    upper = np.linalg.cholesky(metric).T.copy()
    # The shortest lattice vector has squared length <= min(diag(metric)).
    seeds = lattice_vectors(upper, sqrt(min(np.diag(metric))) * (1 + 1e-12))
    amin = np.einsum('ij,ij->i', seeds @ metric, seeds).min()
    # On [amin,2*area/sqrt(3)] the admissible upper bound on b decreases.
    radius = sqrt(max(vq, area**2 / amin + amin / 4, 2 * area / sqrt(3.)))
    vec = lattice_vectors(upper, radius)
    prod = vec @ metric
    lens = np.einsum('ij,ij->i', vec, prod)
    order = lens.argsort()
    vec, lens, prod = vec[order], lens[order], prod[order]
    q, weight = reduced_planes(vec, lens, prod, area)
    return vec[lens <= vq * (1 + 1e-12)], q, weight


@njit(cache=True)
def plane_contents(blades):
    """Retain each unoriented integral blade once with its integer sublattice count."""
    seen = set()
    keep = np.empty(len(blades), dtype=np.int64)
    weights = np.empty(len(blades))
    count = 0
    for idx, row in enumerate(blades):
        sign = 0
        for value in row:
            if value:
                sign = 1 if value > 0 else -1
                break
        if not sign:
            continue
        key = (sign*row[0], sign*row[1], sign*row[2], sign*row[3], sign*row[4],
               sign*row[5], sign*row[6], sign*row[7], sign*row[8], sign*row[9])
        if key in seen:
            continue
        seen.add(key)
        content = 0
        for value in row:
            content = gcd(content, abs(value))
        # Binary Hermite normal form gives sigma_1(content) sublattices.
        total = 0
        divisor = 1
        while divisor <= content // divisor:
            if content % divisor == 0:
                quotient = content // divisor
                total += divisor
                if quotient != divisor:
                    total += quotient
            divisor += 1
        keep[count], weights[count] = idx, total
        count += 1
    return blades[keep[:count]], weights[:count]


def charges(metric, area, vq):
    vectors, candidates, _ = basis_weight_charges(metric, area, vq)
    blades, weights = plane_contents(candidates)
    return vectors, blades, weights


def compound(g):
    x, y = PAIRS.T
    return g[np.ix_(x, x)] * g[np.ix_(y, y)] - g[np.ix_(x, y)] * g[np.ix_(y, x)]


def energy(h, area=5.5, vq=13.0):
    """Return Ê1, Ê3, and the Wilson coefficient, retaining A<=area, Q<=vq."""
    g = np.linalg.inv(h)
    v1 = CONST1
    v2 = CONST2
    for dual, metric in enumerate((h, g)):
        v, q, w = charges(metric, area, vq)
        x = pi * np.einsum('ij,ij->i', v @ metric, v)
        ex = np.exp(-x)
        j1 = ex / x
        jhalf = np.sqrt(pi / x) * special.erfc(np.sqrt(x))
        jthree = j1 + 0.5 * jhalf / x
        if dual:
            v1 += special.exp1(x).sum()
            v2 += (jthree - 0.25 * j1).sum()
        else:
            v1 += ((ex + 1.5 * jthree) / x).sum()
            v2 += (j1 - 0.25 * jthree).sum()
        a = np.sqrt(np.einsum('ij,ij->i', q @ compound(metric), q))
        y = 2 * pi * a
        if dual:
            kern = np.exp(-y) / y * (1 + 3 / y + 6 / y**2 + 6 / y**3)
        else:
            kern = special.expn(2, y)
        v2 += (2 * w / a * kern).sum()
    e1, e3 = v1 / X5, v2 / (X5 * X4)
    return np.array((e1, e3, Z5 * (e1 + (pi / 15) * e3)))


if __name__ == '__main__':
    from time import perf_counter
    for label, h in {**examples(), 'generic': generic()}.items():
        t = perf_counter()
        print(label, energy(h), 'seconds', perf_counter() - t, flush=True)
