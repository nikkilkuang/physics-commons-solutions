#!/usr/bin/env python3
"""a1: effect of the change K -> K + phi g (phi = eta*zeta) on the constraints, exact rational arithmetic,
random 2-jets of a full (non-diagonal) metric and random 1-jets of K.
Claims used in A.4, Step 1 ("The DEC stays strict", "as small as we like"):
   16 pi mu'  = 16 pi mu + 4 phi tr K + 6 phi^2,      8 pi J' = 8 pi J - 2 d phi.
Hence 16 pi |(mu'-|J'|) - (mu-|J|)| <= 4|phi||tr K| + 6 phi^2 + 4|d phi| : O(eta) on the collar, and with a collar of
width w the L^1 size is O(eta)*(area)*(1+w), uniformly in w (|d phi| ~ eta/w on a volume ~ w*area)."""
from fractions import Fraction as F
import random, itertools
R3 = range(3)

def inv3(m):
    d = (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
         + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    c = [[None]*3 for _ in R3]
    for i in R3:
        for j in R3:
            a, b = [k for k in R3 if k != i], [k for k in R3 if k != j]
            c[j][i] = (-1)**(i+j)*(m[a[0]][b[0]]*m[a[1]][b[1]]-m[a[0]][b[1]]*m[a[1]][b[0]])/d
    return c

def constraints(g, dg, ddg, K, dK):
    """returns 16 pi mu and the covector 8 pi J at the point; dg[k][i][j] = d_k g_ij, ddg[k][l][i][j]"""
    G = inv3(g)
    dG = [[[-sum(G[i][a]*dg[k][a][b]*G[b][j] for a in R3 for b in R3) for j in R3] for i in R3] for k in R3]
    low = [[[(dg[j][l][k]+dg[k][l][j]-dg[l][j][k])/2 for k in R3] for j in R3] for l in R3]
    Gam = [[[sum(G[i][l]*low[l][j][k] for l in R3) for k in R3] for j in R3] for i in R3]
    dlow = [[[[(ddg[m][j][l][k]+ddg[m][k][l][j]-ddg[m][l][j][k])/2 for k in R3] for j in R3] for l in R3] for m in R3]
    dGam = [[[[sum(dG[m][i][l]*low[l][j][k]+G[i][l]*dlow[m][l][j][k] for l in R3) for k in R3] for j in R3] for i in R3] for m in R3]
    Ric = [[sum(dGam[i][i][j][k]-dGam[k][i][i][j]+sum(Gam[i][i][l]*Gam[l][j][k]-Gam[i][k][l]*Gam[l][i][j] for l in R3) for i in R3) for k in R3] for j in R3]
    Rs = sum(G[j][k]*Ric[j][k] for j in R3 for k in R3)
    tr = sum(G[i][j]*K[i][j] for i in R3 for j in R3)
    K2 = sum(G[i][a]*G[j][b]*K[i][j]*K[a][b] for i in R3 for j in R3 for a in R3 for b in R3)
    cov = [[[dK[k][i][j]-sum(Gam[l][k][i]*K[l][j]+Gam[l][k][j]*K[i][l] for l in R3) for j in R3] for i in R3] for k in R3]
    div = [sum(G[i][k]*cov[k][i][j] for i in R3 for k in R3) for j in R3]
    dtr = [sum(dG[m][i][j]*K[i][j]+G[i][j]*dK[m][i][j] for i in R3 for j in R3) for m in R3]
    return Rs+tr*tr-K2, [div[j]-dtr[j] for j in R3], tr

rnd = random.Random(7)
q = lambda s=3: F(rnd.randint(-9, 9), 9*s)
def sym(s=3):
    m = [[None]*3 for _ in R3]
    for i in R3:
        for j in range(i, 3): m[i][j] = m[j][i] = q(s)
    return m
ok = True
for trial in range(25):
    g = sym(6); g = [[g[i][j]+(1 if i == j else 0) for j in R3] for i in R3]
    dg = [sym(1) for _ in R3]
    ddg = [[None]*3 for _ in R3]
    for k in R3:
        for l in range(k, 3): ddg[k][l] = ddg[l][k] = sym(1)
    K, dK = sym(1), [sym(1) for _ in R3]
    phi, dphi = q(1), [q(1) for _ in R3]
    K1 = [[K[i][j]+phi*g[i][j] for j in R3] for i in R3]
    dK1 = [[[dK[k][i][j]+dphi[k]*g[i][j]+phi*dg[k][i][j] for j in R3] for i in R3] for k in R3]
    m0, J0, tr = constraints(g, dg, ddg, K, dK)
    m1, J1, _ = constraints(g, dg, ddg, K1, dK1)
    ok &= (m1-m0 == 4*phi*tr+6*phi*phi) and all(J1[j]-J0[j] == -2*dphi[j] for j in R3)
print("identities 16pi mu' = 16pi mu + 4 phi trK + 6 phi^2, 8pi J' = 8pi J - 2 dphi (25 random jets, exact):", ok)
print("ALL OK" if ok else "CHECK FAILED")
