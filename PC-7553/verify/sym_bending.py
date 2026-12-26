"""Independent referee derivation (sympy, exact jets) of the second-order entropy rate on BENT cuts, D=5 Gauss-Bonnet.

Background: Killing horizon g0 = -2 du dv - a0 u^2 dv^2 + (1 + c u v) dx.dx  (planar, flat cuts, depends on uv only -> Killing).
Perturbation (not vacuum, so E_vv^(2) is kept):  mu = (1 + c u v) I + eps (S(v) + u T(v)) + eps^2 Wm(v),  beta_A = eps b_A(v),  tr S = 0.
Cut v = psi(x,y,z), u = 0, with background clock V = psi.  F2[psi] = eps^2 coefficient of F[g_eps; C_psi, psi d_v].
Computed here from scratch: 3D curvature of q = mu(psi(x)), K, Kb (background, on the bent cut), the Euler-Lagrange derivative
EL[psi] = dF2/dpsi (exact jet calculus), and E_vv^(2) from the 5D Lanczos tensor.
Claims tested:
 (T9d)  EL[F_GB] = psi [ E_vv^(2)/4 + (1/4 - lam Z0) |K1|^2 ]  with no dependence on d psi, d^2 psi, ...  (Z = Z0 q in background)
 (P6)   EL[F_JM] contains G^{CD} psi_CD with G = 2 lam d_v( v (sig^2 - |sig|^2 q / 2) ), sig = K1 = S'/2   (10.11)
"""
import itertools, sys, time
import sympy as sp

t0 = time.time()
lam = sp.Symbol("lam")
eps = sp.Symbol("eps")
R = sp.Rational
a0, c = R(3, 10), R(-2, 5)

# ---------------- jets ----------------
X3 = range(3)
P = sp.Symbol("P")
J = {(): P}
for n in range(1, 5):
    for idx in itertools.combinations_with_replacement(X3, n):
        J[idx] = sp.Symbol("P_" + "".join("xyz"[i] for i in idx))
jet_syms = list(J.values())


def Dtot(F, i):
    out = 0
    for idx, s in J.items():
        d = sp.diff(F, s)
        if d != 0:
            nid = tuple(sorted(idx + (i,)))
            if nid not in J:
                raise ValueError("jet order too high")
            out += d * J[nid]
    return out


# ---------------- concrete functions of v ----------------
v = sp.Symbol("v")
S1 = sp.Matrix([[R(3, 10), R(1, 5), -R(1, 10)], [R(1, 5), -R(1, 2), R(2, 5)], [-R(1, 10), R(2, 5), R(1, 5)]])
S2 = sp.Matrix([[-R(1, 5), R(3, 10), R(1, 10)], [R(3, 10), R(1, 10), -R(1, 5)], [R(1, 10), -R(1, 5), R(1, 10)]])
Sv = S1 * sp.sin(v) + S2 * sp.cos(R(13, 10) * v)
assert sp.simplify(Sv.trace()) == 0
W1 = sp.Matrix([[R(1, 5), R(1, 10), 0], [R(1, 10), -R(3, 10), R(1, 5)], [0, R(1, 5), R(2, 5)]])
Wmv = W1 * sp.sin(R(7, 10) * v) + sp.eye(3) * v**2 / 7
Tv = sp.Matrix([[R(1, 10), 0, R(1, 5)], [0, R(1, 5), R(1, 10)], [R(1, 5), R(1, 10), -R(3, 10)]]) * sp.cos(v)
bv = sp.Matrix([R(1, 2), -R(1, 5), R(3, 10)]) * sp.sin(v + R(3, 10))

# ---------------- eps-series helpers (list of 3 coefficients) ----------------
def smul(a, b):
    return [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[1] * b[1] + a[2] * b[0]]


def sadd(*xs):
    return [sum(x[k] for x in xs) for k in range(3)]


def sscale(s, a):
    return [s * a[k] for k in range(3)]


# ---------------- cut geometry in jets ----------------
Sp, Wp = Sv.subs(v, P), Wmv.subs(v, P)
q = [[[sp.KroneckerDelta(A, B), Sp[A, B], Wp[A, B]] for B in X3] for A in X3]
qi = [[[sp.KroneckerDelta(A, B), -Sp[A, B], (Sp * Sp - Wp)[A, B]] for B in X3] for A in X3]
dq = [[[[Dtot(q[A][B][k], C) for k in range(3)] for C in X3] for B in X3] for A in X3]  # dq[A][B][C] = d_C q_AB
trS, trW, trS2 = Sp.trace(), Wp.trace(), (Sp * Sp).trace()
detq = [1, trS, trW + (trS**2 - trS2) / 2]
sqq = [1, detq[1] / 2, detq[2] / 2 - detq[1] ** 2 / 8]

