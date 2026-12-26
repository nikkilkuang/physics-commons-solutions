"""Truncated power series in three variables (s,x,y) and a Cauchy-Kovalevskaya
solver for the static Einstein equations with cosmological constant
      Hess u = u (Ric - Lam g),   Lap u = -Lam u .
Gauge: g = ds^2 + q_ab(s,x,y) dx^a dx^b, Cauchy data on s=0: u=1, u_s=0 and
(q,A) = induced metric and second fundamental form of a surface in the round
3-sphere of curvature Lam (these solve the constraints, see solution.md)."""
import numpy as np
from itertools import product

class Ser:
    N = 10
    _mask = None
    def __init__(self, c): self.c = c
    @classmethod
    def setup(cls, N):
        cls.N = N
        i, j, k = np.indices((N+1,)*3)
        cls._mask = (i+j+k <= N)
        cls._idx = [(a, b, c) for a in range(N+1) for b in range(N+1-a) for c in range(N+1-a-b)]
    @classmethod
    def const(cls, v):
        c = np.zeros((cls.N+1,)*3); c[0, 0, 0] = v; return cls(c)
    @classmethod
    def var(cls, i):
        c = np.zeros((cls.N+1,)*3); e = [0, 0, 0]; e[i] = 1; c[tuple(e)] = 1.; return cls(c)
    def __add__(s, o):
        if isinstance(o, Ser): return Ser(s.c+o.c)
        c = s.c.copy(); c[0, 0, 0] += o; return Ser(c)
    __radd__ = __add__
    def __neg__(s): return Ser(-s.c)
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, Ser): return Ser(s.c*o)
        N = Ser.N; r = np.zeros_like(s.c)
        for (a, b, c) in Ser._idx:
            v = s.c[a, b, c]
            if v != 0.0:
                r[a:, b:, c:] += v*o.c[:N+1-a, :N+1-b, :N+1-c]
        r[~Ser._mask] = 0.0
        return Ser(r)
    __rmul__ = __mul__
    def inv(s):
        a = s.c[0, 0, 0]; r = Ser.const(1/a); n = 1
        while n <= Ser.N:
            r = r*(2 - s*r); n *= 2
        return r
    def __truediv__(s, o):
        if isinstance(o, Ser): return s*o.inv()
        return Ser(s.c/o)
    def __rtruediv__(s, o): return s.inv()*o
    def sqrt(s):
        r = Ser.const(np.sqrt(s.c[0, 0, 0])); n = 1
        while n <= Ser.N:
            r = (r + s/r)*0.5; n *= 2
        return r
    def d(s, i):
        N = Ser.N; r = np.zeros_like(s.c); k = np.arange(1, N+1)
        if i == 0: r[:N] = s.c[1:]*k[:, None, None]
        if i == 1: r[:, :N] = s.c[:, 1:]*k[None, :, None]
        if i == 2: r[:, :, :N] = s.c[:, :, 1:]*k[None, None, :]
        return Ser(r)
    def ints(s):
        N = Ser.N; r = np.zeros_like(s.c); k = np.arange(1, N+1)
        r[1:] = s.c[:N]/k[:, None, None]; r[~Ser._mask] = 0.0
        return Ser(r)
    def __call__(s, p):
        N = Ser.N
        a = p[0]**np.arange(N+1); b = p[1]**np.arange(N+1); c = p[2]**np.arange(N+1)
        return np.einsum('ijk,i,j,k', s.c, a, b, c)

