"""Independent symbolic check of the leading quadratic charges in formula (1).

Background: g_* = diag(A1, A2, X^2) in (r, z, phi), all functions of (r, z);
P_* (contravariant density) with only r-phi and z-phi components p1, p2, trace zero.
Wave: metric path diag(e^{e w} A1, e^{-e w} A2, X^2), w = b cos(n phi)/n,
momentum P_* + e v, v = -s b sqrt(g)/(2X) sin(n phi) (A1^-1 dr dr - A2^-1 dz dz).
Densities as in solution.md: H = sqrt(g) R + ((g.P)^2/2 - P.P)/sqrt(g),
M_j = d_i(P^ik g_kj) - 1/2 P^ik d_j g_ik.
Checks:
 (a) exact identity R_g = R_gamma - 2 X^-1 Lap_gamma X - (d_phi w)^2 e^2/(2 X^2);
 (b) e^1 coefficients of H, M have no O(n) part (vanishing leading symbol);
 (c) e^2 coefficients: H_2 = -sqrt(g) b^2 sin^2/X^2 + O(1/n), M_phi,2 = -s sqrt(g) b^2 sin^2/(2X) + O(1/n).
"""
import sympy as sp

r, z, ph, e, n, s = sp.symbols('r z phi e n s', real=True)
A1 = sp.Function('A1')(r, z)
A2 = sp.Function('A2')(r, z)
X = sp.Function('X')(r, z)
b = sp.Function('b')(r, z)
p1 = sp.Function('p1')(r, z)
p2 = sp.Function('p2')(r, z)
x = [r, z, ph]

w = b*sp.cos(n*ph)/n
g = sp.diag(sp.exp(e*w)*A1, sp.exp(-e*w)*A2, X**2)
ginv = g.inv()
sqrtg = sp.sqrt(A1*A2)*X  # det independent of e and phi


def ricci_scalar(g, ginv):
    dim = 3
    Gam = [[[sum(ginv[a, d]*(sp.diff(g[d, b_], x[c]) + sp.diff(g[d, c], x[b_]) - sp.diff(g[b_, c], x[d]))
                 for d in range(dim))/2 for c in range(dim)] for b_ in range(dim)] for a in range(dim)]
    Ric = sp.zeros(dim)
    for b_ in range(dim):
        for c in range(dim):
            Ric[b_, c] = sum(sp.diff(Gam[a][b_][c], x[a]) - sp.diff(Gam[a][b_][a], x[c])
                             + sum(Gam[a][a][d]*Gam[d][b_][c] - Gam[a][c][d]*Gam[d][b_][a] for d in range(dim))
                             for a in range(dim))
    return sum(ginv[i, j]*Ric[i, j] for i in range(dim) for j in range(dim))


R = ricci_scalar(g, ginv)

# (a) Gauss-type identity, exact in e
gam = sp.diag(sp.exp(e*w)*A1, sp.exp(-e*w)*A2)
gaminv = gam.inv()
xx = [r, z]
Gam2 = [[[sum(gaminv[a, d]*(sp.diff(gam[d, b_], xx[c]) + sp.diff(gam[d, c], xx[b_]) - sp.diff(gam[b_, c], xx[d]))
              for d in range(2))/2 for c in range(2)] for b_ in range(2)] for a in range(2)]
Ric2 = sp.zeros(2)
for b_ in range(2):
    for c in range(2):
        Ric2[b_, c] = sum(sp.diff(Gam2[a][b_][c], xx[a]) - sp.diff(Gam2[a][b_][a], xx[c])
                          + sum(Gam2[a][a][d]*Gam2[d][b_][c] - Gam2[a][c][d]*Gam2[d][b_][a] for d in range(2))
                          for a in range(2))
Rgam = sum(gaminv[i, j]*Ric2[i, j] for i in range(2) for j in range(2))
sqrtgam = sp.sqrt(A1*A2)
LapX = sum(sp.diff(sqrtgam*gaminv[a, c]*sp.diff(X, xx[c]), xx[a]) for a in range(2) for c in range(2))/sqrtgam
gauss = Rgam - 2*LapX/X - (sp.diff(e*w, ph))**2/(2*X**2)
diffa = sp.simplify(sp.expand(R - gauss))
print('(a) R_g - [R_gamma - 2 Lap X / X - (d_phi u)^2/(2X^2)] =', diffa)

# momentum
P = sp.zeros(3)
P[0, 2] = P[2, 0] = p1
P[1, 2] = P[2, 1] = p2
v = sp.zeros(3)
v[0, 0] = -s*b*sqrtg/(2*X)*sp.sin(n*ph)/A1
v[1, 1] = +s*b*sqrtg/(2*X)*sp.sin(n*ph)/A2
Pe = P + e*v
trP = sum(g[i, j]*Pe[i, j] for i in range(3) for j in range(3))
PP = sum(Pe[i, j]*Pe[k, l]*g[i, k]*g[j, l] for i in range(3) for j in range(3) for k in range(3) for l in range(3))
H = sqrtg*R + (trP**2/2 - PP)/sqrtg
M = [sum(sp.diff(sum(Pe[i, k]*g[k, j] for k in range(3)), x[i]) for i in range(3))
     - sum(Pe[i, k]*sp.diff(g[i, k], x[j]) for i in range(3) for k in range(3))/2 for j in range(3)]


def coeff(expr, k):
    return sp.expand(sp.diff(expr, e, k).subs(e, 0)/sp.factorial(k))


def leading_in_n(expr):
    """Return the coefficient of the highest power of n (expr polynomial in n, 1/n)."""
    expr = sp.expand(expr)
    t = sp.symbols('t')
    ex = sp.expand(expr.subs(n, 1/t)*t**0)
    # collect powers of t; trig args contain n -> keep as cos(n phi) unchanged by using a dummy
    return ex


# Replace trig(n phi) by symbols to separate explicit n powers
C, S = sp.symbols('C S')
def sep(expr):
    expr = sp.expand(expr.subs({sp.cos(n*ph): C, sp.sin(n*ph): S}))
    return sp.collect(expr, n, evaluate=False)

for name, expr in [('H', H), ('M_r', M[0]), ('M_z', M[1]), ('M_phi', M[2])]:
    c1 = sep(coeff(expr, 1))
    print('(b) e^1 coefficient of', name, ': powers of n present =', sorted(c1.keys(), key=str))

H2 = sep(coeff(H, 2))
Mphi2 = sep(coeff(M[2], 2))
print('(c) e^2 coefficient of H, n^0 part:', sp.simplify(H2.get(sp.S(1), 0)))
print('    powers of n in H_2:', sorted(H2.keys(), key=str))
print('(c) e^2 coefficient of M_phi, n^0 part:', sp.simplify(Mphi2.get(sp.S(1), 0)))
print('    powers of n in M_phi_2:', sorted(Mphi2.keys(), key=str))
target_H = -sqrtg*b**2*S**2/X**2
target_M = -s*sqrtg*b**2*S**2/(2*X)
print('    H_2(n^0) - target =', sp.simplify(H2.get(sp.S(1), 0) - target_H))
print('    M_phi_2(n^0) - target =', sp.simplify(Mphi2.get(sp.S(1), 0) - target_M))
