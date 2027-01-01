#!/usr/bin/env python3
"""check20: the divergence identity of Lemma 16.4 (purely electric horizons, Killing field with zeros), from the data file
electric_u1/certificate.json.

Only the Python standard library is used, and all numbers are exact rational numbers; there is no floating-point
arithmetic in any test. Polynomials in n, n~, a, a~, v, v~, r2, r4 (~ = complex conjugate, r2 = 1/psi, r4 = 1/psi^2) are
dictionaries {exponents: coefficient}. The program is independent of the programs that found the certificate.

  1. structure equations (16.9) with delta = 0 (typed in below), rewritten for v = a + 2u;
  2. the current num (the 1-form K of (16.13)) and the polynomial P = M^3 D^3 div(W') / (V^2 psi^5 Q^s) of (16.14), by the product rule (16.15);
  3. P = sum over the blocks of z^+ G z, comparison of all coefficients, with r2 and r4 as independent variables;
  4. every G is positive definite: all leading principal minors are positive (fraction-free elimination in integers);
  5. n r2^6 and Theta r2^5 are among the components of z;
  6. controls: changed certificates are rejected;
  7. a second computation of div(W') from the metric V^2 dphi^2 + exp(2 lam)(dx^2+dy^2), by exact Taylor expansions at random points;
  8. the 2009 family, for both Killing fields with zeros (p and u are parallel, so w = 0): the equations (16.2) for the Laplacians of psi and V,
     n = 0, Theta = 0, Q constant; the relation of Remark 1.
Usage: check20_electric_certificate.py [other certificate file].  Exit status 0 if and only if everything is as expected.
"""
import json
import os
import random
import sys
import time
from fractions import Fraction as Q
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))
t00 = time.time()
ok = True


def need(condition, text):
    """a condition of the program itself; it stops if it is violated (also under python -O)"""
    if not condition:
        print('WRONG ' + text)
        sys.exit(1)


def report(name, good):
    global ok
    ok = ok and bool(good)
    print(('OK    ' if good else 'WRONG ') + name + '   [%.0f s]' % (time.time() - t00), flush=True)


# ------------------------------------------------------------------------------------------------ polynomials
# exponents packed in one integer, 6 bits per variable; order: n n~ a a~ v v~ r2 r4
B = 6
VAR = {x: 1 << (B*i) for i, x in enumerate(('n', 'nb', 'a', 'ab', 'v', 'vb', 'r2', 'r4'))}
MASK = (1 << B) - 1


def expo(k, i):
    return (k >> (B*i)) & MASK


def bar(k):
    """exponents of the complex conjugate"""
    r = k >> (6*B) << (6*B)
    for i in (0, 2, 4):
        r |= expo(k, i) << (B*(i + 1)) | expo(k, i + 1) << (B*i)
    return r


def const(c):
    return {0: Q(c)}


def var(x):
    return {VAR[x]: Q(1)}


def add(*ps):
    r = {}
    for p in ps:
        for k, c in p.items():
            r[k] = r.get(k, 0) + c
    return {k: c for k, c in r.items() if c}


def scale(c, p):
    c = Q(c)
    return {k: c*x for k, x in p.items()} if c else {}


def mul(*ps):
    r = ps[0]
    for p in ps[1:]:
        t = {}
        if len(p) > len(r):
            p, r = r, p
        for k, c in p.items():
            for l, d in r.items():
                t[k + l] = t.get(k + l, 0) + c*d
        r = {k: c for k, c in t.items() if c}
    return r


def conj(p):
    return {bar(k): c for k, c in p.items()}


def realpart(p):
    return scale(Q(1, 2), add(p, conj(p)))


def power(p, e):
    r = const(1)
    for _ in range(e):
        r = mul(r, p)
    return r


