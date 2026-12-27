"""Check 4 (steps R1, R2 of formula (1)), computer algebra, general background.
g_e = diag(exp(u) A1, exp(-u) A2, X^2), u = e b cos(n phi)/n, P_e = P_* + e v with
v = -(s b sqrt(g_*)/(2X)) sin(n phi) (A1^{-1} d_r d_r - A2^{-1} d_z d_z); P_* has only the components r phi, z phi.
A1, A2, X, b, p1, p2 are arbitrary functions of (r, z). Written independently of the prior package's q1_symbolic.py."""
import sympy as sp
r, z, ph, e, n = sp.symbols('r z phi e n', positive=True)
s = sp.symbols('s')
A1, A2, X = [sp.Function(f, positive=True)(r, z) for f in ('A1', 'A2', 'X')]
b, p1, p2 = [sp.Function(f)(r, z) for f in ('b', 'p1', 'p2')]
x = (r, z, ph)
sg = sp.sqrt(A1*A2)*X


def order2(expr):          # Taylor coefficients in e
    return [sp.simplify((sp.diff(expr, e, k)/sp.factorial(k)).subs(e, 0)) for k in range(3)]


def scalar_curvature(g):
    gi = g.inv(); R3 = range(3)
    G = [[[sum(gi[k, l]*(sp.diff(g[l, i], x[j])+sp.diff(g[l, j], x[i])-sp.diff(g[i, j], x[l])) for l in R3)/2
           for j in R3] for i in R3] for k in R3]
    ric = lambda i, j: sum(sp.diff(G[k][i][j], x[k])-sp.diff(G[k][i][k], x[j])
                           + sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in R3) for k in R3)
    return sum(gi[i, j]*ric(i, j) for i in R3 for j in R3)


u = e*b*sp.cos(n*ph)/n
g = sp.diag(sp.exp(u)*A1, sp.exp(-u)*A2, X**2)
R = scalar_curvature(g)
# R1: exact Gauss identity R_g = R_gamma - 2 Lap_gamma X/X - (d_phi u)^2/(2X^2), gamma = first two entries of g
E, F = g[0, 0], g[1, 1]; rt = sp.sqrt(A1*A2)
Rgam = -(sp.diff(sp.diff(F, r)/rt, r) + sp.diff(sp.diff(E, z)/rt, z))/rt     # orthogonal metric in two dimensions
LapX = (sp.diff(rt/E*sp.diff(X, r), r)+sp.diff(rt/F*sp.diff(X, z), z))/rt
diff_R1 = sp.simplify(sp.expand(R-(Rgam-2*LapX/X-sp.diff(u, ph)**2/(2*X**2))))
print("R1 Gauss identity, difference:", diff_R1, diff_R1 == 0)
v = -(s*b*sg/(2*X))*sp.sin(n*ph)
P = sp.Matrix([[e*v/A1, 0, p1], [0, -e*v/A2, p2], [p1, p2, 0]])
trP = sp.simplify(sum(g[i, j]*P[i, j] for i in range(3) for j in range(3)))
Q = g*P
PP = sp.expand(sum(Q[i, j]*Q[j, i] for i in range(3) for j in range(3)))
Hkin = order2((trP**2/2-PP)/sg)
Rg = order2(sp.expand(sg*(Rgam-2*LapX/X)))
lead_H = sp.simplify(sp.expand(-sg*b**2*sp.sin(n*ph)**2/(2*X**2) + Hkin[2]) + sg*b**2*sp.sin(n*ph)**2*(1+s**2)/(2*X**2))
rest = sp.simplify(sp.expand(lead_H*n**2))
print("R2 H: kinetic part of the e^2 term minus its O(1) target, times n^2:", rest)
print("   it is cos^2(n phi) times an n-free function:", not sp.simplify(rest/sp.cos(n*ph)**2).has(n))
print("   is the remaining e^2 part (no phi derivative of u) exactly (1/n^2)*(n-free)*cos^2?",
      not sp.simplify(Rg[2]*n**2/sp.cos(n*ph)**2).has(n))
Mph = sum(sp.diff(P[i, 2]*X**2, x[i]) for i in range(3)) - sum(P[i, i]*sp.diff(g[i, i], ph) for i in range(3))/2
c = order2(sp.expand(Mph-sum(sp.diff(P[i, 2]*X**2, x[i]) for i in range(2))))
diff_M = sp.simplify(c[2]+s*sg*b**2*sp.sin(n*ph)**2/(2*X))
print("R2 M_phi: e^1 term:", c[1], c[1] == 0, "; e^2 term minus target -s sqrt(g) b^2 sin^2/(2X):", diff_M, diff_M == 0)
H1 = sp.simplify((Rg[1]+Hkin[1])*n/sp.cos(n*ph))
print("first order: H row is (1/n) cos(n phi) times an n-free function:", not H1.has(n) and not H1.has(sp.sin(n*ph)))
for j, name in ((0, 'M_r'), (1, 'M_z')):
    Mj = sum(sp.diff((P*g)[i, j], x[i]) for i in range(3)) - sum(P[i, k]*sp.diff(g[i, k], x[j]) for i in range(3) for k in range(3))/2
    m1 = sp.simplify(sp.expand(order2(sp.expand(Mj))[1]))
    big = sp.simplify(sp.limit(sp.expand(m1).subs({sp.sin(n*ph): 1, sp.cos(n*ph): 0})/n, n, sp.oo))
    print(f"first order: {name} amplitude / n -> {big} (so the row is O(1)):", big == 0)