Gam = [[[None] * 3 for _ in X3] for _ in X3]
for A, B, C in itertools.product(X3, X3, X3):
    acc = [0, 0, 0]
    for Dd in X3:
        t = sadd(dq[Dd][C][B], dq[Dd][B][C], sscale(-1, dq[B][C][Dd]))
        acc = sadd(acc, smul(qi[A][Dd], t))
    Gam[A][B][C] = sscale(R(1, 2), acc)
dGam = [[[[[Dtot(Gam[A][B][C][k], Dd) for k in range(3)] for Dd in X3] for C in X3] for B in X3] for A in X3]


def riem(A, B, C, Dd):  # R^A_BCD
    t = sadd(dGam[A][Dd][B][C], sscale(-1, dGam[A][C][B][Dd]))
    for E in X3:
        t = sadd(t, smul(Gam[A][C][E], Gam[E][Dd][B]), sscale(-1, smul(Gam[A][Dd][E], Gam[E][C][B])))
    return t


Ric = [[sadd(*[riem(A, B, A, Dd) for A in X3]) for Dd in X3] for B in X3]
Rs = sadd(*[smul(qi[B][Dd], Ric[B][Dd]) for B in X3 for Dd in X3])
# Einstein tensor with upper indices, needed to O(eps) only (it multiplies K = O(eps))
Gup1 = [[Ric[A][B][1] - R(1, 2) * Rs[1] * sp.KroneckerDelta(A, B) for B in X3] for A in X3]
assert all(Ric[A][B][0] == 0 for A in X3 for B in X3)
print("3D curvature done %.0fs" % (time.time() - t0), flush=True)

dS, dW = sp.diff(Sv, v).subs(v, P), sp.diff(Wmv, v).subs(v, P)
K = [[[0, dS[A, B] / 2, dW[A, B] / 2] for B in X3] for A in X3]
qK = sadd(*[smul(qi[A][B], K[A][B]) for A in X3 for B in X3])  # q^AB K_AB
GK2 = sum(Gup1[A][B] * K[A][B][1] for A in X3 for B in X3)  # (G^AB K_AB) at eps^2

# background Kb on the bent cut, from the background metric directly
u = sp.Symbol("u")
co = [v, u] + [sp.Symbol(s) for s in "xyz"]
g0 = sp.zeros(5)
g0[0, 0] = -a0 * u**2
g0[0, 1] = g0[1, 0] = -1
for A in X3:
    g0[2 + A, 2 + A] = 1 + c * u * v
g0i = g0.inv()
Gam0 = [[[sp.simplify(sum(g0i[a, d] * (sp.diff(g0[d, cc], co[b]) + sp.diff(g0[d, b], co[cc]) - sp.diff(g0[b, cc], co[d])) for d in range(5)) / 2)
          for cc in range(5)] for b in range(5)] for a in range(5)]
Gam0u0 = [[[Gam0[a][b][cc].subs(u, 0) for cc in range(5)] for b in range(5)] for a in range(5)]
G0u0 = g0.subs(u, 0)
dP = [J[(i,)] for i in X3]
eA = [[dP[A], 0] + [sp.KroneckerDelta(A, B) for B in X3] for A in X3]
lv = [sum(dP[i] ** 2 for i in X3) / 2, 1] + dP  # background (mu = I at u=0)
assert all(sp.simplify(sum(G0u0[a, b] * lv[a] * eA[A][b] for a in range(5) for b in range(5))) == 0 for A in X3)
assert sp.simplify(sum(G0u0[a, b] * lv[a] * lv[b] for a in range(5) for b in range(5))) == 0
Kb0 = sp.zeros(3)
for A, B in itertools.product(X3, X3):
    # Kb_AB = e_A . nabla_{e_B} l = e_A . (d_B l + Gamma(e_B, l))
    dl = [Dtot(lv[a], B) for a in range(5)]
    Nl = [dl[a] + sum(Gam0u0[a][b][cc] * eA[B][b] * lv[cc] for b in range(5) for cc in range(5)) for a in range(5)]
    Kb0[A, B] = sp.expand(sum(G0u0[a, b] * eA[A][a] * Nl[b] for a in range(5) for b in range(5)).subs(v, P))
print("Kb on bent background cut:", Kb0)
Z0 = -c / 2  # from (B.3) on v = const cuts: Kb = -Z V, V = v; recheck below
assert sp.simplify(Kb0 - (sp.Matrix(3, 3, lambda A, B: J[tuple(sorted((A, B)))]) - Z0 * P * sp.eye(3))) == sp.zeros(3)

