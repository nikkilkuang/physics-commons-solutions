"""Small helpers for rigorous ball arithmetic.  Every decision in the proofs goes through these.
An arb comparison a<b is True only if it holds for all members of the balls; with nan it is False."""
import os
from flint import arb, arb_mat, fmpq, ctx
import numpy as np

def set_prec(default):
    """working precision in bits; the environment variable SC_PREC replaces the default (stability test)"""
    ctx.prec = int(os.environ.get('SC_PREC', default))

UNIT = arb(0, 1)                 # the ball [-1,1]
ZERO1 = arb(0.5, 0.5)            # the ball [0,1]
assert UNIT.contains(1) and UNIT.contains(-1) and ZERO1.contains(0) and ZERO1.contains(1)

class NotFinite(ArithmeticError):
    """an enclosure is nan or infinite: nothing is known, the box must be divided"""
def lo(x):
    """an exact number <= x"""
    y = x.lower()
    if not y.is_finite(): raise NotFinite
    return y
def up(x):
    y = x.upper()
    if not y.is_finite(): raise NotFinite
    return y
def mag(x):
    """an exact number >= |x|  (>=0)"""
    y = arb(x).abs_upper()
    if not y.is_finite(): raise NotFinite
    return y
def sym(r):
    """the ball [-r,r], r>=0 (r arb; its upper bound is used)"""
    return UNIT*up(r)
def sq(x):
    """x^2, tight, never negative.  (python-flint: x**2 is nan when the midpoint of x is exactly 0.)"""
    h = x.abs_upper(); l = x.abs_lower()
    return (l*l).union(h*h)
def hull(a, b):
    """a ball that contains the balls a and b"""
    return a.union(b)
def interval(a, b):
    """a ball that contains [a,b]"""
    return arb(a).union(arb(b))
def amax(a, b):
    """exact arbs only"""
    assert a.is_exact() and b.is_exact()
    return a if a >= b else b
def amin(a, b):
    assert a.is_exact() and b.is_exact()
    return a if a <= b else b

class Ext:
    """running rigorous minimum of lower bounds and maximum of upper bounds"""
    def __init__(self):
        self.lo = None; self.hi = None
    def add_lo(self, x):
        y = lo(x); self.lo = y if self.lo is None else amin(self.lo, y)
    def add_hi(self, x):
        y = up(x); self.hi = y if self.hi is None else amax(self.hi, y)
    def add(self, x):
        self.add_lo(x); self.add_hi(x)

def dec_lo(x, d):
    """decimal string with d digits after the point, <= every member of x"""
    v = lo((lo(x)*10**d)).floor().unique_fmpz()
    assert arb(fmpq(int(v), 10**d)) <= lo(x) or arb(fmpq(int(v), 10**d)).overlaps(lo(x))
    v = int(v)
    s = '-' if v < 0 else ''
    v = abs(v)
    return '%s%d.%0*d' % (s, v//10**d, d, v % 10**d)
def dec_hi(x, d):
    """decimal string >= every member of x"""
    s = dec_lo(-arb(x), d)
    return s[1:] if s.startswith('-') else ('-'+s if s.strip('0.') else s)

def posdef(A, n=None):
    """True only if every symmetric matrix whose lower triangle lies in the ball matrix A is
    positive definite: all pivots of the LDL^T elimination are certainly > 0."""
    if isinstance(A, arb_mat):
        n = A.nrows(); A = A.tolist()
    else:
        A = [list(r) for r in A]; n = len(A)
    for k in range(n):
        p = A[k][k]
        if not (p > 0):
            return False
        ip = 1/p
        col = [A[i][k] for i in range(k+1, n)]
        for i in range(k+1, n):
            f = col[i-k-1]*ip
            Ai = A[i]
            for j in range(k+1, i+1):
                Ai[j] = Ai[j]-f*col[j-k-1]
    return True

def npmid(A):
    n, m = A.nrows(), A.ncols()
    return np.array([[float(A[i, j].mid()) for j in range(m)] for i in range(n)])

def fl2mat(Q):
    """numpy float matrix -> exact arb matrix"""
    return arb_mat(Q.shape[0], Q.shape[1], [arb(float(v)) for v in Q.ravel()])

def symmetrize(A):
    return (A+A.transpose())*arb(0.5)

def identity(n, c=1):
    return arb_mat(n, n, [arb(c) if i == j else arb(0) for i in range(n) for j in range(n)])

def absmat(A):
    return arb_mat(A.nrows(), A.ncols(), [mag(v) for v in A.entries()])
def ballmat(A):
    """matrix with entries [-|a|,|a|]"""
    return arb_mat(A.nrows(), A.ncols(), [UNIT*mag(v) for v in A.entries()])
