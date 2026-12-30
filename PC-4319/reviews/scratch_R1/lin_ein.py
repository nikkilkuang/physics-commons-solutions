"""Independent (referee R1) symbolic linearised curvature tools.

Coordinates (tau, r, th, ph).  Background: g = N(r)^2 dtau^2 + V(r)^2 dr^2 + S(r)^2 (dth^2 + sin^2 th dph^2).
All formulas are coded from   DRic_bc = nabla_a C^a_bc - nabla_c C^a_ab,
C^a_bc = 1/2 g^{ad}(nabla_b k_dc + nabla_c k_db - nabla_d k_bc),
which is a different route from the formula used in the text under review.
"""
import sympy as sp

tau, r, th, ph = sp.symbols('tau r theta phi', real=True)
X = (tau, r, th, ph)
eps = sp.Symbol('epsilon')


class Geometry:
    def __init__(self, g, simp=sp.simplify):
        self.g = g
        self.simp = simp
        self.ginv = g.inv().applyfunc(simp)
        n = 4
        G = [[[0]*n for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(b, n):
                    s = 0
                    for d in range(n):
                        if self.ginv[a, d] != 0:
                            s += self.ginv[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))/2
                    s = simp(s)
                    G[a][b][c] = s
                    G[a][c][b] = s
        self.G = G

    def ricci(self):
        n = 4
        G = self.G
        R = sp.zeros(n, n)
        for b in range(n):
            for c in range(b, n):
                s = 0
                for a in range(n):
                    s += sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][a][b], X[c])
                    for d in range(n):
                        s += G[a][a][d]*G[d][b][c] - G[a][c][d]*G[d][a][b]
                R[b, c] = R[c, b] = self.simp(s)
        return R

    def cov1(self, w):
        """nabla_i w_j as matrix [i][j]"""
        n = 4
        return sp.Matrix(n, n, lambda i, j: sp.diff(w[j], X[i]) - sum(self.G[a][i][j]*w[a] for a in range(n)))

    def cov2(self, k):
        """D[c][a][b] = nabla_c k_ab"""
        n = 4
        G = self.G
        D = [[[0]*n for _ in range(n)] for _ in range(n)]
        for c in range(n):
            for a in range(n):
                for b in range(a, n):
                    v = sp.diff(k[a, b], X[c])
                    for d in range(n):
                        v -= G[d][c][a]*k[d, b] + G[d][c][b]*k[a, d]
                    D[c][a][b] = v
                    D[c][b][a] = v
        return D

    def div2(self, k):
        D = self.cov2(k)
        n = 4
        return [sum(self.ginv[c, a]*D[c][a][b] for c in range(n) for a in range(n)) for b in range(n)]

    def lie(self, w):
        D = self.cov1(w)
        return D + D.T

    def tr(self, k):
        return sum(self.ginv[a, b]*k[a, b] for a in range(4) for b in range(4))

    def DRic(self, k):
        """via the difference tensor C^a_bc"""
        n = 4
        G = self.G
        D = self.cov2(k)
        # lower C_dbc = 1/2 (D_b k_dc + D_c k_db - D_d k_bc)
        Cl = [[[(D[b][d][c] + D[c][d][b] - D[d][b][c])/2 for c in range(n)] for b in range(n)] for d in range(n)]
        C = [[[sum(self.ginv[a, d]*Cl[d][b][c] for d in range(n) if self.ginv[a, d] != 0) for c in range(n)] for b in range(n)] for a in range(n)]
        tr = [sum(C[a][a][b] for a in range(n)) for b in range(n)]
        out = sp.zeros(n, n)
        for b in range(n):
            for c in range(b, n):
                v = 0
                for a in range(n):
                    v += sp.diff(C[a][b][c], X[a])
                    for d in range(n):
                        v += G[a][a][d]*C[d][b][c] - G[d][a][b]*C[a][d][c] - G[d][a][c]*C[a][b][d]
                # nabla_c (C^a_ab)
                v -= sp.diff(tr[b], X[c]) - sum(G[d][c][b]*tr[d] for d in range(n))
                out[b, c] = out[c, b] = v
        return out

    def DEin(self, k, Ric=None):
        DR = self.DRic(k)
        n = 4
        if Ric is None:
            Ric = self.ricci()
        Rs = self.tr(Ric)
        kup = self.ginv*k*self.ginv
        dRs = self.tr(DR) - sum(kup[a, b]*Ric[a, b] for a in range(n) for b in range(n))
        return DR - dRs*self.g/2 - Rs*k/2
