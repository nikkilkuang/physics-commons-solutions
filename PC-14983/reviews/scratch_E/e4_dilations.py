# Exact / numerical checks for: independence of (B) of the coordinates (1.1), choice of the three omitted monomials
# (Lemma 1, 2.1: complementary for v_0 with degrees 1,2,2  =>  complementary for v*), and the estimate |(alpha,g)|_w <= C |Phi|_w in 2.1.
from sympy import *
import random, itertools, math
random.seed(3)
x, y = symbols('x y')
mons = [(0, a, b) for a in range(5) for b in range(3) if a + 2*b - 1 <= 2] + [(1, a, b) for a in range(5) for b in range(3) if a + 2*b - 2 <= 2]
deg = [a + 2*b - 1 - k for (k, a, b) in mons]
def vs(c, l):
    f = [y - ci*x**2 for ci in c]
    P = sum(l[i]*prod(f[j] for j in range(3) if j != i) for i in range(3)); Q = 2*x*sum(c[i]*l[i]*prod(f[j] for j in range(3) if j != i) for i in range(3))
    return expand(P), expand(Q)
def jv(F):
    p = [Poly(expand(F[0]), x, y), Poly(expand(F[1]), x, y)]
    return [p[k].coeff_monomial(x**a*y**b) for (k, a, b) in mons]
def br(X, V): return tuple(expand(diff(V[i], x)*X[0] + diff(V[i], y)*X[1] - diff(X[i], x)*V[0] - diff(X[i], y)*V[1]) for i in range(2))
gens = [(Integer(1), Integer(0)), (Integer(0), x), (Integer(0), Integer(1))]
def higher():
    return (sum(random.randint(-3, 3)*x**a*y**b for a in range(8) for b in range(4) if 5 <= a + 2*b <= 7),
            sum(random.randint(-3, 3)*x**a*y**b for a in range(9) for b in range(5) if 6 <= a + 2*b <= 8))
bad = 0; tot = 0; tot222 = 0; bad222 = 0
for t in range(12):
    c = sorted(random.sample(range(-4, 5), 3)); l = [Rational(random.randint(1, 9), random.randint(1, 4)) for _ in range(3)]
    v = vs(c, l); h = higher(); v0 = (v[0] + h[0], v[1] + h[1])
    W0 = Matrix([jv(br(X, v0)) for X in gens]); Ws = Matrix([jv(br(X, v)) for X in gens])
    assert W0.rank() == 3 and Ws.rank() == 3
    for tr in itertools.combinations(range(15), 3):
        d = sorted(deg[i] for i in tr)
        m0 = W0.extract([0, 1, 2], list(tr)).det(); ms = Ws.extract([0, 1, 2], list(tr)).det()
        if d == [1, 2, 2] and m0 != 0:
            tot += 1; bad += (ms == 0)
        if d == [2, 2, 2] and m0 != 0:
            tot222 += 1; bad222 += (ms == 0)
    i = [mons.index((0, 0, 1)), mons.index((0, 1, 1)), mons.index((0, 3, 0))]     # y d_x, xy d_x, x^3 d_x
    assert Ws.extract([0, 1, 2], i).det() != 0
print('triples of degrees (1,2,2) complementary for v_0: %d, not complementary for v*: %d ; degrees (2,2,2): %d, not for v*: %d' % (tot, bad, tot222, bad222))
print('the triple y d_x, xy d_x, x^3 d_x was complementary in all samples')
# independence of (B): det for the same family in coordinates changed by M=(ax+ey, by)
for t in range(4):
    c = sorted(random.sample(range(-4, 5), 3)); l = [Rational(random.randint(1, 9), random.randint(1, 4)) for _ in range(3)]
    v = vs(c, l); h = higher(); v0 = (v[0] + h[0], v[1] + h[1])
    fam = [(sum(random.randint(-3, 3)*x**a*y**b for a in range(6) for b in range(3) if a + 2*b <= 6), sum(random.randint(-3, 3)*x**a*y**b for a in range(6) for b in range(3) if a + 2*b <= 6)) for _ in range(12)]
    def detB(fam, v0): return Matrix([jv(F) for F in fam] + [jv(br(X, v0)) for X in gens]).det()
    a, e, b = Rational(random.randint(1, 5), random.randint(1, 5)), Rational(random.randint(-5, 5), 3), Rational(random.choice([-3, -2, 2, 3]), 2)
    def push(F):
        s = {x: (x - e*y/b)/a, y: y/b}; P, Q = [expand(sympify(g).subs(s, simultaneous=True)) for g in F]
        return expand(a*P + e*Q), expand(b*Q)
    d1, d2 = detB(fam, v0), detB([push(F) for F in fam], push(v0))
    P2 = Poly(push(v0)[0], x, y)
    print('a=%s e=%s b=%s  det(B)=%s  after M: %s  ratio %s   (new y^2-coefficient of xdot: %s)' % (a, e, b, d1, d2, d2/d1 if d1 != 0 else None, P2.coeff_monomial(y**2)))
# estimate in 2.1, numerically: v_0 = v* + higher terms (truncated Taylor polynomials), random (alpha,g) of quasi-homogeneous size r
import numpy as np
c, l = [-1, Rational(3, 10), Rational(7, 5)], [3, 1, 4]
v = vs(c, l); h = higher(); v0 = (v[0] + h[0], v[1] + h[1])
omit = [mons.index((0, 0, 1)), mons.index((0, 1, 1)), mons.index((0, 3, 0))]
N = [i for i in range(15) if i not in omit]; w = [3 - deg[i] for i in N]
al = symbols('a1:13'); A, B_, C_ = symbols('A B C')
F = [v0[0] + sum(al[n]*x**mons[i][1]*y**mons[i][2] for n, i in enumerate(N) if mons[i][0] == 0), v0[1] + sum(al[n]*x**mons[i][1]*y**mons[i][2] for n, i in enumerate(N) if mons[i][0] == 1)]
s = {x: x - A, y: y - B_*(x - A) - C_}
G = [expand(F[0].subs(s, simultaneous=True)), None]; G[1] = expand(F[1].subs(s, simultaneous=True) + B_*G[0])
phi = lambdify(list(al) + [A, B_, C_], jv(G), 'numpy')
rng = np.random.default_rng(0); wt = np.array([3 - q for q in deg]); wa = np.array(w + [1, 1, 2])
for r in (.3, .1, .03, .01, .001):
    lo, hi = np.inf, 0
    for _ in range(4000):
        u = rng.normal(size=15); u *= rng.random(15) < .5
        if not u.any(): continue
        u /= np.sum(np.abs(u)**(1/wa)) if False else 1
        q = np.sum(np.abs(u)**(1/wa)); u = u/q**wa                      # quasi-norm one
        z = u*r**wa; val = np.array(phi(*z), float); k = np.sum(np.abs(val)**(1/wt))/r
        lo, hi = min(lo, k), max(hi, k)
    print('r=%g   |Phi|_w/|(alpha,g)|_w between %.3f and %.3f' % (r, lo, hi))
