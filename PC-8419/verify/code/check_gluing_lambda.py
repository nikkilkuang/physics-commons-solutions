#!/usr/bin/env python3
"""Section 9 (Theorem 4): the gluing theorem of Hintz (arXiv:2210.13960) for Lambda != 0.

P(g,k;L) = ( R(g) - |k|^2 + (tr k)^2 - 2 L ,  +-(div k - d tr k) )   (the sign of the second part is irrelevant).

1. scaling identity  P(e^2 g, e k; L) = ( e^-2 P_1, e^-1 P_2 )(g, k; e^2 L)   (his (4.30));
   exact rational arithmetic at two points for a metric and a tensor k without symmetries, e a symbol
2. consequence: if the rescaled data are exactly a Lambda=0 solution in a ball, then
   P_1 = -2 Lambda = 6 there: clauses (2) and (3) of his Theorem 5.2 are incompatible for Lambda != 0
   (tested on the flat ball and on Schwarzschild data)
3. the first approximation (9.2): where the inserted data are flat it is the background, so its error is
   P(gamma_0,K_0;-3) = 0 there; but it is not equal to the rescaled data unless the background is flat
   (so clause (2) already fails for the first approximation); spherically symmetric models, exact
4. controls: a wrong curvature and a flat inner ball are detected
"""
import sympy as sp

ok = True
def report(name, cond):
    global ok
    ok &= bool(cond)
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")

# ---------------------------------------------------------------- general constraint operator in 3-d, from jets
X = x1, x2, x3 = sp.symbols('x1 x2 x3', real=True)
N = range(3)

def jets(T, pt):
    v = T.subs(pt)
    d = [T.diff(X[a]).subs(pt) for a in N]
    dd = [[T.diff(X[a]).diff(X[b]).subs(pt) for b in N] for a in N]
    return v, d, dd

def constraints(jg, jk, L):
    g, dg, ddg = jg
    k, dk, _ = jk
    gi = g.inv()
    dgi = [-gi*dg[a]*gi for a in N]
    low = lambda d, b, c: (dg[c][d, b] + dg[b][d, c] - dg[d][b, c])/2
    dlow = lambda e_, d, b, c: (ddg[e_][c][d, b] + ddg[e_][b][d, c] - ddg[e_][d][b, c])/2
    Gam = [[[sum(gi[a, d]*low(d, b, c) for d in N) for c in N] for b in N] for a in N]
    dGam = [[[[sum(dgi[e_][a, d]*low(d, b, c) + gi[a, d]*dlow(e_, d, b, c) for d in N) for c in N] for b in N] for a in N] for e_ in N]
    Ric = sp.Matrix(3, 3, lambda b, c: sum(dGam[a][a][b][c] - dGam[c][a][b][a] for a in N)
                    + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for a in N for d in N))
    R = sum(gi[b, c]*Ric[b, c] for b in N for c in N)
    ku = gi*k*gi
    k2 = sum(ku[a, b]*k[a, b] for a in N for b in N)
    tr = sum(gi[a, b]*k[a, b] for a in N for b in N)
    dtr = [sum(dgi[i][a, b]*k[a, b] + gi[a, b]*dk[i][a, b] for a in N for b in N) for i in N]
    P1 = R - k2 + tr**2 - 2*L
    P2 = [sum(gi[a, b]*(dk[a][b, i] - sum(Gam[d][a][b]*k[d, i] + Gam[d][a][i]*k[b, d] for d in N)) for a in N for b in N) - dtr[i] for i in N]
    return sp.together(P1), [sp.together(p) for p in P2]

e = sp.Symbol('epsilon', positive=True)
L = sp.Symbol('Lambda', real=True)
scale = lambda j, c: (j[0]*c, [d*c for d in j[1]], [[d*c for d in row] for row in j[2]])

print("1. scaling identity")
g = sp.Matrix([[1 + x1**2/3 + x2*x3/5, x1*x2/7, x3/9], [x1*x2/7, 2 + x3**2/4 + x1/6, x1*x3/8], [x3/9, x1*x3/8, 1 + x2**2/2 + x1*x2/5]])
k = sp.Matrix([[x2, x1*x3, 1 + x2**2], [x1*x3, x3**2 - x1, x2*x3], [1 + x2**2, x2*x3, x1*x2 + x3]])
q = sp.Rational
for pt in ({x1: q(1, 3), x2: -q(2, 7), x3: q(1, 5)}, {x1: -q(1, 2), x2: q(1, 9), x3: q(3, 8)}):
    jg, jk = jets(g, pt), jets(k, pt)
    A = constraints(scale(jg, e**2), scale(jk, e), L)
    B = constraints(jg, jk, e**2*L)
    d1 = sp.simplify(A[0] - B[0]/e**2)
    d2 = [sp.simplify(A[1][i] - B[1][i]/e) for i in N]
    report(f"residuals {d1}, {d2}", d1 == 0 and all(v == 0 for v in d2))
    B0 = constraints(jg, jk, 0)
    report("  the example is not a solution (both parts of P are non-zero there)", B0[0] != 0 and all(v != 0 for v in B0[1]))
