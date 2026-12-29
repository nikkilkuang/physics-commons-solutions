#!/usr/bin/env python3
"""Computer-algebra check of two pieces of algebra of solution.md which had been checked by hand
only: the identities used in Step 2 of the proof of Proposition D.1 (Appendix D) and the
paragraph "Algebra" of the proof of Lemma 8.  sympy, exact; a few seconds.

Notation of the script: coordinates (t, phi, x1, x2) in blocks (D1), (D2) and (t, x1, x2, x3)
in block (L8); K = d/dt; in (D1), (D2) eta = d/dphi; Kf, ef are the 1-forms K-flat, eta-flat;
om is the 2-form  K-flat ^ eta-flat  (written with the letter varpi in Appendix D);
X = g(eta,eta), gKe = g(K,eta), W = g(K,eta)^2 - g(K,K) g(eta,eta).

(D1) arbitrary metric invariant under K and eta (ten arbitrary functions of x1, x2; orthogonal
     integrability is NOT assumed):
       i_eta om = gKe ef - X Kf ;
       i_eta d om = - d( gKe ef - X Kf )
                  = - d(gKe) ^ ef - gKe d ef + dX ^ Kf + X dKf ;
       for vectors u, v:  d om (u, v, eta) = (i_eta d om)(u, v), and under the constraints
       ef(u) = ef(v) = Kf(u) = 0, Kf(v) = 1 (those of gamma-dot and T in Appendix D):
       d om (u, v, eta) = dX(u) + X dKf(u, v) - gKe d ef(u, v),
       (dW ^ om)(u, v, eta) = X dW(u)                       [dW(eta) = 0 is checked as well];
       the last two are checked in exact rational arithmetic at 20 random points.
(D2) orthogonally integrable metric (g_tA = g_phiA = 0):  om = -W dt ^ dphi  and
       dW ^ om = W d om ;  control: for a metric with g_t1 != 0 the identity fails.
(D3) the differential equation:  X W' = W (X' + X A - gKe B)  implies
       (W/X)' = (A - (gKe/X) B) (W/X).
(L8) metric  -V (dt + theta)^2 + gamma  with arbitrary V, theta_i, gamma_ij (functions of x1, x2,
     x3) and an arbitrary vector field eta with t-independent components:
       mu := -g(K,eta)/V = (dt + theta)(eta) ;   g(eta,eta) = gamma(eta^,eta^) - V mu^2 ;
       W = V gamma(eta^,eta^) ;   X/W = 1/V - mu^2/gamma(eta^,eta^) ;
       Cartan's formula  d(i_eta beta) + i_eta d beta = L_eta beta  for beta = dt + theta, so
       that  d mu = - i_eta d theta  when beta is invariant under eta.
"""
import itertools, random, sys
import sympy as sp

ok = True


def report(name, expr):
    global ok
    e = sp.simplify(sp.expand(expr))
    good = (e == 0)
    ok &= good
    print('  %-74s %s' % (name, '0  (exact)' if good else 'NONZERO: %s' % str(e)[:60]))


def d1(form, X):       # exterior derivative of a 1-form (list of components) -> antisymmetric matrix
    n = len(X)
    return sp.Matrix(n, n, lambda a, b: sp.diff(form[b], X[a]) - sp.diff(form[a], X[b]))


def d2(F, X):          # exterior derivative of a 2-form (antisymmetric matrix) -> dict of components
    n = len(X)
    return {(a, b, c): sp.diff(F[b, c], X[a]) + sp.diff(F[c, a], X[b]) + sp.diff(F[a, b], X[c])
            for a in range(n) for b in range(n) for c in range(n)}


def wedge11(p, q):     # (p ^ q)_ab
    n = len(p)
    return sp.Matrix(n, n, lambda a, b: p[a] * q[b] - p[b] * q[a])


def wedge12(p, F):     # (p ^ F)_abc for a 1-form p and a 2-form F
    n = len(p)
    return {(a, b, c): p[a] * F[b, c] + p[b] * F[c, a] + p[c] * F[a, b]
            for a in range(n) for b in range(n) for c in range(n)}