def sphere_surface_data(f, Lam):
    """(q,A) of the surface x,y -> normalized (x,y,f,1)/sqrt(Lam) in S^3(Lam)."""
    X = [Ser.var(1), Ser.var(2), f, Ser.const(1.)]
    n2 = sum((c*c for c in X), Ser.const(0.)); ni = 1/(n2.sqrt())
    P = [c*ni for c in X]                                # unit S^3
    P1 = [c.d(1) for c in P]; P2 = [c.d(2) for c in P]
    # unit normal in R^4 orthogonal to P,P1,P2 : generalized cross product
    M = [P, P1, P2]; nu = []
    for i in range(4):
        idx = [j for j in range(4) if j != i]
        a, b, c = [[row[j] for j in idx] for row in M]
        det = a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
        nu.append(det*((-1)**i))
    nn = 1/(sum((c*c for c in nu), Ser.const(0.)).sqrt()); nu = [c*nn for c in nu]
    dot = lambda a, b: sum((s*t for s, t in zip(a, b)), Ser.const(0.))
    q = [[dot(P1, P1), dot(P1, P2)], [dot(P1, P2), dot(P2, P2)]]
    d = [[dot([c.d(1) for c in P1], nu), dot([c.d(2) for c in P1], nu)],
         [dot([c.d(2) for c in P1], nu), dot([c.d(2) for c in P2], nu)]]
    # scale to curvature Lam: lengths /sqrt(Lam); A_ab = -<X_ab,nu> scales like length
    L = 1/np.sqrt(Lam)
    q = [[q[i][j]*(L*L) for j in range(2)] for i in range(2)]
    A = [[d[i][j]*(-L) for j in range(2)] for i in range(2)]
    return q, A

def inv2(q):
    det = q[0][0]*q[1][1]-q[0][1]*q[1][0]; di = 1/det
    return [[q[1][1]*di, -q[0][1]*di], [-q[1][0]*di, q[0][0]*di]]

def christ(q, qi, dd):
    n = len(q)
    G = [[[None]*n for _ in range(n)] for _ in range(n)]
    for c in range(n):
        for a in range(n):
            for b in range(n):
                t = Ser.const(0.)
                for e in range(n):
                    t = t + qi[c][e]*(dd(q[e][a], b)+dd(q[e][b], a)-dd(q[a][b], e))
                G[c][a][b] = t*0.5
    return G

def gauss_curv(q, qi, G, dd):
    # K = R_{1212}/det with R^a_{bcd}
    def riem(a, b, c, d):
        t = dd(G[a][b][d], c)-dd(G[a][b][c], d)
        for e in range(2):
            t = t + G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c]
        return t
    # Ric_bd = R^a_{b a d}
    Ric = [[sum((riem(a, b, a, d) for a in range(2)), Ser.const(0.)) for d in range(2)] for b in range(2)]
    R = sum((qi[i][j]*Ric[i][j] for i in range(2) for j in range(2)), Ser.const(0.))
    return R*0.5

def evolve(q0, A0, Lam, verbose=False):
    dd = lambda f, a: f.d(a+1)
    q = [[q0[i][j] for j in range(2)] for i in range(2)]
    A = [[A0[i][j] for j in range(2)] for i in range(2)]
    u = Ser.const(1.); p = Ser.const(0.)
    for it in range(Ser.N+1):
        qi = inv2(q); G = christ(q, qi, dd); K = gauss_curv(q, qi, G, dd)
        ui = 1/u
        H = sum((qi[i][j]*A[i][j] for i in range(2) for j in range(2)), Ser.const(0.))
        Hu = [[dd(dd(u, a), b)-sum((G[c][a][b]*dd(u, c) for c in range(2)), Ser.const(0.)) for b in range(2)] for a in range(2)]
        lap = sum((qi[i][j]*Hu[i][j] for i in range(2) for j in range(2)), Ser.const(0.))
        newA = [[None]*2 for _ in range(2)]
        for a in range(2):
            for b in range(2):
                A2 = sum((A[a][c]*qi[c][d]*A[d][b] for c in range(2) for d in range(2)), Ser.const(0.))
                rhs = (K-Lam)*q[a][b] + 2*A2 - H*A[a][b] - ui*(Hu[a][b]+A[a][b]*p)
                newA[a][b] = A0[a][b] + rhs.ints()
        newq = [[q0[a][b] + (2*A[a][b]).ints() for b in range(2)] for a in range(2)]
        newp = (-1*(Lam*u + H*p + lap)).ints()
        newu = 1 + p.ints()
        ch = max(np.abs(newu.c-u.c).max(), max(np.abs(newq[a][b].c-q[a][b].c).max() for a in range(2) for b in range(2)),
                 max(np.abs(newA[a][b].c-A[a][b].c).max() for a in range(2) for b in range(2)))
        q, A, u, p = newq, newA, newu, newp
        if verbose: print(it, ch)
        if ch == 0: break
    g = [[Ser.const(1.), Ser.const(0.), Ser.const(0.)],
         [Ser.const(0.), q[0][0], q[0][1]],
         [Ser.const(0.), q[1][0], q[1][1]]]
    return g, u
