"""High-precision refinement of the candidate values (scalar complex ball arithmetic, midpoints only; nothing here needs to be trusted)."""
from flint import arb, acb, ctx
from operator import mul
from cap_sys import *
class Tape:
    def __init__(s, N): s.N = N; s.ops = []
    def new(s): return Nd(s, [acb(0)]*(s.N+1))
class Nd:
    __slots__ = ('t', 'c')
    def __init__(s, t, c): s.t = t; s.c = c
    def _b(s, o, f): r = s.t.new(); s.t.ops.append((f, r.c, s.c, o)); return r
    def __add__(s, o): return s._b(o.c, _add) if isinstance(o, Nd) else s._b(o, _addc)
    __radd__ = __add__
    def __neg__(s): return s._b(-1, _sc)
    def __sub__(s, o): return s._b(o.c, _sub) if isinstance(o, Nd) else s._b(-o, _addc)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o): return s._b(o.c, _mul) if isinstance(o, Nd) else s._b(o, _sc)
    __rmul__ = __mul__
def _add(n, r, a, b): r[n] = a[n]+b[n]
def _sub(n, r, a, b): r[n] = a[n]-b[n]
def _addc(n, r, a, b): r[n] = a[n]+b if n == 0 else a[n]
def _sc(n, r, a, b): r[n] = a[n]*b
def _mul(n, r, a, b): r[n] = sum(map(mul, a[:n+1], b[n::-1]), acb(0))
mid = lambda z: acb(z.real.mid(), z.imag.mid())
def step(v0, y0, h, q, N, rhs=rhsC, consts=()):
    T = Tape(N); y = T.new(); y.c[0] = acb(y0); y.c[1] = acb(-h); v = [T.new() for _ in v0]
    for x, z in zip(v, v0): x.c[0] = z
    cs = [T.new() for _ in consts]
    for x, z in zip(cs, consts): x.c[0] = z
    g = rhs(y, v, q, *cs)
    for n in range(N):
        for f, r, a, b in T.ops: f(n, r, a, b)
        for x, z in zip(v, g): x.c[n+1] = mid(z.c[n]*(-h)/(n+1))
    return [x.c for x in v]
def axis(X, q, N):
    """series in t; coefficients K1.. need rhs at the same order: two sweeps per order"""
    T = Tape(N+1); t = T.new(); t.c[1] = acb(1); v = [T.new() for _ in range(11)]; v[9].c[0] = X[0]; v[6].c[0] = X[1]; v[8].c[0] = X[2]; v[10].c[0] = X[0]; S = rhsA(t, v, q)
    for n in range(N+1):
        for sweep in range(2):
            for f, r, a, b in T.ops: f(n, r, a, b)
            for i in range(6): v[i].c[n] = mid(S[i].c[n]/(2*n+LAM[i]))
        for f, r, a, b in T.ops: f(n, r, a, b)
        for i in range(6, 11): v[i].c[n+1] = mid(S[i].c[n]/(2*(n+1)))
    return [x.c[:N+1] for x in v]
def run(X, q, s0, grid, NA, NC):
    """X: three acb; grid: exact y values (floats). returns axis series, list of step series, final state"""
    t0 = s0*s0; A = axis(X, q, NA); vA = []
    for c in A:
        r = acb(0)
        for x in reversed(c): r = r*t0+x
        vA.append(r)
    v = [mid(z) for z in A_to_C(s0, t0, vA)]; parts = []
    for a, b in zip(grid[:-1], grid[1:]): c = step(v, arb(a), arb(a)-arb(b), q, NC); parts.append(c); v = [mid(sum(x, acb(0))) for x in c]
    return A, parts, v
