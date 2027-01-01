"""Truncated multivariate Taylor arithmetic ("jets"), vectorised over base points.

A Jet stores the Taylor coefficients c[m, point] of a function at every base point, for all monomials
of total degree <= N in nv variables (nv = 1 or 3).  All operations are exact up to rounding, so first
and second derivatives of the metric are obtained without any finite differencing.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import itertools, math
import numpy as np

_tab = {}

def table(nv, N):
    """monomials (sorted by degree), sizes, product table, derivative tables."""
    if (nv, N) in _tab:
        return _tab[nv, N]
    mons = []
    for d in range(N + 1):
        mons += sorted(m for m in itertools.product(range(d + 1), repeat=nv) if sum(m) == d)
    idx = {m: i for i, m in enumerate(mons)}
    tri = sorted((idx[tuple(a + b for a, b in zip(m, k))], idx[m], idx[k])
                 for m in mons for k in mons if sum(m) + sum(k) <= N)
    K = np.array([t[0] for t in tri]); I = np.array([t[1] for t in tri]); J = np.array([t[2] for t in tri])
    off = np.concatenate([[0], np.nonzero(np.diff(K))[0] + 1])
    der = []
    if N >= 1:
        low = [m for m in mons if sum(m) <= N - 1]
        for i in range(nv):
            up = [tuple(e + (1 if q == i else 0) for q, e in enumerate(m)) for m in low]
            der.append((np.array([idx[m] for m in up]), np.array([m[i] for m in up], float)))
    _tab[nv, N] = dict(mons=mons, idx=idx, M=len(mons), I=I, J=J, off=off, der=der)
    return _tab[nv, N]

class Jet:
    __slots__ = ("c", "N", "nv")
    __array_priority__ = 1000
    def __init__(self, c, N, nv):
        self.c, self.N, self.nv = c, N, nv
    # -- constructors
    @staticmethod
    def const(v, N, nv):
        v = np.asarray(v); c = np.zeros((table(nv, N)["M"],) + v.shape, v.dtype); c[0] = v
        return Jet(c, N, nv)
    @staticmethod
    def var(v, i, N, nv):
        J = Jet.const(v, N, nv)
        if N >= 1:
            J.c[table(nv, N)["idx"][tuple(1 if q == i else 0 for q in range(nv))]] = 1
        return J
    # -- helpers
    def trunc(self, n):
        return self if n == self.N else Jet(self.c[:table(self.nv, n)["M"]], n, self.nv)
    @property
    def v(self):
        return self.c[0]
    def d(self, i):
        up, fac = table(self.nv, self.N)["der"][i]
        return Jet(self.c[up] * fac.astype(self.c.dtype)[(slice(None),) + (None,) * (self.c.ndim - 1)], self.N - 1, self.nv)
    # -- ring operations
    def __add__(self, o):
        if isinstance(o, Jet):
            n = min(self.N, o.N); M = table(self.nv, n)["M"]
            return Jet(self.c[:M] + o.c[:M], n, self.nv)
        c = self.c.copy(); c[0] = c[0] + o
        return Jet(c, self.N, self.nv)
    __radd__ = __add__
    def __neg__(self):
        return Jet(-self.c, self.N, self.nv)
    def __sub__(self, o):
        return self + (-o)
    def __rsub__(self, o):
        return (-self) + o
    def __mul__(self, o):
        if isinstance(o, Jet):
            n = min(self.N, o.N); T = table(self.nv, n)
            return Jet(np.add.reduceat(self.c[T["I"]] * o.c[T["J"]], T["off"], axis=0), n, self.nv)
        return Jet(self.c * o, self.N, self.nv)
    __rmul__ = __mul__
    def __truediv__(self, o):
        if isinstance(o, Jet):
            return self * o.power(-1)
        return Jet(self.c / o, self.N, self.nv)
    def __rtruediv__(self, o):
        return self.power(-1) * o
    # -- composition with a function of one variable given by Taylor coefficients at self.v
    def of(self, tay):
        """tay: array (K+1, points), K >= N: Taylor coefficients of phi at self.v; returns phi(self)."""
        h = Jet(self.c.copy(), self.N, self.nv); h.c[0] = 0
        out = Jet.const(tay[self.N], self.N, self.nv)
        for k in range(self.N - 1, -1, -1):
            out = out * h + tay[k]
        return out
    def power(self, p):
        x = self.v; tay = []; co = 1.0
        for k in range(self.N + 1):
            tay.append(co * x ** (p - k)); co = co * (p - k) / (k + 1)
        return self.of(np.array(tay))
    def sqrt(self):
        x = self.v; r = np.sqrt(x); tay = [r]; co = 1.0
        for k in range(1, self.N + 1):
            co = co * (0.5 - (k - 1)) / k; tay.append(co * r / x ** k)
        return self.of(np.array(tay))
    def exp(self):
        e = np.exp(self.v)
        return self.of(np.array([e / math.factorial(k) for k in range(self.N + 1)]))

def compose3(F, maps):
    """F: Jet(nv=3) at base points q0; maps: three Jets whose constant terms are q0.  Returns F(maps(y))."""
    n = min(F.N, maps[0].N); T = table(3, n)
    pw = []
    for m in maps:
        h = Jet(m.trunc(n).c.copy(), n, 3); h.c[0] = 0
        p = [None, h]
        for _ in range(2, n + 1):
            p.append(p[-1] * h)
        pw.append(p)
    out = Jet.const(F.c[0], n, 3)
    for i, mon in enumerate(T["mons"]):
        if i == 0:
            continue
        t = None
        for q in range(3):
            if mon[q]:
                t = pw[q][mon[q]] if t is None else t * pw[q][mon[q]]
        out = out + t * F.c[i]
    return out

if __name__ == "__main__":      # self test against sympy
    import sympy as sp
    x, y, z = sp.symbols("x y z")
    e = sp.exp(sp.sin(x * 0) + x * y / (1 + z ** 2)) * sp.sqrt(x ** 2 + y ** 2 + z ** 2)
    p0 = (0.7, -0.4, 1.1); N = 4
    X = [Jet.var(np.array([p0[i]]), i, N, 3) for i in range(3)]
    J = (X[0] * X[1] / (1 + X[2] * X[2])).exp() * (X[0] * X[0] + X[1] * X[1] + X[2] * X[2]).sqrt()
    w = 0
    for i, m in enumerate(table(3, N)["mons"]):
        d = e
        for q, k in zip((x, y, z), m):
            for _ in range(k):
                d = sp.diff(d, q)
        val = float(d.subs(dict(zip((x, y, z), p0)))) / math.prod(math.factorial(k) for k in m)
        w = max(w, abs(val - J.c[i][0]))
    # composition F(maps)
    maps = [X[1] * X[2], X[0] + X[2], X[0] * X[0]]
    Y = [Jet.var(m.v, i, N, 3) for i, m in enumerate(maps)]
    F = (Y[0] * Y[1]).exp() / (2 + Y[2]); G = compose3(F, maps); H = (maps[0] * maps[1]).exp() / (2 + maps[2])
    print("jet self test: max coefficient error %.2e, composition %.2e" % (w, np.max(np.abs(G.c - H.c))))