# ------------------------------------------------------------------------------------------------ 1. structure equations
n, nb, a, ab, v, vb = (var(x) for x in ('n', 'nb', 'a', 'ab', 'v', 'vb'))
sig, sig2 = {2*VAR['r2']: Q(1)}, {2*VAR['r4']: Q(1)}                      # sigma = r2^2, sigma^2 = r4^2 (independent variables)
u = scale(Q(1, 2), add(v, scale(-1, a)))
ub = conj(u)
w = scale(Q(1, 2), add(mul(a, ub), scale(-1, mul(ab, u))))
aa, uu, rau = mul(a, ab), mul(u, ub), realpart(mul(a, ub))
# (16.8) with delta = 0
Phi = add(mul(sig2, add(u, scale(Q(1, 2), a))), scale(-1, mul(sig, u)), scale(-1, mul(uu, a)), scale(2, mul(rau, a)), scale(-3, mul(aa, u)), scale(-1, mul(rau, u)))
# (16.9) with delta = 0:   d = nabla_1 - i nabla_2,  db = nabla_1 + i nabla_2
d_a = add(scale(2, n), mul(a, u), scale(-1, mul(a, a)))
db_a = add(sig2, scale(-1, sig), scale(-2, aa), scale(-1, rau))
d_u = add(scale(-4, n), scale(-2, mul(a, u)), scale(-1, mul(u, u)))
db_u = add(scale(Q(-1, 2), sig2), scale(-2, rau), scale(-1, uu))
db_n = add(scale(-1, mul(add(ab, scale(Q(1, 2), ub)), n)), scale(Q(-3, 4), Phi), scale(Q(-1, 2), mul(w, u)), scale(Q(3, 2), mul(w, a)))
# db of the variables; db(a~) = conj(d a); db(n~) = conj(d n) is not determined by the equations
DB = {0: db_n, 2: db_a, 3: conj(d_a), 4: add(db_a, scale(2, db_u)), 5: conj(add(d_a, scale(2, d_u))),
      6: {VAR['r2'] + VAR['ab']: Q(-1)}, 7: {VAR['r4'] + VAR['ab']: Q(-2)}}


def dbar(p):
    """db of a polynomial without n~ (product rule)"""
    r = {}
    for k, c in p.items():
        need(expo(k, 1) == 0, 'the derivative of n~ in the direction db is not known')
        for i, q in DB.items():
            e = expo(k, i)
            if e:
                k0 = k - (1 << (B*i))
                for l, x in q.items():
                    r[k0 + l] = r.get(k0 + l, 0) + e*c*x
    return {k: c for k, c in r.items() if c}


Theta = add(mul(v, add(sig2, scale(-2, mul(ab, u)))), scale(-2, mul(sig, u)))
M = add(mul(v, vb), sig)
report('w M = (v~ Theta - v Theta~)/4', mul(w, M) == scale(Q(1, 4), add(mul(vb, Theta), scale(-1, mul(v, conj(Theta))))))
report('db w from (16.9) agrees with the product rule for w = (a u~ - a~ u)/2', add(
    scale(Q(1, 2), add(mul(db_a, ub), mul(a, conj(d_u)), scale(-1, mul(conj(d_a), u)), scale(-1, mul(ab, db_u)))),
    mul(add(scale(2, a), u), nb), scale(Q(-1, 2), conj(Phi)), mul(add(ab, ub), w)) == {})
DEF = {'n': n, 'T': Theta, 'Tb': conj(Theta), 'F': Phi, 'Fb': conj(Phi), 'w': w}
WEIGHT = {'n': 2, 'T': 1, 'Tb': -1, 'F': 1, 'Fb': -1, 'w': 0}


def weight(k):
    return 2*(expo(k, 0) - expo(k, 1)) + expo(k, 2) - expo(k, 3) + expo(k, 4) - expo(k, 5)


def mono(e):
    """a^e0 a~^e1 v^e2 v~^e3 r2^e4 r4^e5"""
    need(len(e) == 6 and min(e) >= 0 and max(e) < MASK, 'exponents')
    return sum(x << (B*(i + 2)) for i, x in enumerate(e))


def shift(p, k, c):
    return {l + k: c*x for l, x in p.items()}


# ------------------------------------------------------------------------------------------------ 2. the current
with open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'electric_u1', 'certificate.json')) as fh:
    cert = json.load(fh)
s, m, kk, mu, ell = Q(cert['s']), cert['m'], cert['k'], Q(cert['mu']), Q(cert['l'])
report('exponents and denominator as in the text: s = 17/16, m = k = 2, mu = 3, l = 16', (s, m, kk, mu, ell) == (Q(17, 16), 2, 2, 3, 16))
DD = add(mul(v, vb), scale(mu, add(mul(a, vb), mul(ab, v))), scale(ell, add(aa, sig, sig2)))
J_lin = scale(-1, add(mul(n, vb), scale(Q(3, 2), mul(w, v))))