# W at eps^2 (built from K1), contracted with background Kb
K1 = sp.Matrix(3, 3, lambda A, B: K[A][B][1])
th1, KK1 = K1.trace(), (K1 * K1).trace()
W2 = (KK1 - th1**2) / 2 * sp.eye(3) - K1 * K1 + th1 * K1
WKb2 = (W2.multiply_elementwise(Kb0)).applyfunc(sp.expand)
WKb2 = sum(WKb2)

# densities at eps^2 (d^3x density, V = psi = P)
LJM2 = R(1, 4) * sqq[2] + R(1, 2) * lam * smul(Rs, sqq)[2] - P * (R(1, 4) * smul(qK, sqq)[2] - lam * GK2)
LGB2 = LJM2 + lam * P * WKb2
print("densities done %.0fs" % (time.time() - t0), flush=True)


def EL(L):
    out = sp.diff(L, P)
    for i in X3:
        out -= Dtot(sp.diff(L, J[(i,)]), i)
    for i, j in itertools.combinations_with_replacement(X3, 2):
        d = sp.diff(L, J[(i, j)])
        if d != 0:
            out += Dtot(Dtot(d, i), j)
    return out


ELJM = EL(LJM2)
ELGB = EL(LGB2)
print("EL done %.0fs" % (time.time() - t0), flush=True)

# ---------------- E_vv^(2) from the 5D Lanczos tensor ----------------
g = [g0, sp.zeros(5), sp.zeros(5)]
for A in X3:
    g[1][0, 2 + A] = g[1][2 + A, 0] = -u * bv[A]
    for B in X3:
        g[1][2 + A, 2 + B] = Sv[A, B] + u * Tv[A, B]
        g[2][2 + A, 2 + B] = Wmv[A, B]
gi0 = g0i
gi = [gi0, -gi0 * g[1] * gi0, gi0 * g[1] * gi0 * g[1] * gi0 - gi0 * g[2] * gi0]


def mmul(a, b):
    return [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[1] * b[1] + a[2] * b[0]]


# Christoffel symbols (as functions of v,u), series in eps
Gm5 = [[[[0] * 3 for _ in range(5)] for _ in range(5)] for _ in range(5)]
for a, b, cc in itertools.product(range(5), range(5), range(5)):
    # lowered: Gamma_{d,bc} = 1/2 (d_b g_dc + d_c g_db - d_d g_bc)
    lowd = [[(sp.diff(g[k][d, cc], co[b]) + sp.diff(g[k][d, b], co[cc]) - sp.diff(g[k][b, cc], co[d])) / 2 for d in range(5)] for k in range(3)]
    for k in range(3):
        Gm5[a][b][cc][k] = sum(gi[k1][a, d] * lowd[k - k1][d] for k1 in range(k + 1) for d in range(5))
print("5D Christoffels done %.0fs" % (time.time() - t0), flush=True)


def at0(e):
    return sp.expand(e.subs(u, 0)) if e != 0 else 0


Gm5_0 = [[[[at0(Gm5[a][b][cc][k]) for k in range(3)] for cc in range(5)] for b in range(5)] for a in range(5)]
dGm5_0 = [[[[[at0(sp.diff(Gm5[a][b][cc][k], co[d])) for k in range(3)] for d in range(2)] for cc in range(5)] for b in range(5)] for a in range(5)]


def dG(a, b, cc, d):  # d_d Gamma^a_bc at u=0 (no x dependence)
    return dGm5_0[a][b][cc][d] if d < 2 else [0, 0, 0]


Ru5 = {}
for a, b, cc, d in itertools.product(range(5), repeat=4):
    t = sadd(dG(a, d, b, cc), sscale(-1, dG(a, cc, b, d)))
    for e in range(5):
        t = sadd(t, smul(Gm5_0[a][cc][e], Gm5_0[e][d][b]), sscale(-1, smul(Gm5_0[a][d][e], Gm5_0[e][cc][b])))
    Ru5[a, b, cc, d] = t
G5 = [g[k].subs(u, 0) for k in range(3)]
Gi5 = [gi[k].subs(u, 0) for k in range(3)]


def lowmat(k):
    return G5[k]


Rl5 = {}
for a, b, cc, d in itertools.product(range(5), repeat=4):
    Rl5[a, b, cc, d] = sadd(*[smul([G5[0][a, e], G5[1][a, e], G5[2][a, e]], Ru5[e, b, cc, d]) for e in range(5)])
