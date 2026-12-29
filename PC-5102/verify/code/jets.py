"""Truncated multivariate Taylor arithmetic ("jets"), vectorised over grid points.

A Jet of order n in d variables stores the Taylor coefficients c_alpha (|alpha|<=n) of a function
about a base point:  f(x0+e) = sum_alpha c_alpha e^alpha.   coefficient array: shape (ncoef,)+grid.
Works with float, complex and (object) mpmath entries, so that the same code is used for the
double-precision PDE coefficients and for the multi-precision identity checks.
"""

import itertools
import numpy as np


class JetSpace:
    def __init__(self, d, n):
        self.d, self.n = d, n
        self.alphas = [
            a
            for k in range(n + 1)
            for a in sorted((a for a in itertools.product(range(k + 1), repeat=d) if sum(a) == k), reverse=True)
        ]
        self.idx = {a: i for i, a in enumerate(self.alphas)}
        self.nc = len(self.alphas)
        self.deg = [sum(a) for a in self.alphas]
        self.mul = []  # list of (i,j,k): c_k += a_i b_j
        for i, a in enumerate(self.alphas):
            for j, b in enumerate(self.alphas):
                if self.deg[i] + self.deg[j] <= n:
                    self.mul.append((i, j, self.idx[tuple(x + y for x, y in zip(a, b))]))

    def const(self, c, like):
        out = np.zeros((self.nc,) + np.shape(like), dtype=np.result_type(np.asarray(like), np.asarray(c)))
        out[0] = c
        return Jet(self, out)

    def var(self, i, x0):
        """the i-th coordinate, expanded about x0"""
        x0 = np.asarray(x0)
        out = np.zeros((self.nc,) + x0.shape, dtype=x0.dtype)
        out[0] = x0
        e = [0] * self.d
        e[i] = 1
        if self.n >= 1:
            out[self.idx[tuple(e)]] = 1
        return Jet(self, out)


class Jet:
    __array_priority__ = 1000

    def __init__(self, S, c):
        self.S, self.c = S, c

    def _co(self, o):
        return o if isinstance(o, Jet) else None

    def __add__(self, o):
        if isinstance(o, Jet):
            return Jet(self.S, self.c + o.c)
        c = self.c.copy() if not np.iscomplexobj(o) or np.iscomplexobj(self.c) else self.c.astype(complex)
        c[0] = c[0] + o
        return Jet(self.S, c)

    __radd__ = __add__

    def __neg__(self):
        return Jet(self.S, -self.c)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Jet):
            return Jet(self.S, self.c * o)
        shape = np.broadcast(self.c, o.c).shape
        r = np.zeros(shape, dtype=np.result_type(self.c, o.c))
        for i, j, k in self.S.mul:
            r[k] = r[k] + self.c[i] * o.c[j]
        return Jet(self.S, r)

    __rmul__ = __mul__

    def compose(self, ders):
        """f(self), ders=[f,f',f''/2!,...] evaluated at the constant term (Taylor coefficients)"""
        e = Jet(self.S, self.c.copy())
        e.c[0] = e.c[0] * 0
        r = self.S.const(0, self.c[0]) + ders[self.S.n]
        for k in range(self.S.n - 1, -1, -1):
            r = r * e + ders[k]
        return r

    def inv(self):
        a = self.c[0]
        return self.compose(
            [
                (-1) ** k * a ** (-(k + 1)) if np.asarray(a).dtype == object else (-1.0) ** k / a ** (k + 1)
                for k in range(self.S.n + 1)
            ]
        )

    def __truediv__(self, o):
        return self * o.inv() if isinstance(o, Jet) else Jet(self.S, self.c / o)

    def __rtruediv__(self, o):
        return self.inv() * o

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        r = self.S.const(1, self.c[0])
        for _ in range(n):
            r = r * self
        return r

    def log(self, logf=np.log):
        a = self.c[0]
        return self.compose([logf(a)] + [(-1) ** (k + 1) / (k * a**k) for k in range(1, self.S.n + 1)])

    def diff(self, i):
        """partial derivative; the result is exact only through order n-1"""
        r = np.zeros_like(self.c)
        for k, a in enumerate(self.S.alphas):
            if a[i] > 0:
                b = list(a)
                b[i] -= 1
                r[self.S.idx[tuple(b)]] = r[self.S.idx[tuple(b)]] + self.c[k] * a[i]
        return Jet(self.S, r)

    @property
    def v(self):
        return self.c[0]
