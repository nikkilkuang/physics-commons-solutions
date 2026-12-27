"""Vectorized version of jets.py: the coefficients are complex or real numpy arrays over a set of points."""
import numpy as np
EMAX, YMAX = 2, 2
MONO = [(i, j, k, l) for i in range(YMAX+1) for j in range(YMAX+1) for k in range(YMAX+1) for l in range(EMAX+1) if i+j+k <= YMAX]
IDX = {m: n for n, m in enumerate(MONO)}
TRIP = {}
for a, ma in enumerate(MONO):
    for b, mb in enumerate(MONO):
        mc = tuple(x+y for x, y in zip(ma, mb))
        if mc in IDX: TRIP.setdefault(IDX[mc], []).append((a, b))


class V:
    __slots__ = ("c",)
    def __init__(self, c): self.c = c                       # dict: monomial index -> array (missing = 0)
    def __add__(self, o):
        if not isinstance(o, V): o = V({0: o})
        d = dict(self.c)
        for k, v in o.c.items(): d[k] = d[k]+v if k in d else v
        return V(d)
    __radd__ = __add__
    def __neg__(self): return V({k: -v for k, v in self.c.items()})
    def __sub__(self, o): return self+(-o)
    def __rsub__(self, o): return (-self)+o
    def __mul__(self, o):
        if not isinstance(o, V): return V({k: v*o for k, v in self.c.items()})
        d = {}
        for t, prs in TRIP.items():
            s = None
            for a, b in prs:
                if a in self.c and b in o.c:
                    w = self.c[a]*o.c[b]; s = w if s is None else s+w
            if s is not None: d[t] = s
        return V(d)
    __rmul__ = __mul__
    def __pow__(self, p):
        x0 = self.c[0]; u = V({k: v for k, v in self.c.items() if k}); out = V({0: x0**p}); pw = V({0: 1.0}); co = 1.0
        for k in range(1, YMAX+EMAX+1):
            co = co*(p-k+1)/k; pw = pw*u; out = out+pw*(co*x0**(p-k))
        return out
    def __truediv__(self, o): return self*(o**(-1.0)) if isinstance(o, V) else self*(1.0/o)
    def __rtruediv__(self, o): return (self**(-1.0))*o
    def d(self, i):
        d = {}
        for k, v in self.c.items():
            m = MONO[k]
            if m[i]:
                q = list(m); q[i] -= 1; d[IDX[tuple(q)]] = v*m[i]
        return V(d)
    def part(self, l): return self.c.get(IDX[(0, 0, 0, l)], 0.0)


Z0 = V({})
def det3(g):
    return (g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0]) + g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0]))


def constraints(g, P):
    R3 = range(3); D = det3(g); iD = 1.0/D
    c = lambda i, j: g[(i+1) % 3][(j+1) % 3]*g[(i+2) % 3][(j+2) % 3]-g[(i+1) % 3][(j+2) % 3]*g[(i+2) % 3][(j+1) % 3]
    gi = [[c(j, i)*iD for j in R3] for i in R3]
    dg = [[[g[i][j].d(k) for k in R3] for j in R3] for i in R3]
    G = [[[sum((gi[k][l]*(dg[l][i][j]+dg[l][j][i]-dg[i][j][l]) for l in R3), Z0)*0.5 for j in R3] for i in R3] for k in R3]
    R = Z0
    for i in R3:
        for j in R3:
            s = Z0
            for k in R3:
                s = s+G[k][i][j].d(k)-G[k][i][k].d(j)
                for l in R3: s = s+G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k]
            R = R+gi[i][j]*s
    sg = D**0.5
    trP = sum((g[i][j]*P[i][j] for i in R3 for j in R3), Z0)
    Pl = [[sum((g[i][k]*P[k][j] for k in R3), Z0) for j in R3] for i in R3]
    PP = sum((Pl[i][j]*Pl[j][i] for i in R3 for j in R3), Z0)
    H = sg*R+(trP*trP*0.5-PP)/sg; M = []
    for j in R3:
        s = Z0
        for i in R3:
            s = s+sum((P[i][k]*g[k][j] for k in R3), Z0).d(i)
            for k in R3: s = s-P[i][k]*g[i][k].d(j)*0.5
        M.append(s)
    return H, M


def kerr(m, a, r, z):
    """arrays r, z -> (g, P, N, beta, X, sqrt g) as V objects"""
    one = np.ones_like(r)
    R = V({0: r, IDX[(1, 0, 0, 0)]: one}); Zz = V({0: z, IDX[(0, 1, 0, 0)]: one})
    Sig = R*R+a*a*Zz*Zz; Del = R*R-2*m*R+a*a; S2 = 1-Zz*Zz; D = (R*R+a*a)*(R*R+a*a)-a*a*Del*S2
    A1 = Sig/Del; A2 = Sig/S2; X = (D*S2/Sig)**0.5; N = (Sig*Del/D)**0.5; be = -2*m*a*R/D
    g = [[A1, Z0, Z0], [Z0, A2, Z0], [Z0, Z0, X*X]]
    sg = (A1*A2)**0.5*X
    P13 = sg*(X*X*be.d(0)*(-0.5)/N)/(A1*X*X); P23 = sg*(X*X*be.d(1)*(-0.5)/N)/(A2*X*X)
    return g, [[Z0, Z0, P13], [Z0, Z0, P23], [P13, P23, Z0]], N, be, X, sg, A1, A2