def current(cs):
    """num = J_lin M^m D^k + sum of c * defect * defect * monomial"""
    r = dict(mul(J_lin, power(M, m), power(DD, kk)))
    for x, y, e, c in cs:
        for l, q in shift(mul(DEF[x], DEF[y]), mono(e), Q(c)).items():
            r[l] = r.get(l, 0) + q
    return {k: c for k, c in r.items() if c}


num = current(cert['currents'])
report('num: %d currents, %d terms, every term has weight 1 and no factor n~, n^3' % (len(cert['currents']), len(num)), all(weight(k) == 1 and expo(k, 1) == 0 and expo(k, 0) <= 2 for k in num))
# behaviour at the zeros of K: with u = O(1/r), n = O(1/r), a, r2, r4 = O(1) the terms linear in the defects are O(r^-10), the others O(r^-9)
GROW = {'n': 1, 'T': 2, 'Tb': 2, 'F': 2, 'Fb': 2, 'w': 1}
deg = lambda k: expo(k, 2) + expo(k, 3) + expo(k, 4) + expo(k, 5)
hi = {x: max(expo(k, 4) + expo(k, 5) + expo(k, 0) + expo(k, 1) for k in p) for x, p in DEF.items()}
DEGREE = {'n': 2, 'T': 3, 'Tb': 3, 'F': 3, 'Fb': 3, 'w': 2}
report('every product in the list: weight 1, degree 11, even powers of r2 and r4, not n n', all(DEGREE[x] + DEGREE[y] + sum(e) == 11 and WEIGHT[x] + WEIGHT[y] + weight(mono(e)) == 1 and e[4] % 2 == e[5] % 2 == 0 and (x, y) != ('n', 'n') for x, y, e, c in cert['currents']))
report('growth of the currents at the zeros of K: every quadratic term at most (1/r)^9', all(GROW[x] + GROW[y] + e[2] + e[3] <= 9 for x, y, e, c in cert['currents']) and all(GROW[x] >= hi[x] for x in hi))


def divergence(nu):
    """P = Re[ M D db(nu) + ( M D (3u~+5a~) - m D db(M) - k M db(D) + s D M db(ln Q) ) nu ],  Q = V^2 psi^3 M"""
    dM, dD = dbar(M), dbar(DD)
    MdQ = add(dM, mul(M, add(scale(2, ub), scale(3, ab))))
    f = add(mul(M, DD, add(scale(3, ub), scale(5, ab))), scale(-m, mul(DD, dM)), scale(-kk, mul(M, dD)), scale(s, mul(DD, MdQ)))
    return realpart(add(mul(M, DD, dbar(nu)), mul(f, nu)))


report('M db(ln Q) = -6 conj(n v~ - w v/2)', add(dbar(M), mul(M, add(scale(2, ub), scale(3, ab))), scale(6, conj(add(mul(n, vb), scale(Q(-1, 2), mul(w, v)))))) == {})
P = divergence(num)
report('P computed: %d terms of weight 0' % len(P), all(weight(k) == 0 for k in P))

# ------------------------------------------------------------------------------------------------ 3. the sum of squares
E50 = 2**50


def entry(t):
    return Q(t) if '/' in t else Q(int(t), E50)


blocks = []
for b in cert['blocks']:
    zz = []
    for sc, terms in zip(b['scale'], b['z']):
        zz.append(add(*[shift(DEF[x], mono(e), Q(c)*Q(2)**sc) for x, e, c in terms]))
    G = [[entry(t) for t in row.split()] for row in b['G']]
    N = len(zz)
    need(len(G) == N and all(len(G[i]) == i + 1 for i in range(N)) and len(b['scale']) == len(b['z']), 'format of a block')
    wts = all(DEGREE[x] + sum(e) == 8 for terms in b['z'] for x, e, c in terms) and all(weight(k) == b['weight'] and (expo(k, 6) % 2, expo(k, 7) % 2) == tuple(b['parity']) for p in zz for k in p)
    blocks.append((zz, [[G[max(i, j)][min(i, j)] for j in range(N)] for i in range(N)], wts))
