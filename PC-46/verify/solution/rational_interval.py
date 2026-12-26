"""Outward-rounded intervals with dyadic rational endpoints."""

# Intervals store integer multiples of 2^-48. All endpoints are rounded out.
UNIT = 1 << 48


class Interval:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    @classmethod
    def rational(cls, numerator, denominator=1):
        assert denominator > 0
        return cls(UNIT * numerator // denominator, -(-UNIT * numerator // denominator))

    def __add__(self, other):
        if isinstance(other, int):
            other = Interval.rational(other)
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            other = Interval.rational(other)
        if not isinstance(other, Interval):
            return NotImplemented
        endpoints = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(endpoints) // UNIT, -(-max(endpoints) // UNIT))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, int):
            other = Interval.rational(other)
        if not isinstance(other, Interval):
            return NotImplemented
        assert other.lo > 0
        return self * Interval(UNIT**2 // other.hi, -(-UNIT**2 // other.lo))

    def __rtruediv__(self, other):
        if isinstance(other, int):
            return Interval.rational(other) / self
        return NotImplemented

    def halves(self):
        mid = (self.lo + self.hi) // 2
        assert self.lo < mid < self.hi
        return Interval(self.lo, mid), Interval(mid, self.hi)
