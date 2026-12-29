"""Rigorous arithmetic for the computer-assisted existence proof (section 5″ of solution.md).

A TM represents the set of functions   c0(sigma,p) + sum_i ci(sigma,p) xi_i + g,   |g|<=e,   on 0<=sigma<=1, |p|<=1, |xi_i|<=1 (i=1,2,3).
The polynomials have exact dyadic coefficients n/2^SB; they are stored as integers in python-flint polynomials (Kronecker packing sigma^n p^m -> Z^(n W+m)).
Every truncation and every rounding is bounded in the l1 norm of the coefficients and added to e; bounds are upper ends of arb balls."""
import os
import numpy as np
from flint import arb, fmpz, fmpz_poly, ctx
SB = int(os.environ.get('CAP_SB', 200)); ctx.prec = SB+20
ONE = fmpz(1) << SB; ULP = arb(1)/arb(ONE); Z0 = arb(0); ZP = fmpz_poly([0]); F0 = fmpz(0)
class Dom: N = 40; d = 15; W = 31; N1 = 20; d1 = 8     # degrees in (sigma,p) kept in c0 and in c1..c3
def set_degrees(N, d, N1, d1): Dom.N, Dom.d, Dom.W, Dom.N1, Dom.d1 = N, d, 2*d+1, N1, d1
def up(x): return x.abs_upper()
def sc(n): return (arb(n)*ULP).abs_upper()             # integer (sum of |coefficients|) -> upper bound of the sum
def l1(p): return sc(sum(map(abs, p.coeffs()), F0))
def toint(x):
    """a multiple of 2^-SB next to x, as an integer (exact if x is such a multiple); x: int, float, long double or arb (midpoint)"""
    if isinstance(x, arb): man, ex = x.mid().man_exp(); man = int(man); ex = int(ex)
    elif isinstance(x, (int, fmpz)): return fmpz(x) << SB
    else: m, e = np.frexp(np.longdouble(x)); man = int(np.ldexp(m, 64)); ex = int(e)-64
    k = ex+SB; return fmpz(man) << k if k >= 0 else (fmpz(man)+(fmpz(1) << (-k-1))) >> (-k)
def scalar(x):
    """(integer X, error) with |x-X/2^SB| <= error for a real number given as int, float or ball"""
    a = x if isinstance(x, arb) else arb(x); X = toint(a); return X, up(a-arb(X)*ULP)
