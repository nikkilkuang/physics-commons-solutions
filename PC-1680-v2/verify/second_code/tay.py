"""Truncated multivariate Taylor arithmetic ("jets").

A Jet of a function f at a point p is the list of the numbers f_a = (1/a!) d^a f(p), where the
multi-index a runs through a finite downward closed index set (normally |a| <= d).  All operations
are the exact algebraic relations between derivatives at ONE point.  If the coefficients are arb
balls which contain the derivatives at every point p of a box, then the result contains the
derivatives of the result at every point of the box.  Nothing else is used.

The coefficient type is generic (arb, acb, numpy arrays, mpf, Fraction ...).
"""
import itertools
from math import comb

class Ring:
    _cache = {}
    def __new__(cls, n, d, extra=None):
        """indices of n variables with total degree <= d;  extra=e: one more (last) variable with degree <= e"""
        key = (n, d, extra)
        if key in cls._cache:
            return cls._cache[key]
        idx = [a for a in itertools.product(range(d+1), repeat=n) if sum(a) <= d]
        idx.sort(key=lambda a: (sum(a), tuple(-t for t in a)))
        if extra is not None:
            idx = [a+(s,) for s in range(extra+1) for a in idx]
        self = object.__new__(cls)
        self.n = n if extra is None else n+1
        self.nz, self.d, self.extra = n, d, extra
        self.idx = idx
        self.pos = {a: i for i, a in enumerate(idx)}
        self.nc = len(idx)
        self.pairs = []
        for a in idx:
            L = []
            for i, b in enumerate(idx):
                if all(s >= r for s, r in zip(a, b)):
                    c = tuple(s-r for s, r in zip(a, b))
                    L.append((i, self.pos[c]))
            self.pairs.append(L)
        self.pairs0 = [[(i, j) for (i, j) in L if i != 0 and j != 0] for L in self.pairs]
        cls._cache[key] = self
        return self

    def lower(self, i):
        """ring of the derivative with respect to variable i"""
        if self.extra is not None and i == self.n-1:
            raise ValueError('take coefficients of the extra variable with .part')
        return Ring(self.nz, self.d-1, self.extra)

    def const(self, c):
        z = c*0
        return Jet(self, [c]+[z]*(self.nc-1))

    def var(self, i, value, one=1):
        """the i-th variable (scaled: derivative `one`), with value `value` at the base point"""
        z = value*0
        c = [z]*self.nc
        c[0] = value
        a = [0]*self.n
        a[i] = 1
        if tuple(a) in self.pos:
            c[self.pos[tuple(a)]] = z+one
        return Jet(self, c)


class Jet:
    __slots__ = ('R', 'c')
    def __init__(self, R, c):
        self.R, self.c = R, c

    def __add__(self, o):
        if isinstance(o, Jet):
            assert self.R is o.R
            return Jet(self.R, [a+b for a, b in zip(self.c, o.c)])
        c = list(self.c); c[0] = c[0]+o
        return Jet(self.R, c)
    __radd__ = __add__
    def __neg__(self):
        return Jet(self.R, [-a for a in self.c])
    def __sub__(self, o):
        if isinstance(o, Jet):
            assert self.R is o.R
            return Jet(self.R, [a-b for a, b in zip(self.c, o.c)])
        c = list(self.c); c[0] = c[0]-o
        return Jet(self.R, c)
    def __rsub__(self, o):
        c = [-a for a in self.c]; c[0] = c[0]+o
        return Jet(self.R, c)

    def __mul__(self, o):
        if not isinstance(o, Jet):
            return Jet(self.R, [a*o for a in self.c])
        assert self.R is o.R
        a, b = self.c, o.c
        out = []
        for L in self.R.pairs:
            i, j = L[0]
            s = a[i]*b[j]
            for i, j in L[1:]:
                s = s + a[i]*b[j]
            out.append(s)
        return Jet(self.R, out)
    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 1
        r = self
        for _ in range(n-1):
            r = r*self
        return r

    def inv(self):
        """g=1/f from f*g=1"""
        a = self.c
        g0 = 1/a[0]
        g = [g0]
        for k in range(1, self.R.nc):
            s = a[k]*g0
            for i, j in self.R.pairs0[k]:
                s = s + a[i]*g[j]
            g.append(-s*g0)
        return Jet(self.R, g)

    def __truediv__(self, o):
        if isinstance(o, Jet):
            return self*o.inv()
        w = 1/o
        return Jet(self.R, [a*w for a in self.c])
    def __rtruediv__(self, o):
        return self.inv()*o

    def sqrt(self, sqrt=None):
        """g with g*g=f; `sqrt` is the scalar function"""
        a = self.c
        g0 = a[0].sqrt() if sqrt is None else sqrt(a[0])
        w = 1/(2*g0)
        g = [g0]
        for k in range(1, self.R.nc):
            s = a[k]
            for i, j in self.R.pairs0[k]:
                s = s - g[i]*g[j]
            g.append(s*w)
        return Jet(self.R, g)

    def diff(self, i):
        """Taylor coefficients of the partial derivative with respect to variable i (degree d-1)"""
        R1 = self.R.lower(i)
        out = []
        for a in R1.idx:
            b = list(a); b[i] += 1
            out.append(self.c[self.R.pos[tuple(b)]]*b[i])
        return Jet(R1, out)

    def trunc(self, d):
        if d == self.R.d:
            return self
        R1 = Ring(self.R.nz, d, self.R.extra)
        return Jet(R1, [self.c[self.R.pos[a]] for a in R1.idx])

    def part(self, s):
        """coefficient of (extra variable)^s, a jet in the other variables"""
        R1 = Ring(self.R.nz, self.R.d)
        return Jet(R1, [self.c[self.R.pos[a+(s,)]] for a in R1.idx])

    def dlog(self, i):
        """f_i/f as a jet of degree d-1"""
        return self.diff(i)*self.trunc(self.R.d-1).inv()


def recenter(center, top, h, UNIT, ZERO1):
    """Enclosures on the whole box |z_i-c_i| <= h_i of all Taylor coefficients of degree <= D.
    center: jet at the centre, degree D-1 (or higher; only degrees < D are used);
    top: jet on the whole box, degree D (only the coefficients of degree D are used).
    Taylor's theorem with Lagrange remainder for each derivative of order < D."""
    R = top.R; D = R.d; n = R.nz
    assert R.extra is None and center.R.d >= D-1 and center.R.extra is None
    src = [top.c[i] if sum(a) == D else center.c[center.R.pos[a]] for i, a in enumerate(R.idx)]
    pw = []
    for i in range(n):
        L = [None]
        p = h[i]
        for m in range(1, D+1):
            L.append(p*(UNIT if m % 2 else ZERO1))
            p = p*h[i]
        pw.append(L)
    out = []
    for a in R.idx:
        s = src[R.pos[a]]
        for b in R.idx:
            if sum(b) == 0 or sum(a)+sum(b) > D:
                continue
            c = tuple(x+y for x, y in zip(a, b))
            m = 1
            for x, y in zip(c, a):
                m *= comb(x, y)
            t = src[R.pos[c]]*m
            for i in range(n):
                if b[i]:
                    t = t*pw[i][b[i]]
            s = s+t
        out.append(s)
    return Jet(R, out)
