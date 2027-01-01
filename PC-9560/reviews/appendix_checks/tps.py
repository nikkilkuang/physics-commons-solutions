"""Truncated power series in 3 variables (total degree <= N), exact rational coefficients where possible.
Used for pointwise identities; differentiation is exact."""
from fractions import Fraction as Fr
from itertools import product
import math
N = 4
MON = [m for m in product(range(N + 1), repeat=3) if sum(m) <= N]
class T:
    __slots__ = ('c',)
    def __init__(s, c=None): s.c = c or {}
    @staticmethod
    def const(a): return T({(0, 0, 0): a})
    def __add__(s, o):
        o = o if isinstance(o, T) else T.const(o); d = dict(s.c)
        for k, v in o.c.items(): d[k] = d.get(k, 0) + v
        return T(d)
    __radd__ = __add__
    def __neg__(s): return T({k: -v for k, v in s.c.items()})
    def __sub__(s, o): return s + (-o if isinstance(o, T) else -o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, T): return T({k: v * o for k, v in s.c.items()})
        d = {}
        for a, x in s.c.items():
            for b, y in o.c.items():
                if a[0] + b[0] + a[1] + b[1] + a[2] + b[2] <= N:
                    k = (a[0] + b[0], a[1] + b[1], a[2] + b[2]); d[k] = d.get(k, 0) + x * y
        return T(d)
    __rmul__ = __mul__
    def v(s): return s.c.get((0, 0, 0), 0)
    def fn(s, series):                       # series(v0) -> list of Taylor coefficients f^(k)(v0)/k!
        a = series(s.v()); u = s - s.v(); r = T.const(a[-1])
        for c in reversed(a[:-1]): r = r * u + c
        return r
    def inv(s): return s.fn(lambda v: [(-1) ** k / v ** (k + 1) if not isinstance(v, Fr) else Fr((-1) ** k) / v ** (k + 1) for k in range(N + 1)])
    def pow(s, p):
        def ser(v):
            v = float(v); c = 1.0; out = []
            for k in range(N + 1): out.append(c * v ** (p - k)); c = c * (p - k) / (k + 1)
            return out
        return s.fn(ser)
    def sqrt(s): return s.pow(0.5)
    def __truediv__(s, o): return s * (o.inv() if isinstance(o, T) else (1 / o if not isinstance(o, (int, Fr)) else Fr(1, 1) / o))
    def d(s, i):
        out = {}
        for k, v in s.c.items():
            if k[i]: m = list(k); m[i] -= 1; out[tuple(m)] = v * k[i]
        return T(out)
R3 = range(3)
def S(it):
    r = T()
    for t in it: r = r + t
    return r
def inv3(M):
    n = len(M)
    def mn(i, j):
        a = [p for p in R3 if p != i]; b = [p for p in R3 if p != j]
        return M[a[0]][b[0]] * M[a[1]][b[1]] - M[a[0]][b[1]] * M[a[1]][b[0]]
    C = [[mn(i, j) * (1 if (i + j) % 2 == 0 else -1) for j in R3] for i in R3]
    det = S(M[0][j] * C[0][j] for j in R3); di = det.inv()
    return [[C[j][i] * di for j in R3] for i in R3]
def chris(g):
    gi = inv3(g); dg = [[[g[a][b].d(c) for b in R3] for a in R3] for c in R3]
    low = [[[(dg[a][d][b] + dg[b][d][a] - dg[d][a][b]) * Fr(1, 2) for b in R3] for a in R3] for d in R3]
    return gi, [[[S(gi[c][d] * low[d][a][b] for d in R3) for b in R3] for a in R3] for c in R3]
def scal(g):
    gi, G = chris(g)
    Ric = [[S(G[c][a][b].d(c) - G[c][a][c].d(b) + S(G[c][c][d] * G[d][a][b] - G[c][b][d] * G[d][a][c] for d in R3) for c in R3) for b in R3] for a in R3]
    return S(gi[a][b] * Ric[a][b] for a in R3 for b in R3), gi, G
