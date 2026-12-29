"""Symbolic check of the ODE system for static scale-invariant polar SU(2) configurations.
metric ds^2=-al^2 dt^2/r^2+be^2 dr^2/r^2+ds^2+ep^2 dphi^2, A^3=(p1/r)dt, A^2=(p2/r)dt, A^1=(u/r)dr; all functions of s."""
from sympy import *
t, r, s, ph = X = symbols('t r s phi', positive=True); q = symbols('q', positive=True)
al, be, ep, p1, p2, u = [Function(n)(s) for n in 'al be ep p1 p2 u'.split()]
g = diag(-al**2/r**2, be**2/r**2, 1, ep**2); gi = g.inv()
Gam = [[[sum(gi[a, d]*(diff(g[d, b], X[c])+diff(g[d, c], X[b])-diff(g[b, c], X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def riem(a, b, c, d):
    return diff(Gam[a][b][d], X[c])-diff(Gam[a][b][c], X[d])+sum(Gam[a][c][e]*Gam[e][b][d]-Gam[a][d][e]*Gam[e][b][c] for e in range(4))
Ric = Matrix(4, 4, lambda b, d: simplify(sum(riem(a, b, a, d) for a in range(4))))
A = [[0, u/r, 0, 0], [p2/r, 0, 0, 0], [p1/r, 0, 0, 0]]
eps = lambda a, b, c: LeviCivita(a, b, c)
F = [Matrix(4, 4, lambda m, n: diff(A[a][n], X[m])-diff(A[a][m], X[n])+q*sum(eps(a, b, c)*A[b][m]*A[c][n] for b in range(3) for c in range(3))) for a in range(3)]
Fu = [gi*F[a]*gi.T for a in range(3)]
F2 = simplify(sum(F[a][m, n]*Fu[a][m, n] for a in range(3) for m in range(4) for n in range(4)))
S = zeros(4, 4)
for a in range(3): S += F[a]*gi*F[a].T
Ein = (Ric+3*g-2*(S-g*F2/4)).applyfunc(simplify)      # R_mn = -3 g + 2(F F - g F^2/4)
sg = al*be*ep/r**2
YM = [[simplify(sum(diff(sg*Fu[a][m, n], X[m])/sg for m in range(4))+q*sum(eps(a, b, c)*A[b][m]*Fu[c][m, n] for b in range(3) for c in range(3) for m in range(4))) for n in range(4)] for a in range(3)]
# first-order variables
k1, k2, k3, Y, f1, f2, e1, e2, w, U = symbols('k1 k2 k3 Y f1 f2 e1 e2 w u'); AL, BE, EP = symbols('AL BE EP', positive=True)
K = k1+k2+k3
E1 = (1+q**2*U**2)*(f1**2+f2**2)*Y; E2 = e1**2+e2**2; B = w**2*Y
rhs = {k1: -K*k1-Y+3+E1+E2+B, k2: -K*k2-Y+3+E1-E2-B, k3: -K*k3+3-E1-E2+B, Y: -2*k2*Y, f1: e1-k1*f1, f2: e2-k1*f2,
       e1: -(k2+k3)*e1+Y*(q**2*U**2*f1+q*U*f2), e2: -(k2+k3)*e2+Y*(q**2*U**2*f2-q*U*f1), U: w, w: (k2-k1-k3)*w-q**2*U*(f1**2+f2**2), AL: k1*AL, BE: k2*BE, EP: k3*EP}
H = k1*k2+k1*k3+k2*k3+Y-3-E1+E2-B
M = k1-k2-2*((f1*e1+f2*e2)+q*U*(f1*e2-f2*e1))
G = q*(f1*e2-f2*e1)-w*Y
# substitute: al'=k1 al, p=f*al, p'=e*al, ...
first = {al: AL, be: BE, ep: EP, p1: f1*AL, p2: f2*AL, u: U}
d1 = {al: k1*AL, be: k2*BE, ep: k3*EP, p1: e1*AL, p2: e2*AL, u: w}
D = lambda x: sum(diff(x, v)*rhs[v] for v in rhs)
def conv(x):
    x = expand(x)
    for fn in first: x = x.subs(diff(fn, s, 2), D(d1[fn]))
    for fn in first: x = x.subs(diff(fn, s), d1[fn])
    for fn in first: x = x.subs(fn, first[fn])
    return simplify(x.subs(Y, 1/BE**2))
Yb = lambda x: simplify(x.subs(Y, 1/BE**2))
print("Einstein equations with the first-order system inserted (should be combinations of H, M, G):")
Hb, Mb, Gb = Yb(H), Yb(M), Yb(G)
for m in range(4):
    for n in range(m, 4):
        x = conv(Ein[m, n])
        if x == 0: continue
        cand = {'ss: 2H': 2*Hb, '-2H':-2*Hb, 'rs: M/r': Mb/r, 'rs: -M/r': -Mb/r, 'H': Hb, '-H': -Hb}
        hit = [k for k, v in cand.items() if simplify(x-v) == 0]
        print((m, n), hit if hit else factor(x))
print("Yang-Mills:")
for a in range(3):
    for n in range(4):
        x = conv(YM[a][n])
        if x != 0: print((a+1, n), "ratio to G:", simplify(x/Gb))
print("constraint propagation:")
DH, DM, DG = expand(D(H)), expand(D(M)), expand(D(G))
c = symbols('c0:12')
import itertools
def lin(Dx, mons):
    """find polynomials P_H,P_M,P_G (linear combinations of given monomials) with Dx = P_H H+P_M M+P_G G"""
    cs = symbols('c0:%d' % (3*len(mons))); an = sum(cs[3*i+j]*m*[H, M, G][j] for i, m in enumerate(mons) for j in range(3))
    P = Poly(expand(Dx-an), k1, k2, k3, Y, f1, f2, e1, e2, w, U, q); sol = solve(P.coeffs(), cs, dict=True)
    return None if not sol else [factor(sum(cs[3*i+j].subs(sol[0]).subs({x: 0 for x in cs})*m for i, m in enumerate(mons))) for j in range(3)]
mons = [1, k1, k2, k3, f1*e1+f2*e2, U*w*Y, U*q, q, w, Y, E1, U**2*q**2, Y*U*q, Y*U, q*Y*(f1**2+f2**2)*U, Y*(f1**2+f2**2)*U, q*Y*(f1**2+f2**2)]
for n, x in (('H', DH), ('M', DM), ('G', DG)): print(n+"' = [coef of H, M, G]", lin(x, mons))
