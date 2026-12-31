# Independent exact check of section 6.3 (written from the text of v2 only).
# (B) as a 15x15 determinant, Lambda, m, closed form of the double-eye curve.
from sympy import *
x, y = symbols('x y', real=True)
c = [Integer(0), Integer(1), Integer(3)]
l = [Integer(3), Integer(1), Integer(4)]
f = [y - ci*x**2 for ci in c]
P = expand(sum(l[i]*prod(f[j] for j in range(3) if j != i) for i in range(3)))
Q = expand(2*x*sum(c[i]*l[i]*prod(f[j] for j in range(3) if j != i) for i in range(3)))
print('P* =', P, '  Q* =', Q)
assert expand(P - (8*y**2 - 19*x**2*y + 9*x**4)) == 0
assert expand(Q - (26*x*y**2 - 30*x**3*y)) == 0
# 15 monomial fields of degree <=2
mons = [(0, a, b) for a in range(5) for b in range(3) if a + 2*b - 1 <= 2] + \
       [(1, a, b) for a in range(5) for b in range(3) if a + 2*b - 2 <= 2]
print('number of monomials', len(mons), ' d/dx:', sum(m[0] == 0 for m in mons), ' d/dy:', sum(m[0] == 1 for m in mons))
def j(F):
    p = [Poly(expand(F[0]), x, y), Poly(expand(F[1]), x, y)]
    return [p[k].coeff_monomial(x**a*y**b) for (k, a, b) in mons]
def br(X, V):   # [X,V] = DV X - DX V
    return tuple(expand(diff(V[i], x)*X[0] + diff(V[i], y)*X[1] - diff(X[i], x)*V[0] - diff(X[i], y)*V[1]) for i in range(2))
v = (P, Q)
par = [(1, 0), (x, 0), (y, 0), (0, 1), (0, x), (0, x**2), (0, x**3), (0, x**4), (0, y), (0, x*y), (0, x**2*y), (0, y**2)]
rows = [j(tuple(map(sympify, F))) for F in par] + [j(br((Integer(1), Integer(0)), v)), j(br((Integer(0), x), v)), j(br((Integer(0), Integer(1)), v))]
M = Matrix(rows)
print('shape', M.shape, ' determinant of (B):', M.det())
# does the determinant depend on terms of degree >=4 of v0 ?  add generic ones
import random
random.seed(1)
hi = [sum(random.randint(-5, 5)*x**a*y**b for a in range(8) for b in range(5) if 5 <= a + 2*b <= 8),
      sum(random.randint(-5, 5)*x**a*y**b for a in range(9) for b in range(5) if 6 <= a + 2*b <= 9)]
v2 = (P + hi[0], Q + hi[1])
rows2 = rows[:12] + [j(br((Integer(1), Integer(0)), v2)), j(br((Integer(0), x), v2)), j(br((Integer(0), Integer(1)), v2))]
print('determinant with generic higher terms:', Matrix(rows2).det())
# Lambda and m
print('l3^2-l1 l2 =', l[2]**2 - l[0]*l[1], '  l1^2-l2 l3 =', l[0]**2 - l[1]*l[2])
def m(l):
    A1 = log(Rational(l[2])**2/(Rational(l[0])*Rational(l[1])))
    A2 = log(Rational(l[0])**2/(Rational(l[1])*Rational(l[2])))
    return A1, A2, N(A1/A2, 20), N(abs(log(A1/A2)), 20)
print('m(3,1,4)', m([3, 1, 4]))
print('m(3/2,1,17/10)', m([Rational(3, 2), 1, Rational(17, 10)]))
print('m(3,1,3)', m([3, 1, 3]))
# closed form of the double eye
d = symbols('delta', positive=True)
al = {1: -Rational(657, 361)*d**2, 3: Rational(73, 19)*d, 5: -Rational(1836, 361)*d**2, 7: Rational(540, 19)*d, 10: -Rational(366, 19)*d}
U = [P, Q]
for k, F in enumerate(par, 1):
    if k in al:
        U = [U[0] + al[k]*F[0], U[1] + al[k]*F[1]]
U = [expand(u) for u in U]
# invariant parabolas
for i in range(3):
    h = y - Rational(18, 19)*d - c[i]*(x**2 - d)
    dh = expand(U[1] - 2*c[i]*x*U[0])
    q, r = div(Poly(dh, y, x), Poly(h, y, x))
    print('parabola', i+1, 'remainder of Lie derivative:', r.as_expr())
for s in (-1, 1):
    pt = {x: s*sqrt(d), y: Rational(18, 19)*d}
    vals = [simplify(g.subs(pt)) for u in U for g in (u, diff(u, x), diff(u, y))]
    print('1-jet at', 'pq'[(s+1)//2], vals)
    # quadratic part and residues: Qbar = sum l_i prod_{j!=i} ell_j J grad ell_i with ell_i = Y - s' c_i.. X
    X, Y = symbols('X Y')
    qp = [expand(series(expand(u.subs({x: s*sqrt(d) + X, y: Rational(18, 19)*d + Y})), X, 0, 3).removeO()) for u in U]
    def hom2(e):
        p = Poly(expand(e), X, Y)
        return sum(cf*X**a*Y**b for (a, b), cf in p.terms() if a + b == 2)
    qp = [hom2(e) for e in qp]
    ell = [Y - 2*s*sqrt(d)*ci*X for ci in c]
    B = [sum(l[i]*prod(ell[k] for k in range(3) if k != i)*cmp for i, cmp in [(i, diff(ell[i], Y)) for i in range(3)]),
         sum(l[i]*prod(ell[k] for k in range(3) if k != i)*cmp for i, cmp in [(i, -diff(ell[i], X)) for i in range(3)])]
    print('  quadratic part minus (2.1) with residues 3:1:4:', [simplify(expand(qp[i] - B[i])) for i in range(2)])
# all singular points
G = groebner([U[0].subs(d, 1), U[1].subs(d, 1)], y, x, order='lex')
res = factor(resultant(U[0], U[1], y))
print('resultant in y:', res)
J = expand(diff(U[0], x)*diff(U[1], y) - diff(U[0], y)*diff(U[1], x))
for r in solve(U[0].subs(x, 0), y):
    print('point on x=0: y=', simplify(r), ' Q=', simplify(U[1].subs({x: 0, y: r})), ' Jacobian=', N(simplify(J.subs({x: 0, y: r})/d**3)), '* delta^3')