t, ph, x1, x2, x3 = sp.symbols('t phi x1 x2 x3', real=True)

# ------------------------------------------------------------------ (D1)
print('(D1) arbitrary metric invariant under K = d/dt and eta = d/dphi (no orthogonal integrability)')
Xc = [t, ph, x1, x2]
names = {}
G = sp.zeros(4, 4)
for a in range(4):
    for b in range(a, 4):
        f = sp.Function('g%d%d' % (a, b))(x1, x2)
        G[a, b] = G[b, a] = f
        names[(a, b)] = f
Kf = [G[0, a] for a in range(4)]
ef = [G[1, a] for a in range(4)]
gKe, X, gKK = G[0, 1], G[1, 1], G[0, 0]
W = gKe ** 2 - gKK * X
om = wedge11(Kf, ef)
dom = d2(om, Xc)
dKf, def_ = d1(Kf, Xc), d1(ef, Xc)
dgKe = [sp.diff(gKe, c) for c in Xc]
dX = [sp.diff(X, c) for c in Xc]
dW = [sp.diff(W, c) for c in Xc]

report('i_eta om - (gKe ef - X Kf), all components',
       sum(sp.Abs(sp.expand(om[1, b] - (gKe * ef[b] - X * Kf[b]))) for b in range(4)))
beta = [gKe * ef[b] - X * Kf[b] for b in range(4)]
dbeta = d1(beta, Xc)
report('i_eta d om + d(gKe ef - X Kf), all components',
       sum(sp.Abs(sp.expand(dom[(1, b, c)] + dbeta[b, c])) for b in range(4) for c in range(4)))
rhs = -wedge11(dgKe, ef) - gKe * def_ + wedge11(dX, Kf) + X * dKf
report('i_eta d om - (-d gKe^ef - gKe d ef + dX^Kf + X dKf), all components',
       sum(sp.Abs(sp.expand(dom[(1, b, c)] - rhs[b, c])) for b in range(4) for c in range(4)))
report('dW(eta) and dX(eta)', sp.Abs(dW[1]) + sp.Abs(dX[1]))

# general vectors u, v: cyclic rearrangement
u = sp.symbols('u0:4', real=True)
v = sp.symbols('v0:4', real=True)
dom_uve = sum(dom[(a, b, 1)] * u[a] * v[b] for a in range(4) for b in range(4))
ieta_uv = sum(dom[(1, a, b)] * u[a] * v[b] for a in range(4) for b in range(4))
report('d om(u, v, eta) - (i_eta d om)(u, v) for arbitrary u, v', dom_uve - ieta_uv)