# the operator itself: hyperbolic space in the half-space model has R = -6
h = sp.eye(3)/x3**2
report("  operator test: half-space metric has P(h,0;-3)=0 and P_1(h,h;0) = -6-3+9 = 0",
       constraints(jets(h, {x1: 1, x2: 2, x3: q(3, 7)}), jets(sp.zeros(3), {x1: 1, x2: 2, x3: q(3, 7)}), -3)[0] == 0
       and constraints(jets(h, {x1: 1, x2: 2, x3: q(3, 7)}), jets(h, {x1: 1, x2: 2, x3: q(3, 7)}), 0) == (0, [0, 0, 0]))

# ---------------------------------------------------------------- spherically symmetric: dr^2 + Q(r) sigma, and A^2 dr^2 + ph^2 sigma
r = sp.Symbol('r', positive=True)
Rq = lambda Q, v: -2*sp.diff(Q, v, 2)/Q + sp.diff(Q, v)**2/(2*Q**2) + 2/Q
def scal(A, ph):
    d = lambda f: sp.diff(f, r)/A
    return sp.simplify(-4*d(d(ph))/ph + 2*(1 - d(ph)**2)/ph**2)

print("2. rescaled solutions of the constraints with Lambda=0 violate those with Lambda=-3 by the constant -2 Lambda = 6")
report("sanity: unit S^3 has R=6, flat space R=0", sp.simplify(scal(sp.Integer(1), sp.sin(r)) - 6) == 0 and scal(sp.Integer(1), r) == 0
       and sp.simplify(Rq(sp.sin(r)**2, r) - 6) == 0)
report("flat ball:           P_1(eps^2 e, 0; -3)   = 6", sp.simplify(scal(e, e*r) + 6) == 6)
psi = 1 + 1/(2*r)
report("Schwarzschild (m=1): P_1(eps^2 g_S, 0; -3) = 6", sp.simplify(scal(e*psi**2, e*psi**2*r) + 6) == 6)

print("3. first approximation (9.2) in the inner ball")
f = lambda M: 1 - 2*M/r + r**2; M = sp.Symbol('M', positive=True)
R_static = sp.simplify(scal(1/sp.sqrt(f(M)), r))                    # f^-1 dr^2 + r^2 sigma
report("background: static slice of g_M (any M) has P(gamma_0, 0; -3) = 0", sp.simplify(R_static + 6) == 0)
# model: background dr^2 + sinh(r)^2 sigma (solves the constraint), inserted data d|xhat|^2 + qhat(|xhat|) sigma; variable y = |xhat|, r = eps y:
# (9.2) is  eps^2 (dy^2 + Q sigma),  Q = sinh(eps y)^2/eps^2 + qhat - y^2,  and  P_1 = eps^-2 R[dy^2 + Q sigma] + 6
y = sp.Symbol('y', positive=True)
S = sp.sinh(e*y)**2/e**2
P1 = lambda Q: Rq(Q, y)/e**2 + 6
report("inserted data flat (qhat = y^2): error identically zero", sp.simplify(P1(S + y**2 - y**2).rewrite(sp.exp)) == 0)
lead = sp.factor(sp.simplify(Rq(y**2 + (y**2 + y**4) - y**2, y)))              # coefficient of eps^-2: S -> y^2 for eps -> 0
report(f"inserted data not flat (qhat = y^2 + y^4): error of order eps^-2, coefficient {lead}", lead != 0)
c2 = sp.expand(sp.series(sp.sinh(r)**2, r, 0, 7).removeO()).coeff(r, 4)
report(f"(9.2) minus rescaled data in the inner ball: {c2} eps^2 y^4 + O(eps^4) (sigma-component), not zero:", c2 == q(1, 3))
print("     the first approximation is not equal to the rescaled data if the background is curved")

print("4. controls")
report("curvature -2 instead of -1 is detected", sp.simplify(Rq(sp.sinh(sp.sqrt(2)*r)**2/2, r) + 6) != 0)
report("flat inner ball is detected: P_1 = 6", sp.simplify(scal(sp.Integer(1), r) + 6) == 6)

print("ALL OK" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