report('certificate: %d blocks, sizes %s, %d matrix entries; the components of z have degree 8 and the weight of their block' % (len(blocks), ' '.join(str(len(z)) for z, _, _ in blocks), sum(len(z)*(len(z) + 1)//2 for z, _, _ in blocks)), all(b[2] for b in blocks))


def integers(z, G):
    """common denominators:  z = Z/dz,  G = I/dg  with integers Z, I"""
    dz = lcm(*[c.denominator for p in z for c in p.values()])
    dg = lcm(*[c.denominator for r in G for c in r])
    return [{k: int(c*dz) for k, c in p.items()} for p in z], dz, [[int(c*dg) for c in r] for r in G], dg


def gram(z, G):
    """sum_ij G_ij z_i conj(z_j), exact"""
    Z, dz, I, dg = integers(z, G)
    r = {}
    for j, zj in enumerate(Z):
        t = {}
        for i, zi in enumerate(Z):
            g = I[i][j]
            if g:
                for k, c in zi.items():
                    t[k] = t.get(k, 0) + g*c
        for k, c in zj.items():
            kb = bar(k)
            for l, d in t.items():
                r[kb + l] = r.get(kb + l, 0) + c*d
    return {k: Q(c, dz*dz*dg) for k, c in r.items() if c}


parts = [gram(z, G) for z, G, _ in blocks]
total = add(*parts)
report('P = sum of z^+ G z, all %d coefficients' % len(set(P) | set(total)), P == total)


# ------------------------------------------------------------------------------------------------ 4. positivity
def positive(G):
    """Sylvester: all leading principal minors of the integer matrix dg*G are positive (Bareiss elimination)"""
    dg = lcm(*[c.denominator for r in G for c in r])
    A = [[int(c*dg) for c in r] for r in G]
    N, prev = len(A), 1
    for p in range(N):
        d = A[p][p]
        if d <= 0:
            return False
        rp = A[p]
        for i in range(p + 1, N):
            ri, f = A[i], A[i][p]
            for j in range(p + 1, i + 1):
                ri[j], rem = divmod(d*ri[j] - f*A[j][p], prev)
                need(rem == 0, 'Bareiss elimination: division with remainder')
        prev = d
    return True


need(all(G[i][j] == G[j][i] for _, G, _ in blocks for i in range(len(G)) for j in range(i)), 'symmetry')
report('all %d matrices are positive definite' % len(blocks), all([positive(G) for _, G, _ in blocks]))

# ------------------------------------------------------------------------------------------------ 5. what P = 0 implies
comps = [p for z, _, _ in blocks for p in z]
prop = lambda p, q: len(p) == len(q) and set(p) == set(q) and len({p[k]/q[k] for k in p}) == 1
report('n r2^6 and Theta r2^5 are (up to constant factors) components of z', any(prop(p, shift(n, 6*VAR['r2'], 1)) for p in comps) and any(prop(p, shift(Theta, 5*VAR['r2'], 1)) for p in comps))
report('D = |v+3a|^2 + 7|a|^2 + 16(sigma+sigma^2)', DD == add(mul(add(v, scale(3, a)), add(vb, scale(3, ab))), scale(7, aa), scale(16, add(sig, sig2))))

# ------------------------------------------------------------------------------------------------ 6. controls
z0, G0, _ = blocks[3]
G1 = [list(r) for r in G0]
G1[2][2] += Q(1, E50)
report('control: one matrix entry changed by 2^-50 is detected', add(*(parts[:3] + [gram(z0, G1)] + parts[4:])) != P)
c2 = [list(c) for c in cert['currents']]
c2[0][3] = str(Q(c2[0][3]) + Q(1, 2**20))
report('control: one coefficient of the current changed by 2^-20 is detected', divergence(current(c2)) != P)
G1 = [list(r) for r in G0]
G1[5][5] = -G1[5][5]
report('control: a matrix with a negative diagonal entry is rejected', not positive(G1))
G1 = [list(r) for r in G0]
G1[5][4] = G1[4][5] = (G0[4][4] + G0[5][5])/2 + Q(1, E50)
report('control: a matrix with positive diagonal entries that is not positive definite is rejected', all(G1[i][i] > 0 for i in range(len(G1))) and not positive(G1))

# ------------------------------------------------------------------------------------------------ 7. div(W') from the metric
# Taylor polynomials in (x,y) up to total degree 3: {(i,j): rational}
DEG = 3


def tadd(*ps):
    r = {}
    for p in ps:
        for k, c in p.items():
            r[k] = r.get(k, 0) + c
    return r


def tscale(c, p):
    return {k: c*x for k, x in p.items()}


def tmul(*ps):
    r = ps[0]
    for p in ps[1:]:
        t = {}
        for (i, j), c in r.items():
            for (l, q), d in p.items():
                if i + j + l + q <= DEG:
                    t[i + l, j + q] = t.get((i + l, j + q), 0) + c*d
        r = t
    return r


def tinv(p):
    """1/p"""
    p0 = p[0, 0]
    e = {k: -c/p0 for k, c in p.items() if k != (0, 0)}
    r, t = {(0, 0): Q(1)}, {(0, 0): Q(1)}
    for _ in range(DEG):
        t = tmul(t, e)
        r = tadd(r, t)
    return tscale(1/p0, r)


def texp(p):
    """exp(p), p(0) = 0"""
    need(p.get((0, 0), 0) == 0, 'exp of a series with a constant term')
    r, t = {(0, 0): Q(1)}, {(0, 0): Q(1)}
    for i in range(1, DEG + 1):
        t = tscale(Q(1, i), tmul(t, p))
        r = tadd(r, t)
    return r


def dx(p, i):
    """derivative with respect to x (i = 1) or y (i = 2); i = 0 is phi"""
    if i == 0:
        return {}
    return {(k[0] - 1, k[1]) if i == 1 else (k[0], k[1] - 1): c*k[i - 1] for k, c in p.items() if k[i - 1]}


at0 = lambda p: p.get((0, 0), Q(0))
one = {(0, 0): Q(1)}


def field_equations(psi, V, lam):
    """left minus right sides of (1.8) (up to first order) and (1.9) (at the origin), A = 0, e = 1, Gamma = psi^2, from the general 3-dimensional formulas"""
    E = texp(tscale(2, lam))
    g = [[tmul(V, V), {}, {}], [{}, E, {}], [{}, {}, E]]
    gi = [[tinv(tmul(V, V)), {}, {}], [{}, tinv(E), {}], [{}, {}, tinv(E)]]
    Ga = [[[tscale(Q(1, 2), tadd(*[tmul(gi[i][l], tadd(dx(g[l][j], k), dx(g[l][k], j), tscale(-1, dx(g[j][k], l)))) for l in range(3)])) for k in range(3)] for j in range(3)] for i in range(3)]
    ric = lambda j, k: tadd(*[t for i in range(3) for t in [dx(Ga[i][j][k], i), tscale(-1, dx(Ga[i][j][i], k))]
                              + [t for l in range(3) for t in (tmul(Ga[i][i][l], Ga[l][j][k]), tscale(-1, tmul(Ga[i][k][l], Ga[l][j][i])))]])
    f = tmul(psi, psi)
    fi = tinv(f)
    hess = lambda j, k: tadd(dx(dx(f, j), k), *[tscale(-1, tmul(Ga[i][j][k], dx(f, i))) for i in range(3)])
    e8 = tadd(*[tmul(gi[i][i], hess(i, i)) for i in range(3)], {(0, 0): Q(2)}, tscale(-2, fi))
    e9 = [at0(tadd(ric(j, k), tscale(-1, tmul(hess(j, k), fi)), tscale(Q(1, 2), tmul(dx(f, j), dx(f, k), fi, fi)), tscale(Q(-1, 2), tmul(g[j][k], fi, fi)))) for j in range(3) for k in range(3)]
    return [e8.get(k, 0) for k in ((0, 0), (1, 0), (0, 1))] + e9


class Dual:
    """complex number with its two first derivatives; each a pair (re, im) of rationals"""
    def __init__(z, *c): z.c = c
    def __add__(z, t): return Dual(*[(p[0] + q[0], p[1] + q[1]) for p, q in zip(z.c, t.c)])
    def __mul__(z, t):
        m2 = lambda p, q: (p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0])
        p0, q0 = z.c[0], t.c[0]
        s2 = lambda p, q: (p[0] + q[0], p[1] + q[1])
        return Dual(m2(p0, q0), s2(m2(z.c[1], q0), m2(p0, t.c[1])), s2(m2(z.c[2], q0), m2(p0, t.c[2])))
    def bar(z): return Dual(*[(p[0], -p[1]) for p in z.c])


def dual(re, im=None):
    """re - i im for two Taylor polynomials"""
    im = im or {}
    return Dual(*[(re.get(k, Q(0)), -im.get(k, Q(0))) for k in ((0, 0), (1, 0), (0, 1))])


def evaluate(p, vals):
    """value of a polynomial; vals: Dual numbers for the 8 variables"""
    pw = []
    for i, z in enumerate(vals):
        t = [Dual((Q(1), Q(0)), (Q(0), Q(0)), (Q(0), Q(0)))]
        for _ in range(max([expo(k, i) for k in p] + [0])):
            t.append(t[-1]*z)
        pw.append(t)
    r = Dual(*[(Q(0), Q(0))]*3)
    for k, c in p.items():
        t = Dual((c, Q(0)), (Q(0), Q(0)), (Q(0), Q(0)))
        for i in range(8):
            if expo(k, i):
                t = t*pw[i][expo(k, i)]
        r = r + t
    return r


def metric_test(rng):
    rnd = lambda: Q(rng.randint(-40, 40), rng.randint(5, 30))
    ps0, V0 = Q(rng.randint(10, 40), 20), Q(rng.randint(10, 40), 20)
    p1, p2, v1, v2, h1, h2, t1, t2, l1, l2 = [rnd() for _ in range(10)]                  # v_i = d_i V;  h = trace-free Hessian of psi;  t, l: free third derivatives of psi, second derivatives of lam
    X, S, U = p1*p1 + p2*p2, (p1*v1 + p2*v2)/V0, (v1*v1 + v2*v2)/V0**2
    Dh = (1/ps0**2 - 1 - X)/ps0
    lp, lV, Kg = Dh - S, V0*(-2*S/ps0 - 1/(2*ps0**4)), (Dh - 2*S)/ps0 + 1/(4*ps0**4)     # (16.2), delta = 0
    psi = {(0, 0): ps0, (1, 0): p1, (0, 1): p2, (2, 0): (lp/2 + h1)/2, (0, 2): (lp/2 - h1)/2, (1, 1): h2}
    V = {(0, 0): V0, (1, 0): v1, (0, 1): v2, (2, 0): (lV/2 - 2*V0/ps0*h1)/2, (0, 2): (lV/2 + 2*V0/ps0*h1)/2, (1, 1): -2*V0/ps0*h2}
    lam = {(2, 0): (-Kg/2 + l1)/2, (0, 2): (-Kg/2 - l1)/2, (1, 1): l2}
    Vi, psii = tinv(V), tinv(psi)
    # third derivatives of psi from the first derivatives of psi_xx + psi_yy = exp(2 lam) (D - S)
    Em = texp(tscale(-2, lam))
    gr = lambda f, h: tmul(Em, tadd(tmul(dx(f, 1), dx(h, 1)), tmul(dx(f, 2), dx(h, 2))))
    F = tmul(texp(tscale(2, lam)), tadd(tmul(psii, tadd(tmul(psii, psii), tscale(-1, one), tscale(-1, gr(psi, psi)))), tscale(-1, tmul(Vi, gr(psi, V)))))
    psi.update({(1, 2): t1/2, (3, 0): (F[1, 0] - t1)/6, (2, 1): t2/2, (0, 3): (F[0, 1] - t2)/6})
    fe = field_equations(psi, V, lam)
    # frame exp(lam)(dx, dy);  a = d ln psi, u = d ln V, N = (Hess psi - p.u)^o, omega = p1 u2 - p2 u1
    em = texp(tscale(-1, lam))
    px, py, ux, uy, lx, ly = dx(psi, 1), dx(psi, 2), tmul(Vi, dx(V, 1)), tmul(Vi, dx(V, 2)), dx(lam, 1), dx(lam, 2)
    Hd = tadd(tscale(Q(1, 2), tadd(dx(px, 1), tscale(-1, dx(py, 2)))), tscale(-1, tmul(lx, px)), tmul(ly, py))
    Hm = tadd(dx(px, 2), tscale(-1, tmul(ly, px)), tscale(-1, tmul(lx, py)))
    N1 = tmul(Em, tadd(Hd, tscale(Q(-1, 2), tadd(tmul(px, ux), tscale(-1, tmul(py, uy))))))
    N2 = tmul(Em, tadd(Hm, tscale(Q(-1, 2), tadd(tmul(px, uy), tmul(py, ux)))))
    za, zu, zn = dual(tmul(psii, em, px), tmul(psii, em, py)), dual(tmul(em, ux), tmul(em, uy)), dual(tmul(psii, N1), tmul(psii, N2))
    zv = za + zu + zu
    vals = [zn, zn.bar(), za, za.bar(), zv, zv.bar(), dual(psii), dual(tmul(psii, psii))]
    # W = V^2 psi^5 Q^s M^-2 D^-2 num;  divergence  V^-1 [ d_x( V exp(lam) W_1 ) + d_y( V exp(lam) W_2 ) ],  num = W_1 - i W_2 up to the factor; Q^s enters by its logarithmic derivative
    J, mm, dd, qq = (evaluate(p, vals) for p in (num, M, DD, M))
    lg = lambda f, i: dx(f, i).get((0, 0), Q(0))/at0(f)
    res = Q(0)
    for i in (1, 2):
        dl = 3*lg(V, i) + 5*lg(psi, i) + s*(2*lg(V, i) + 3*lg(psi, i) + qq.c[i][0]/qq.c[0][0]) - m*mm.c[i][0]/mm.c[0][0] - kk*dd.c[i][0]/dd.c[0][0]
        comp = (lambda z: z[0]) if i == 1 else (lambda z: -z[1])
        res += comp(J.c[i]) + dl*comp(J.c[0])
    pv = evaluate(P, vals).c[0]
    return all(x == 0 for x in fe), pv[1] == 0 and res*mm.c[0][0]*dd.c[0][0] == pv[0], float(pv[0])


rng = random.Random(20270101)
tests = [metric_test(rng) for _ in range(8)]
report('metric: the field equations (1.8), (1.9) hold at 8 random points', all(t[0] for t in tests))
report("metric: div(W') computed from the metric = V^2 psi^5 Q^s P/(M^3 D^3) at these points, exactly; P = " + ' '.join('%.3g' % t[2] for t in tests), all(t[1] and t[2] > 0 for t in tests))

# ------------------------------------------------------------------------------------------------ 8. the 2009 family
# coordinate z = psi in [c, b], c = 1/b;  |dpsi|^2 = X = (b-z)(z-c)/z^2;  orthogonal Killing fields with |K_1|^2 = const (b-z)/z and |K_2|^2 = const (z-c)/z
# K = K_1 or K_2, V = |K|;  L = d ln V/dz, L2 the same for the other field;  p = X^(1/2), u = X^(1/2) L are parallel, so w = 0
fam = []
for t in range(40):
    b = Q(rng.randint(11, 60), 10)
    c = 1/b
    z = c + (b - c)*Q(rng.randint(1, 99), 100)
    X, dX = (b - z)*(z - c)/z**2, ((b + c - 2*z)*z - 2*(b - z)*(z - c))/z**3
    La, dLa = -(1/(b - z) + 1/z)/2, -(1/(b - z)**2 - 1/z**2)/2
    Lb, dLb = (1/(z - c) - 1/z)/2, -(1/(z - c)**2 - 1/z**2)/2
    L, dL, L2, V2 = (La, dLa, Lb, (b - z)/z) if t % 2 == 0 else (Lb, dLb, La, (z - c)/z)
    lap_psi, lap_V = dX/2 + X*L2, X*(dL + L*L) + L*(dX/2 + X*L2)                       # Laplacian of psi and V^-1 (Laplacian of V) on the quotient with metric dz^2/X + |K'|^2 dphi'^2
    eq = lap_psi == (1/z**2 - 1 - X)/z - X*L and lap_V == -2*X*L/z - 1/(2*z**4)         # (16.2), delta = 0
    N11 = (dX/2 - X*L2 - X*L)/2                                                         # N = (Hess psi - p.u)^o, diagonal
    st = 1/z**2
    th = (st**2 - 2*X*L/z)*(1/z + 2*L) - 2*st*L                                         # Theta / X^(1/2)
    MM = X*(1/z + 2*L)**2 + st
    fam.append((eq, N11 == 0, th == 0, V2*z**3*MM == b - c))
report('2009 family, both Killing fields with zeros, 40 points: the equations (16.2) for the Laplacians of psi and V hold, n = 0, Theta = 0, Q = constant', all(all(x) for x in fam))
py = mul(add(aa, sig, sig2), add(scale(4, uu), sig2), M)
rel = add(py, scale(-1, mul(sig, power(add(scale(4, uu), sig2), 2))), scale(-1, mul(sig2, M, M)), scale(-1, mul(Theta, conj(Theta))))
report('Remark 1: P Y Q - Y^2 - Q^2 = V^4 psi^10 |Theta|^2', add(*[{(k & ((1 << (7*B)) - 1)) + 2*expo(k, 7)*VAR['r2']: c} for k, c in rel.items()]) == {})

print('ALL OK' if ok else 'SOMETHING IS WRONG')
sys.exit(0 if ok else 1)
