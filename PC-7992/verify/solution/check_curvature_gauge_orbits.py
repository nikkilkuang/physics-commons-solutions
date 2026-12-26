"""Canonical curvature orbits and their coordinate derivatives, in both parities."""
from itertools import combinations, combinations_with_replacement
from math import comb

import numpy as np
import sympy as sp
from flint import nmod_mat


def scalar_mod(expr, prime):
    num, den = sp.fraction(sp.cancel(expr))
    return int(num) * pow(int(den), -1, prime) % prime


def curvature_jets(dimension, point, order, prime):
    """Covariant Weyl frame components and ordinary coordinate derivatives.

    The frame is the complex Euclidean canonical frame of hep-th/0611285.
    The last coordinate is the continued radial coordinate. Overall mass is one.
    """
    n = dimension // 2
    coordinates = sp.symbols(f'x:{n}')
    at = dict(zip(coordinates, point, strict=True))
    radius = coordinates[-1]
    potential = radius**(1-dimension % 2) / sp.prod(
        x*x-radius*radius for x in coordinates[:-1])
    grad = [potential.diff(x) for x in coordinates]
    keys = [key for degree in range(order+1)
            for key in combinations_with_replacement(range(n), degree)]
    output = {key: np.zeros((dimension,)*4, dtype='int64') for key in keys}

    def put(slots, expr):
        i, j, k, l = slots
        for key in keys:
            derivative = expr
            for axis in key:
                derivative = derivative.diff(coordinates[axis])
            entry = scalar_mod(derivative.subs(at), prime)
            for a, b, sign_ab in [(i, j, 1), (j, i, -1)]:
                for c, e, sign_ce in [(k, l, 1), (l, k, -1)]:
                    value = entry * sign_ab * sign_ce % prime
                    output[key][a, b, c, e] = value
                    output[key][c, e, a, b] = value

    for i, x in enumerate(coordinates):
        put((i, n+i, i, n+i), -grad[i].diff(x)/2)
        if dimension % 2:
            for a in (i, n+i):
                put((a, dimension-1, a, dimension-1), -grad[i]/(2*x))
    for i, j in combinations(range(n), 2):
        x, y = coordinates[i], coordinates[j]
        section = -(x*grad[i]-y*grad[j])/(2*(x*x-y*y))
        area = -(y*grad[i]-x*grad[j])/(2*(x*x-y*y))
        for a, b in [(i, j), (i, n+j), (n+i, j), (n+i, n+j)]:
            put((a, b, a, b), section)
        put((i, j, n+i, n+j), area)
        put((i, n+j, j, n+i), area)
        put((i, n+i, j, n+j), 2*area)
    for value in output.values():
        assert not np.any(np.einsum('abad->bd', value) % prime)
        assert not np.any((value+value.transpose(0, 2, 3, 1)
                           +value.transpose(0, 3, 1, 2)) % prime)
    return output


def frame_orbit(weyl, prime):
    """Apply every Euclidean skew generator on all four covariant slots."""
    d = weyl.shape[0]
    rows = []
    for i, j in combinations(range(d), 2):
        skew = np.zeros((d, d), dtype='int64')
        skew[i, j], skew[j, i] = 1, -1
        result = np.zeros_like(weyl)
        for slot in range(4):
            source = np.moveaxis(weyl, slot, 0)
            term = np.tensordot(skew, source, axes=(1, 0))
            result += np.moveaxis(term, 0, slot)
        rows.append(result % prime)
    return rows


def symbolic_identities():
    x, y, z = sp.symbols('x y z', nonzero=True)
    potential = sp.Function('f')(z)/((x*x-z*z)*(y*y-z*z))
    vx, vy = potential.diff(x), potential.diff(y)
    section = -(x*vx-y*vy)/(2*(x*x-y*y))
    area = -(y*vx-x*vy)/(2*(x*x-y*y))
    assert sp.cancel(section+potential*z*z/((x*x-z*z)*(y*y-z*z))) == 0
    assert sp.cancel(area/section-x*y/z**2) == 0
    assert sp.cancel(potential.diff(x, 2)/2
                     -potential*(3*x*x+z*z)/(x*x-z*z)**2) == 0

    potential = 1/(x*x-z*z)
    dx, dz = [-potential.diff(t, 2)/2 for t in (x, z)]
    tx, tz = [-potential.diff(t)/(2*t) for t in (x, z)]
    delta = 2*(dx*dx-dz*dz+tx*tx-tz*tz)
    assert sp.cancel(delta-16*(x*x+z*z)/(x*x-z*z)**5) == 0
    assert sp.cancel(dx/tx+(3*x*x+z*z)/(x*x-z*z)) == 0
    print('Mixed curvature ratios, single-plane sections and the five-dimensional eigenvalue difference agree symbolically.')


def check(d, prime):
    n = d//2
    point = (2, 5, 9, 13)[:n]
    values = curvature_jets(d, point, 1, prime)
    weyl = values[()]
    squared = np.einsum('acde,bcde->ab', weyl, weyl) % prime
    diagonal = np.diag(squared)
    assert np.array_equal(squared, np.diag(diagonal))
    assert np.array_equal(diagonal[:n], diagonal[n:2*n])
    assert len(set(diagonal)) == n+d % 2

    pairs = np.array(list(combinations(range(d), 2)))
    slots = np.triu_indices(len(pairs))
    a, b = pairs[slots[0]].T
    c, e = pairs[slots[1]].T
    rows = frame_orbit(weyl, prime)
    def rank(items):
        return nmod_mat(np.array(items)[:, a, b, c, e].tolist(), prime).rank()
    assert rank(rows) == comb(d, 2)-n
    assert rank(rows+[values[(i,)] for i in range(n)]) == comb(d, 2)
    w = (d+2)*(d+1)*d*(d-3)//12
    print(f'D={d}, prime {prime}: frame orbit {len(rows)-n}, transverse rank {n}, '
          f'curvature quotient {w-len(rows)}, Killing jet kernels {d} and {d-n}.')


if __name__ == '__main__':
    symbolic_identities()
    for p in (1009, 1013):
        for dimension in range(5, 10):
            check(dimension, p)
