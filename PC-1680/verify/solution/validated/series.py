"""Truncated real power series on the closed unit polydisk, with an l1 error.

The variables are a small shape parameter and two meridional coordinates.
The stored polynomial has exactly the indicated floating-point coefficients.
The radius bounds the sum of absolute Taylor coefficients of the remainder.
"""
from fractions import Fraction
from math import comb, factorial

import numpy as np
from scipy.signal import convolve2d


LD = np.longdouble
U = LD(2)**-62
PAD = 1 + LD(2)**-36
TINY = LD('1e-250')
CAP = (3, 19, 17)  # number of retained coefficients in each variable
assert np.finfo(LD).nmant >= 63


def up(value):
    return (value + TINY)*PAD


def magnitude(coeff):
    return up(np.sum(np.abs(coeff), dtype=LD))


def number(value):
    """Return a binary polynomial constant enclosing a specified rational."""
    if isinstance(value, Fraction):
        mid = LD(str(value.numerator))/LD(str(value.denominator))
        return Poly.from_array(np.array([[[mid]]]), up(8*U*abs(mid)))
    if isinstance(value, str):
        return number(Fraction(value))
    return Poly.from_array(np.array([[[LD(value)]]]), LD(0))


def coefficient_product(a, b):
    dims = tuple(i+j-1 for i,j in zip(a.shape,b.shape))
    if a.size == 1:
        return a.item()*b
    if b.size == 1:
        return a*b.item()
    out = np.zeros(dims, dtype=LD)
    for i in range(a.shape[0]):
        for j in range(b.shape[0]):
            out[i+j] += convolve2d(a[i], b[j])
    return out


def crop(a):
    return a[tuple(slice(0,n) for n in CAP)]


class Poly:
    def __init__(self, value=0):
        self.c, self.err = np.array([[[LD(value)]]]), LD(0)

    @classmethod
    def from_array(cls, c, err=0):
        obj = object.__new__(cls)
        obj.c, obj.err = c, LD(err)
        return obj

    @classmethod
    def variable(cls, axis):
        dims = [1,1,1]
        dims[axis] = 2
        arr = np.zeros(dims, dtype=LD)
        index = [0,0,0]
        index[axis] = 1
        arr[tuple(index)] = 1
        return cls.from_array(arr)

    def norm(self):
        return up(magnitude(self.c) + self.err)

    def __neg__(self):
        return Poly.from_array(-self.c, self.err)

    def __add__(self, other):
        other = other if isinstance(other, Poly) else number(other)
        c = np.zeros(tuple(map(max,zip(self.c.shape,other.c.shape))), dtype=LD)
        c[tuple(slice(n) for n in self.c.shape)] = self.c
        c[tuple(slice(n) for n in other.c.shape)] += other.c
        return Poly.from_array(c,up(self.err+other.err+2*U*magnitude(c)))

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else number(other)
        a, b = self.c, other.c
        full = coefficient_product(a,b)
        keep = crop(full)
        lost = LD(0)
        if keep.shape != full.shape:
            keep = keep.copy()
            crop(full)[:] = 0
            lost = magnitude(full)
        na, nb = magnitude(a), magnitude(b)
        # Each retained or discarded entry is a sum of at most min(a.size,b.size)
        # products. Summing the absolute forward-error inequalities over all
        # output entries costs that factor times the product of the l1 norms.
        arithmetic = (8*min(a.size,b.size)+16)*U*na*nb
        err = up(lost+self.err*(nb+other.err)+na*other.err+arithmetic)
        return Poly.from_array(keep,err)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n == 0:
            return number(1)
        if n < 0:
            return self.inverse()**(-n)
        result = self
        for _ in range(1,n):
            result = result*self
        return result

    def inverse(self):
        assert self.c[0,0,0] != 0
        # Newton iteration proposes a polynomial only. Its defect in the full
        # coefficient algebra certifies the reciprocal, including every tail.
        guess = np.array([[[1/self.c[0,0,0]]]],dtype=LD)
        if self.c.size > 1:
            for _ in range((sum(CAP)-2).bit_length()):
                d = -crop(coefficient_product(self.c,guess)).copy()
                d[0,0,0] += 2
                guess = crop(coefficient_product(guess,d)).copy()
        approximate = Poly.from_array(guess)
        residual = (1-self*approximate).norm()
        assert residual < LD('.8'), ('inverse residual',residual)
        return Poly.from_array(guess,up(magnitude(guess)*residual/(1-residual)))

    def __truediv__(self, other):
        other = other if isinstance(other, Poly) else number(other)
        return self*other.inverse()

    def __rtruediv__(self, other):
        return self.inverse()*other

    def sqrt(self):
        a = self.c[0,0,0]
        assert a > 0
        small = self/number(a)-1
        r = small.norm()
        assert r < LD('.01')
        # |binom(1/2,j)| <= 1. All square roots in the PS input depend only on shape.
        partial = 1+small/2-small**2/8+small**3/16
        root = np.sqrt(a)
        root_ball = Poly.from_array(np.array([[[root]]]),up(4*U*root))
        value = root_ball*partial
        return Poly.from_array(value.c,up(value.err+root_ball.norm()*r**4/(1-r)))

    def derivative_on_smaller_box(self, orders, physical_radii, ratio):
        """Differentiate in physical z, then restrict the two complex disks."""
        c = self.c.copy()
        multiplier = number(1)
        error_factor = number(1)
        for axis,(n,radius) in enumerate(zip(orders,physical_radii),start=1):
            size = c.shape[axis]
            if n:
                if size <= n:
                    c = np.zeros((1,1,1),dtype=LD)
                    break
                c = np.take(c,range(n,size),axis=axis)
                indices = np.array([comb(k,n)*factorial(n) for k in range(n,size)],dtype=LD)
                dims = [1,1,1]
                dims[axis] = size-n
                c *= indices.reshape(dims)
            multiplier = multiplier*number(1/radius**n)
        for axis in (1,2):
            powers = np.ones(c.shape[axis],dtype=LD)
            dims = [1,1,1]
            dims[axis] = len(powers)
            q = LD(ratio.numerator)/LD(ratio.denominator)
            for index in range(1,len(powers)):
                powers[index] = powers[index-1]*q
            c *= powers.reshape(dims)
        for n,radius in zip(orders,physical_radii):
            error_factor *= number(Fraction(factorial(n),1)/(radius*(1-ratio))**n)
        # binom(k,n) q^(k-n) (1-q)^n <= 1 bounds differentiated l1 tails.
        value = Poly.from_array(c,up(512*U*magnitude(c)))*multiplier
        return Poly.from_array(value.c,up(value.err+self.err*error_factor.norm()))

    def dense(self):
        c = np.zeros(CAP,dtype=LD)
        c[tuple(slice(n) for n in self.c.shape)] = self.c
        return c