# constrained vectors, exact rational arithmetic at random points
random.seed(20261227)
funcs = [names[k] for k in sorted(names)]
ders = [sp.Derivative(f, c) for f in funcs for c in (x1, x2)]
Kf_u = sum(Kf[a] * u[a] for a in range(4)); ef_u = sum(ef[a] * u[a] for a in range(4))
Kf_v = sum(Kf[a] * v[a] for a in range(4)); ef_v = sum(ef[a] * v[a] for a in range(4))
dKf_uv = sum(dKf[a, b] * u[a] * v[b] for a in range(4) for b in range(4))
def_uv = sum(def_[a, b] * u[a] * v[b] for a in range(4) for b in range(4))
dX_u = sum(dX[a] * u[a] for a in range(4))
dW_u = sum(dW[a] * u[a] for a in range(4))
dWom = wedge12(dW, om)
dWom_uve = sum(dWom[(a, b, 1)] * u[a] * v[b] for a in range(4) for b in range(4))
E1 = dom_uve - (dX_u + X * dKf_uv - gKe * def_uv)
E2 = dWom_uve - X * dW_u
npts, worst, used = 20, 0, 0
nz1 = nz2 = nzc = nzt = 0    # non-vacuity: how often the two left-hand sides, a control and the dropped term are non-zero
while used < npts:
    val = {}
    for dsym in ders:
        val[dsym] = sp.Rational(random.randint(-9, 9), random.randint(1, 7))
    for f in funcs:
        val[f] = sp.Rational(random.randint(-9, 9), random.randint(1, 7))
    num = lambda e: e.subs(val)                                          # derivatives first: dict order
    w_num = num(W)
    if w_num == 0:
        continue
    # u: u2, u3 free; solve Kf(u) = 0, ef(u) = 0 for u0, u1.  v: v2, v3 free; Kf(v) = 1, ef(v) = 0.
    free = {u[2]: sp.Rational(random.randint(-9, 9), 5), u[3]: sp.Rational(random.randint(-9, 9), 4),
            v[2]: sp.Rational(random.randint(-9, 9), 3), v[3]: sp.Rational(random.randint(-9, 9), 7)}
    solu = sp.solve([num(Kf_u).subs(free), num(ef_u).subs(free)], [u[0], u[1]], dict=True)[0]
    solv = sp.solve([num(Kf_v).subs(free) - 1, num(ef_v).subs(free)], [v[0], v[1]], dict=True)[0]
    full = dict(free); full.update(solu); full.update(solv)
    e1 = num(E1).subs(full); e2 = num(E2).subs(full)
    chk = [num(Kf_u).subs(full), num(ef_u).subs(full), num(Kf_v).subs(full) - 1, num(ef_v).subs(full)]
    assert all(c == 0 for c in chk)
    worst = max(worst, abs(e1), abs(e2))
    nz1 += (num(dom_uve).subs(full) != 0)
    nz2 += (num(dWom_uve).subs(full) != 0)
    nzc += (num(dom_uve - (dX_u + X * dKf_uv)).subs(full) != 0)          # control: last term dropped
    nzt += (num(gKe * def_uv).subs(full) != 0)                           # the dropped term itself
    used += 1
good = (worst == 0)
ok &= good
print('  %-74s %s' % ('constrained u, v at %d random rational points: d om(u,v,eta) - (dX(u) +' % npts, ''))
print('  %-74s %s' % ('   X dKf(u,v) - gKe d ef(u,v))  and  (dW^om)(u,v,eta) - X dW(u)',
                      '0  (exact)' if good else 'NONZERO, max %s' % worst))