class TM:
    __slots__ = ('c', 'e', '_n', '_r')
    def __init__(s, c, e=Z0): s.c = c; s.e = e; s._n = s._r = None
    def norms(s):
        if s._n is None: s._n = [None if p is None else l1(p) for p in s.c]
        return s._n
    def sup(s): return up(sum((n for n in s.norms() if n is not None), Z0)+s.e)
    def __add__(s, o):
        if isinstance(o, TM): return TM([a if b is None else (b if a is None else a+b) for a, b in zip(s.c, o.c)], up(s.e+o.e))
        X, err = scalar(o); return TM([(ZP if s.c[0] is None else s.c[0])+fmpz_poly([X])]+s.c[1:], up(s.e+err))
    __radd__ = __add__
    def __neg__(s): return TM([None if a is None else -a for a in s.c], s.e)
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def scale(s, x):
        X, err = scalar(x); r = []; e = s.e*up(arb(x))+err*s.sup()
        for a in s.c:
            if a is None: r.append(None)
            else: b = (a*X)//ONE; r.append(b); e = e+ULP*(a.length()+1)          # floor division: error < 1 ulp per coefficient
        return TM(r, up(e))
    def __mul__(s, o):
        if not isinstance(o, TM): return s.scale(o)
        A, B = s.c, o.c; na, nb = s.norms(), o.norms(); r = [None]*4; e = Z0
        for i in range(4):
            t = None
            if i == 0:
                if A[0] is not None and B[0] is not None: t = A[0]*B[0]
            else:
                if A[0] is not None and B[i] is not None: t = A[0]*B[i]
                if A[i] is not None and B[0] is not None: t = A[i]*B[0] if t is None else t+A[i]*B[0]
            if t is not None: r[i], x = cut(t//ONE, i > 0); e = e+x+ULP*(t.length()+1)
        sa = sum((n for n in na[1:] if n is not None), Z0); sb = sum((n for n in nb[1:] if n is not None), Z0)      # products of two xi-parts go into the remainder
        return TM(r, up(e+sa*sb+s.sup()*o.e+o.sup()*s.e+s.e*o.e))
    __rmul__ = __mul__
def cut(p, lin):
    """drop the terms beyond the kept degrees; returns (polynomial, bound of the dropped part)"""
    W = Dom.W; N, d = (Dom.N1, Dom.d1) if lin else (Dom.N, Dom.d); c = p.coeffs(); L = (N+1)*W; lost = sum(map(abs, c[L:]), F0); k = []; pad = [F0]*(W-d-1)
    for n0 in range(0, min(L, len(c)), W): k += c[n0:n0+d+1]; k += pad if n0+W <= len(c) else [F0]*max(0, min(len(c), n0+W)-n0-d-1); lost += sum(map(abs, c[n0+d+1:n0+W]), F0)
    return fmpz_poly(k), sc(lost)
def poly(C, lin=False):
    """packed polynomial from a table C[n][m] of approximate coefficients; the rounded dyadic numbers DEFINE the candidate"""
    W = Dom.W; N, d = (Dom.N1, Dom.d1) if lin else (Dom.N, Dom.d); n1 = min(N+1, C.shape[0]); m1 = min(d+1, C.shape[1]); L = [F0]*(n1*W)
    for n in range(n1):
        for m in range(m1): L[n*W+m] = toint(C[n, m])
    return fmpz_poly(L)
def cand(comp): return TM([None if c is None else poly(c, i > 0) for i, c in enumerate(comp)])
def exact(x): X = toint(x); assert arb(X)*ULP == arb(x), "not dyadic"; return X
def var_sigma(c0, c1): return TM([fmpz_poly([exact(c0)]+[F0]*(Dom.W-1)+[exact(c1)]), None, None, None])      # c0+c1 sigma
def var_p(c0, c1): return TM([fmpz_poly([exact(c0), exact(c1)]), None, None, None])                          # c0+c1 p
def dsig(v): W = Dom.W; f = lambda p: None if p is None else (fmpz_poly([x*(k//W+1) for k, x in enumerate(p.coeffs()[W:])]) if p.length() > W else ZP); assert v.e == 0; return TM([f(p) for p in v.c])
def times_sigma(v): Z = fmpz_poly([F0]*Dom.W+[fmpz(1)]); return TM([None if p is None else p*Z for p in v.c], v.e)
def at0(v): return TM([None if p is None else fmpz_poly(p.coeffs()[:Dom.W]) for p in v.c], v.e)               # sigma=0
def at1(v):                                                                                                    # sigma=1
    W = Dom.W
    def f(p): c = p.coeffs(); return fmpz_poly([sum(c[m::W], F0) for m in range(W)])
    return TM([None if p is None else f(p) for p in v.c], v.e)
def iszero(v): return v.e == 0 and all(p is None or p == ZP for p in v.c)
def rng(v, tube, m=0, M=1):
    """ball containing v+[-tube,tube] for sigma in [m/M,(m+1)/M] and all p, xi"""
    if v._r is None: c = v.c[0].coeffs(); W = Dom.W; v._r = [arb(c[i])*ULP+arb(0, sc(sum(map(abs, c[i+1:i+W]), F0))) for i in range(0, len(c), W)], up(sum((x for x in v.norms()[1:] if x is not None), Z0)+v.e)
    b, g = v._r; sg = arb((2*m+1)/(2*M), 1/(2*M)); r = Z0
    for x in reversed(b): r = r*sg+x
    return r+arb(0, up(g+tube))
def ball(x):
    """ball containing the values of a TM that does not depend on sigma"""
    c = x.c[0].coeffs(); r = sum(map(abs, c[1:]), F0); return arb(c[0])*ULP+arb(0, up(sc(r)+sum((n for n in x.norms()[1:] if n is not None), Z0)+x.e))
class Dual:
    """ball enclosure of a value and of its gradient (automatic differentiation)"""
    __slots__ = ('v', 'g')
    def __init__(s, v, g): s.v = v; s.g = g
    def __add__(s, o): return Dual(s.v+o.v, [a+b for a, b in zip(s.g, o.g)]) if isinstance(o, Dual) else Dual(s.v+o, s.g)
    __radd__ = __add__
    def __neg__(s): return Dual(-s.v, [-a for a in s.g])
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o): return Dual(s.v*o.v, [a*o.v+s.v*b for a, b in zip(s.g, o.g)]) if isinstance(o, Dual) else Dual(s.v*o, [a*o for a in s.g])
    __rmul__ = __mul__
if __name__ == "__main__":
    # self-test: products and sums of random TMs against exact rational evaluation at random points and at corners
    import random
    random.seed(1); set_degrees(8, 5, 5, 3); bad = 0; worst = 0.0
    def rnd():
        f = lambda N, d: np.array([[random.uniform(-1, 1)*2.0**(-(n+m)) for m in range(d+1)] for n in range(N+1)], np.longdouble); return cand([f(8, 5)]+[f(5, 3)*1e-3 for _ in range(3)])
    def ev(v, s, p, xi):
        W = Dom.W; r = arb(0)
        for i, c in enumerate(v.c):
            t = sum((arb(x)*ULP*s**(k//W)*p**(k % W) for k, x in enumerate(c.coeffs())), arb(0)); r += t*(1 if i == 0 else xi[i-1])
        return r
    for k in range(200):
        a, b, c = rnd(), rnd(), rnd(); f = (a*b+c.scale(.3))*a-b; corner = k % 2; s = arb(random.choice([0, 1]) if corner else random.random()); p = arb(random.choice([-1, 1]) if corner else random.uniform(-1, 1)); xi = [arb(random.choice([-1, 1]) if corner else random.uniform(-1, 1)) for _ in range(3)]
        A, B, C = [ev(x, s, p, xi) for x in (a, b, c)]; ex = (A*B+C*arb(.3))*A-B; err = abs(ex-ev(TM(f.c), s, p, xi)); ratio = float((err/f.e).upper()); worst = max(worst, ratio); bad += ratio > 1
    print("200 random expressions: violations %d, largest error/bound %.2f" % (bad, worst))
