"""Midpoint-radius enclosures for the finite black-ring certificate.

The numerical kernels only add, multiply, divide and contract real arrays.
U is more than eight unit roundoffs on the required extended-precision format.
"""
import numpy as np


LD = np.longdouble
U = LD(2)**-60
GUARD = 1 + 8*U
TINY = LD("1e-290")
assert np.finfo(LD).nmant >= 63


class Ball:
    __array_priority__ = 1000

    def __init__(self, mid, rad=0):
        self.mid, self.rad = np.broadcast_arrays(np.asarray(mid, dtype=LD), np.asarray(rad, dtype=LD))

    @staticmethod
    def op(mid, rad):
        return Ball(mid, (rad + U*np.abs(mid) + TINY)*GUARD)

    @staticmethod
    def as_ball(value):
        if isinstance(value, Ball):
            return value
        if isinstance(value, float) and value.as_integer_ratio()[1] > 2**16:
            # Covers any non-dyadic mathematical constant rounded by a generated expression.
            return Ball(value, abs(value)*2.**-51)
        return Ball(value)

    @staticmethod
    def zeros(shape):
        return Ball(np.zeros(shape, dtype=LD), np.zeros(shape, dtype=LD))

    def __add__(self, other):
        other = self.as_ball(other)
        return self.op(self.mid+other.mid, self.rad+other.rad)

    __radd__ = __add__

    def __neg__(self):
        return Ball(-self.mid, self.rad)

    def __sub__(self, other):
        return self + (-self.as_ball(other))

    def __rsub__(self, other):
        return self.as_ball(other) + (-self)

    def __mul__(self, other):
        other = self.as_ball(other)
        radius = np.abs(self.mid)*other.rad + self.rad*(np.abs(other.mid)+other.rad)
        return self.op(self.mid*other.mid, radius)

    __rmul__ = __mul__

    def reciprocal(self):
        absolute = np.abs(self.mid)
        assert np.all(absolute > 2*self.rad)
        mid = 1/self.mid
        return self.op(mid, np.abs(mid)*self.rad/(absolute-self.rad))

    def __truediv__(self, other):
        return self*self.as_ball(other).reciprocal()

    def __rtruediv__(self, other):
        return self.as_ball(other)*self.reciprocal()

    def sqrt(self):
        assert np.all(self.mid > self.rad)
        mid = np.sqrt(self.mid)
        return self.op(mid, self.rad/mid)

    def __pow__(self, exponent):
        n = int(round(2*exponent))
        assert n == 2*exponent
        if n < 0:
            return self.reciprocal()**(-exponent)
        if n % 2:
            return self.sqrt()**n
        power = n//2
        base, result = self, None
        while power:
            if power % 2:
                result = base if result is None else result*base
            power //= 2
            if power:
                base = base*base
        return result if result is not None else Ball(1)

    def __getitem__(self, index):
        return Ball(self.mid[index], self.rad[index])

    def __setitem__(self, index, value):
        other = self.as_ball(value)
        self.mid[index] = other.mid
        self.rad[index] = other.rad

    def transpose(self, *axes):
        return Ball(self.mid.transpose(*axes), self.rad.transpose(*axes))

    def abs_upper(self):
        return (np.abs(self.mid)+self.rad+TINY)*GUARD

    def abs_lower(self):
        return np.maximum(0, np.abs(self.mid)-self.rad-TINY)/GUARD


def sqrt(value):
    return Ball.as_ball(value).sqrt()


def contract(formula, a, b):
    # Each contraction in this certificate has at most 25 summands.
    a, b = Ball.as_ball(a), Ball.as_ball(b)
    aa, ab = np.abs(a.mid), np.abs(b.mid)
    dot = lambda x, y: np.einsum(formula, x, y, optimize=False)
    mid = dot(a.mid, b.mid)
    radius = dot(aa, b.rad) + dot(a.rad, ab+b.rad) + 64*U*dot(aa, ab)
    return Ball(mid, (radius+TINY)*(1+128*U))