good = (nz1 >= npts // 2 and nz2 >= npts // 2 and nzc == nzt and nzc >= npts // 2)
ok &= good
print('  %-74s %s' % ('   non-vacuity: the two left-hand sides are non-zero at %d and %d of the %d points;' % (nz1, nz2, npts), ''))
print('  %-74s %s' % ('   control: with the term gKe d ef(u,v) dropped the first difference is non-zero', ''))
print('  %-74s %s' % ('   at %d points, the %d points at which that term is non-zero' % (nzc, nzt),
                      'as it should be' if good else 'UNEXPECTED'))

# ------------------------------------------------------------------ (D2)
print('(D2) orthogonally integrable metric')
a_, b_, c_, h11, h12, h22, k_ = [sp.Function(n)(x1, x2) for n in ('gtt', 'gtp', 'gpp', 'h11', 'h12', 'h22', 'gt1')]
G2 = sp.Matrix([[a_, b_, 0, 0], [b_, c_, 0, 0], [0, 0, h11, h12], [0, 0, h12, h22]])
Kf2 = [G2[0, i] for i in range(4)]; ef2 = [G2[1, i] for i in range(4)]
W2 = b_ ** 2 - a_ * c_
om2 = wedge11(Kf2, ef2)
target = sp.zeros(4, 4); target[0, 1] = -W2; target[1, 0] = W2
report('om + W dt^dphi, all components', sum(sp.Abs(sp.expand(om2[i, j] - target[i, j])) for i in range(4) for j in range(4)))
dom2 = d2(om2, Xc)
dW2 = [sp.diff(W2, c) for c in Xc]
lhs = wedge12(dW2, om2)
report('dW^om - W d om, all components',
       sum(sp.Abs(sp.expand(lhs[key] - W2 * dom2[key])) for key in lhs))
# control: g_t1 != 0
G3 = G2.copy(); G3[0, 2] = G3[2, 0] = k_
Kf3 = [G3[0, i] for i in range(4)]; ef3 = [G3[1, i] for i in range(4)]
om3 = wedge11(Kf3, ef3); dom3 = d2(om3, Xc)
W3 = G3[0, 1] ** 2 - G3[0, 0] * G3[1, 1]
dW3 = [sp.diff(W3, c) for c in Xc]
lhs3 = wedge12(dW3, om3)
ctrl = sp.simplify(sum(sp.Abs(sp.expand(lhs3[key] - W3 * dom3[key])) for key in lhs3))
good = (ctrl != 0)
ok &= good
print('  %-74s %s' % ('control: the same with g_t1 != 0 (not orthogonally integrable)',
                      'nonzero, as it should be' if good else 'ZERO ?'))

# ------------------------------------------------------------------ (D3)
print('(D3) the differential equation for W/X')
s = sp.symbols('s', real=True)
Ws, Xs, As, Bs, gs = [sp.Function(n)(s) for n in ('W', 'X', 'A', 'B', 'gKe')]
Wp = Ws * (sp.diff(Xs, s) + Xs * As - gs * Bs) / Xs        # from  X W' = W (X' + X A - gKe B)
expr = (Wp * Xs - Ws * sp.diff(Xs, s)) / Xs ** 2 - (As - gs / Xs * Bs) * Ws / Xs
report("(W/X)' - (A - (gKe/X) B)(W/X)  given  X W' = W (X' + X A - gKe B)", expr)

# ------------------------------------------------------------------ (L8)
print('(L8) the paragraph "Algebra" of the proof of Lemma 8')
Y = [t, x1, x2, x3]
V = sp.Function('V')(x1, x2, x3)
th = [sp.Function('th%d' % i)(x1, x2, x3) for i in (1, 2, 3)]
gam = sp.zeros(3, 3)
for i in range(3):
    for j in range(i, 3):
        gam[i, j] = gam[j, i] = sp.Function('gam%d%d' % (i + 1, j + 1))(x1, x2, x3)
bet = [sp.Integer(1)] + th                                    # dt + theta
G8 = sp.Matrix(4, 4, lambda a, b: -V * bet[a] * bet[b] + (gam[a - 1, b - 1] if a and b else 0))
eta = [sp.Function('eta%d' % i)(x1, x2, x3) for i in range(4)]   # (eta^t, eta^1, eta^2, eta^3)
gKe8 = sum(G8[0, b] * eta[b] for b in range(4))
gKK8 = G8[0, 0]
X8 = sum(G8[a, b] * eta[a] * eta[b] for a in range(4) for b in range(4))
mu = sum(bet[a] * eta[a] for a in range(4))
gee = sum(gam[i, j] * eta[i + 1] * eta[j + 1] for i in range(3) for j in range(3))
W8 = gKe8 ** 2 - gKK8 * X8
report('g(K,K) + V', gKK8 + V)
report('-g(K,eta)/V - (dt + theta)(eta)', -gKe8 / V - mu)
report('g(eta,eta) - (gamma(eta^,eta^) - V mu^2)', X8 - (gee - V * mu ** 2))
report('W - V gamma(eta^,eta^)', W8 - V * gee)
report('X/W - (1/V - mu^2/gamma(eta^,eta^))', X8 / (V * gee) - (1 / V - mu ** 2 / gee))
# Cartan: d(i_eta beta) + i_eta d beta = L_eta beta
dbet = d1(bet, Y)
cart = [sp.diff(mu, Y[a]) + sum(eta[b] * dbet[b, a] for b in range(4))
        - (sum(eta[b] * sp.diff(bet[a], Y[b]) for b in range(4)) + sum(bet[b] * sp.diff(eta[b], Y[a]) for b in range(4)))
        for a in range(4)]
report('d(i_eta beta) + i_eta d beta - L_eta beta,  beta = dt + theta', sum(sp.Abs(sp.expand(c)) for c in cart))
report('d beta - d theta (the 2-form has no t-components)', sum(sp.Abs(dbet[0, a]) for a in range(4)))

print()
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
