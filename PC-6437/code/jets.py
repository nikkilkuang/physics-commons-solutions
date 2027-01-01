"""Truncated multivariate Taylor arithmetic (dense coefficient arrays, total degree <= N) in 3 variables.
Written independently of the other scripts in code/. Used to differentiate exactly (no finite differences)."""
import numpy as np
from numba import njit

N = 6            # total degree kept
SH = (N+1, N+1, N+1)

@njit(cache=True)
def _mul(a, b, N):
    c = np.zeros_like(a)
    for i in range(N+1):
        for j in range(N+1-i):
            for k in range(N+1-i-j):
                v = a[i, j, k]
                if v == 0.0:
                    continue
                for l in range(N+1-i-j-k):
                    for m in range(N+1-i-j-k-l):
                        for n in range(N+1-i-j-k-l-m):
                            c[i+l, j+m, k+n] += v*b[l, m, n]
    return c

class J:
    __slots__ = ("c",)
    def __init__(self, c):
        self.c = c
    @staticmethod
    def const(v):
        c = np.zeros(SH); c[0, 0, 0] = v; return J(c)
    @staticmethod
    def var(i, v0=0.0):
        c = np.zeros(SH); c[0, 0, 0] = v0
        idx = [0, 0, 0]; idx[i] = 1; c[tuple(idx)] = 1.0; return J(c)
    def _co(self, o):
        return o if isinstance(o, J) else J.const(float(o))
    def __add__(self, o): return J(self.c + self._co(o).c)
    __radd__ = __add__
    def __sub__(self, o): return J(self.c - self._co(o).c)
    def __rsub__(self, o): return J(self._co(o).c - self.c)
    def __neg__(self): return J(-self.c)
    def __mul__(self, o):
        if isinstance(o, J): return J(_mul(self.c, o.c, N))
        return J(self.c*float(o))
    __rmul__ = __mul__
    def compose(self, coef):
        """sum coef[k]*(self-self0)^k"""
        d = self.c.copy(); d[0, 0, 0] = 0.0; d = J(d)
        r = J.const(coef[-1])
        for k in range(len(coef)-2, -1, -1):
            r = r*d + coef[k]
        return r
    def inv(self):
        a = self.c[0, 0, 0]; return self.compose([(-1)**k/a**(k+1) for k in range(N+1)])
    def sqrt(self):
        a = self.c[0, 0, 0]; co = [np.sqrt(a)]
        for k in range(1, N+1): co.append(co[-1]*(0.5-(k-1))/k/a)
        return self.compose(co)
    def exp(self):
        a = np.exp(self.c[0, 0, 0]); co = [a]
        for k in range(1, N+1): co.append(co[-1]/k)
        return self.compose(co)
    def sincos(self):
        a = self.c[0, 0, 0]; s, c = np.sin(a), np.cos(a); f = 1.0; S = []; C = []
        for k in range(N+1):
            if k > 0: f *= k
            S.append([s, c, -s, -c][k % 4]/f); C.append([c, -s, -c, s][k % 4]/f)
        return self.compose(S), self.compose(C)
    def __truediv__(self, o):
        if isinstance(o, J): return self*o.inv()
        return J(self.c/float(o))
    def __rtruediv__(self, o): return self._co(o)*self.inv()
    def d(self, i):
        c = np.zeros(SH); a = np.moveaxis(self.c, i, 0); b = np.moveaxis(c, i, 0)
        for k in range(N): b[k] = (k+1)*a[k+1]
        return J(np.moveaxis(b, 0, i).copy())
    def integ(self, i):
        c = np.zeros(SH); a = np.moveaxis(self.c, i, 0); b = np.moveaxis(c, i, 0)
        for k in range(N): b[k+1] = a[k]/(k+1)
        r = np.moveaxis(b, 0, i).copy()
        for p in range(N+1):
            for q in range(N+1):
                for s in range(N+1):
                    if p+q+s > N: r[p, q, s] = 0.0
        return J(r)
    def v(self): return self.c[0, 0, 0]

def matinv(g):
    n = len(g)
    if n == 2:
        det = g[0][0]*g[1][1]-g[0][1]*g[1][0]; i = det.inv()
        return [[g[1][1]*i, -(g[0][1]*i)], [-(g[1][0]*i), g[0][0]*i]]
    def cof(i, j):
        r = [a for a in range(3) if a != i]; c = [b for b in range(3) if b != j]
        m = g[r[0]][c[0]]*g[r[1]][c[1]]-g[r[0]][c[1]]*g[r[1]][c[0]]
        return m if (i+j) % 2 == 0 else -m
    det = g[0][0]*cof(0, 0)+g[0][1]*cof(0, 1)+g[0][2]*cof(0, 2); i = det.inv()
    return [[cof(b, a)*i for b in range(3)] for a in range(3)]

def scalar_curvature(g, vars_):
    """value at the base point of the scalar curvature of g (list of lists of jets); vars_[i] = jet variable index"""
    n = len(g); gi = matinv(g)
    dg = [[[g[a][b].d(vars_[c]) for c in range(n)] for b in range(n)] for a in range(n)]
    Gam = [[[None]*n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(j, n):
                s = J.const(0.0)
                for l in range(n):
                    s = s + gi[i][l]*(dg[l][j][k]+dg[l][k][j]-dg[j][k][l])
                Gam[i][j][k] = Gam[i][k][j] = s*0.5
    R = 0.0
    for j in range(n):
        for k in range(n):
            r = 0.0
            for i in range(n):
                r += Gam[i][j][k].d(vars_[i]).v() - Gam[i][j][i].d(vars_[k]).v()
                for l in range(n):
                    r += Gam[i][i][l].v()*Gam[l][j][k].v() - Gam[i][k][l].v()*Gam[l][j][i].v()
            R += gi[j][k].v()*r
    return R