Ric5 = {(b, d): sadd(*[Ru5[a, b, a, d] for a in range(5)]) for b in range(5) for d in range(5)}
GI = lambda a, b: [Gi5[0][a, b], Gi5[1][a, b], Gi5[2][a, b]]
Rs5 = sadd(*[smul(GI(b, d), Ric5[b, d]) for b in range(5) for d in range(5)])
print("5D Riemann done %.0fs" % (time.time() - t0), flush=True)
# E_vv = R_vv + lam H_vv; g_vv = 0 at u=0 so the trace term drops.  Only components with lower index v enter.
# H_vv = 2( R R_vv - 2 R_vc R^c_v - 2 R_vcvd R^cd + R_v^cde R_vcde )
Ricup = {(a, b): sadd(*[smul(GI(a, cc), smul(GI(b, d), Ric5[cc, d])) for cc in range(5) for d in range(5)]) for a in range(5) for b in range(5)}
t1 = smul(Rs5, Ric5[0, 0])
t2 = sadd(*[smul(Ric5[0, cc], smul(GI(cc, d), Ric5[d, 0])) for cc in range(5) for d in range(5)])
t3 = sadd(*[smul(Rl5[0, cc, 0, d], Ricup[cc, d]) for cc in range(5) for d in range(5)])
# R_v^{cde} R_vcde
Rvup = {}
for cc, d, e in itertools.product(range(5), repeat=3):
    Rvup[cc, d, e] = sadd(*[smul(GI(cc, f), smul(GI(d, h), smul(GI(e, m), Rl5[0, f, h, m]))) for f in range(5) for h in range(5) for m in range(5)
                            if Rl5[0, f, h, m] != [0, 0, 0]])
t4 = sadd(*[smul(Rvup[cc, d, e], Rl5[0, cc, d, e]) for cc, d, e in itertools.product(range(5), repeat=3)])
Hvv = sscale(2, sadd(t1, sscale(-2, t2), sscale(-2, t3), t4))
Evv = sadd(Ric5[0, 0], sscale(lam, Hvv))
print("E_vv orders 0,1 (should vanish):", sp.simplify(Evv[0]), sp.simplify(Evv[1]))
Evv2 = sp.expand(Evv[2])
print("E_vv^(2) done %.0fs" % (time.time() - t0), flush=True)

# ---------------- comparisons ----------------
KK1P = sp.expand(KK1)
pred_GB = P * (Evv2.subs(v, P) / 4 + (R(1, 4) - lam * Z0) * KK1P)
sig = K1
cof = sig * sig - (sig * sig).trace() / 2 * sp.eye(3)
Gpred = (2 * lam * sp.diff((v * cof.subs(P, v)), v)).subs(v, P)

import random
random.seed(1)


def rand_jets(zero_grad=False):
    vals = {}
    for idx, s in J.items():
        vals[s] = sp.Rational(random.randint(-9, 9), 7)
    vals[P] = sp.Rational(random.randint(8, 20), 10)
    if zero_grad:
        for i in X3:
            vals[J[(i,)]] = 0
    return vals


mx = 0
for trial in range(6):
    vals = rand_jets()
    vals[lam] = sp.Rational(random.randint(1, 9), 10)
    d = sp.N((ELGB - pred_GB).subs(vals), 30)
    sz = sp.N(pred_GB.subs(vals), 30)
    dj = sp.N((ELJM - pred_GB).subs(vals), 30)
    print("random jets #%d: EL[F_GB] - prediction = %.3e  (prediction %.6f;  EL[F_JM] - prediction = %.4f)" % (trial, float(d), float(sz), float(dj)))
    mx = max(mx, abs(float(d)))
print("max |EL[F_GB] - psi(E_vv/4 + (1/4 + lam c/2)|K|^2)| over random jets: %.2e" % mx)

# structure of EL[F_JM]: coefficient of second derivatives of psi at d psi = 0, and absence of third/fourth derivatives
hi = [s for idx, s in J.items() if len(idx) >= 3]
print("EL[F_JM] depends on 3rd/4th jets:", any(sp.expand(ELJM).has(s) for s in hi), "; EL[F_GB]:", any(sp.expand(ELGB).has(s) for s in hi))
for trial in range(3):
    vals = rand_jets(zero_grad=True)
    vals[lam] = sp.Rational(3, 10)
    err = 0
    for i, j in itertools.combinations_with_replacement(X3, 2):
        coef = sp.diff(ELJM, J[(i, j)]).subs(vals)
        want = (Gpred[i, j] * (1 if i == j else 2)).subs(vals)
        err = max(err, abs(float(sp.N(coef - want, 30))))
        if trial == 0:
            print("   P_%s%s: EL coefficient %.8f   (10.11): %.8f" % ("xyz"[i], "xyz"[j], float(sp.N(coef, 20)), float(sp.N(want, 20))))
    print("max |coef of psi_CD in EL[F_JM] - G^CD of (10.11)| at d psi = 0, trial %d: %.2e" % (trial, err))
print("total %.0fs" % (time.time() - t0))
