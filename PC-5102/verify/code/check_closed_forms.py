"""Computer-algebra check of the closed-form statements used in solution.md (exact, for all |a|<M).
 (C1) f Theta(r-r_+) solves box=0 across the horizon iff [Delta d_r + 2a d_phi + 2(r^2+a^2) d_v] f = 0 at r_+; true for 1, T_out, X_- +- iY_-, Z
 (C2) X^a and X_-^a,T_out are harmonic functions
 (C3) static waves smooth at the horizon are polynomials of degree l in r (Jacobi polynomials), so a decaying or bounded non-constant one does not exist
 (C4) Lorenz m=0: horizon means of box(T k) and box(T w_s0) are -2M and -1; box(w_s0)=0; box(grad r)=grad(2(r-M)/Sigma)
 (C5) scri flux of two boost fields: (1/16pi)(1/2) oint kbar_(i).k_(j) dOmega = -(11/3) M^2 delta_ij
 (C6) commutators of the asymptotic Killing fields;  (E-1/u^t)/M = u^t/r0 for a=0
 (C7) constants of the time-reversal symmetric static Lorenz field (Theorem 9): horizon mean of box(T d_phi) = 4aM;
      kappa1 = -dE/dM|_J, kappa2 = dE/dJ|_M at fixed L and r in closed form;  kappa1 - 2a kappa2 = Om L/M
 (C8) Lemma 4: V^2 h_VV = O(Delta^2) and V h_V,phi = O(Delta) for a reflection-invariant field;  Corollary 10: (6.8) solves the 2x2 system identically
 (C9) flat example in Remark 2 after Theorem 4: xi = (t-r)^2/(t+r) d_j, h = L_xi eta is bounded and div hbar is algebraic in h with coefficients 3/r
 (C10) algebra of the proof that c > 0 (Theorem 6), M = 1, a > 0, L = -l: coefficients of the radial potential, E u^t - 1 and its lower bound, two identities
usage: check_closed_forms.py"""

import sympy as sp

r, th, v, ph = sp.symbols("r theta v phi", real=True)
rp, a = sp.symbols("r_p a", positive=True)
M = (rp**2 + a**2) / (2 * rp)
rm = a**2 / rp  # r_+ and a are independent; a -> -a is phi -> -phi
Sg = r**2 + a**2 * sp.cos(th) ** 2
D = (r - rp) * (r - rm)
s, c = sp.sin(th), sp.cos(th)
x = [v, r, th, ph]
ok = True


def test(name, e):
    global ok
    z = all(sp.simplify(sp.trigsimp(sp.simplify(q))) == 0 for q in (e if isinstance(e, (list, tuple)) else [e]))
    ok &= z
    print(("PASS " if z else "FAIL ") + name, flush=True)


g = sp.Matrix(
    [
        [-(1 - 2 * M * r / Sg), 1, 0, -2 * M * a * r * s**2 / Sg],
        [1, 0, 0, -a * s**2],
        [0, 0, Sg, 0],
        [-2 * M * a * r * s**2 / Sg, -a * s**2, 0, ((r**2 + a**2) ** 2 - D * a**2 * s**2) * s**2 / Sg],
    ]
)
gi = sp.Matrix(
    [
        [a**2 * s**2 / Sg, (r**2 + a**2) / Sg, 0, a / Sg],
        [(r**2 + a**2) / Sg, D / Sg, 0, a / Sg],
        [0, 0, 1 / Sg, 0],
        [a / Sg, a / Sg, 0, 1 / (Sg * s**2)],
    ]
)
test(
    "inverse metric (ingoing Kerr coordinates), sqrt(-g)=Sigma sin",
    list(sp.simplify(g * gi - sp.eye(4))) + [sp.simplify(g.det() + Sg**2 * s**2)],
)


def Sbox(f):  # Sigma*box f
    return (
        sp.diff(D * sp.diff(f, r), r)
        + 2 * (r**2 + a**2) * sp.diff(f, v, r)
        + 2 * r * sp.diff(f, v)
        + 2 * a * sp.diff(f, r, ph)
        + 2 * a * sp.diff(f, v, ph)
        + a**2 * s**2 * sp.diff(f, v, 2)
        + sp.diff(s * sp.diff(f, th), th) / s
        + sp.diff(f, ph, 2) / s**2
    )


F = sp.Function("F")(v, r, th, ph)
dt = Sg * s
test(
    "scalar wave operator",
    sp.expand(
        sp.simplify(Sbox(F) * s - sum(sp.diff(Sg * s * gi[i, j] * sp.diff(F, x[j]), x[i]) for i in range(4) for j in range(4)))
    ),
)
I = sp.I
L = sp.log((r - rp) / (r - rm))
T = v - r - 2 * M * sp.log(r - rm)
rs = r + (2 * M * rp * sp.log(r - rp) - 2 * M * rm * sp.log(r - rm)) / (rp - rm)
To = v - 2 * rs + r + 2 * M * sp.log(r - rm)
po = ph - 2 * a / (rp - rm) * L
Z = (r - M) * c
W = (r - M + I * a) * sp.exp(I * ph) * s
Wo = (r - M - I * a) * sp.exp(I * po) * s
Wob = (r - M + I * a) * sp.exp(-I * po) * s
for n, f in (("T", T), ("X+iY", W), ("Z", Z), ("T_out", To), ("X_- + iY_-", Wo), ("X_- - iY_-", Wob)):
    test("(C2) box " + n + " = 0", Sbox(f))
hor = lambda f: D * sp.diff(f, r) + 2 * a * sp.diff(f, ph) + 2 * (r**2 + a**2) * sp.diff(f, v)
for n, f in (("1", sp.Integer(1)), ("T_out", To), ("Z", Z)):
    test("(C1) horizon condition for " + n, sp.simplify(sp.simplify(hor(f)).subs(r, rp)))
for n, f in (("X_- + iY_-", Wo), ("X_- - iY_-", Wob)):
    test("(C1) horizon condition for " + n, sp.simplify(sp.simplify(hor(f) / f).subs(r, rp)))
print(
    "     (for the ingoing chart the condition fails: value for X+iY is",
    sp.simplify(sp.simplify(hor(W) / (sp.exp(I * ph) * s)).subs(r, rp)),
    ")",
)
z, al = sp.symbols("z alpha")


def jac(l):  # polynomial solution of z(1+z)R''+(1+2z+alpha)R'-l(l+1)R=0, z=(r-r_+)/(r_+-r_-), alpha=2 i a m/(r_+-r_-)
    co = [sp.Integer(1)]
    for k in range(l):
        co.append(sp.simplify(co[-1] * (l * (l + 1) - k * (k + 1)) / ((k + 1) * (k + 1 + al))))
    return sum(q * z**k for k, q in enumerate(co)), co[-1]


test(
    "(C3) static radial equation, l=0..6: smooth solution is a polynomial of degree l",
    [
        sp.expand(sp.simplify(z * (1 + z) * sp.diff(R, z, 2) + (1 + 2 * z + al) * sp.diff(R, z) - l * (l + 1) * R))
        for l in range(7)
        for R in [jac(l)[0]]
    ],
)
print("     leading coefficients:", [sp.factor(jac(l)[1]) for l in range(4)])
m, l = sp.symbols("m l", integer=True)
R = sp.Function("R")(r)
zz = (r - rp) / (rp - rm)
test(
    "(C3) reduction of the static wave equation",
    sp.simplify(
        sp.diff(D * sp.diff(R, r), r)
        + 2 * I * a * m * sp.diff(R, r)
        - (
            (rp - rm) ** 2 * (zz * (1 + zz) * sp.diff(R, r, 2))
            + (rp - rm) * (1 + 2 * zz + 2 * I * a * m / (rp - rm)) * sp.diff(R, r)
        )
    ),
)
Ga = [
    [
        [
            sp.simplify(
                sum(gi[i, l_] * (sp.diff(g[l_, j], x[k]) + sp.diff(g[l_, k], x[j]) - sp.diff(g[j, k], x[l_])) for l_ in range(4))
                / 2
            )
            for k in range(4)
        ]
        for j in range(4)
    ]
    for i in range(4)
]
cov = lambda V: [[sp.diff(V[i], x[b]) + sum(Ga[i][b][q] * V[q] for q in range(4)) for i in range(4)] for b in range(4)]
low = [r / Sg, (rp - r) / D, 0, -a * s**2 * r / Sg]
Wu = [sp.simplify(sum(gi[i, j] * low[j] for j in range(4))) for i in range(4)]
dT = [1, -1 - 2 * M / (r - rm), 0, 0]
uT = [sum(gi[i, j] * dT[j] for j in range(4)) for i in range(4)]


def box1(V):  # box of a vector field: nabla_b nabla^b V^i
    C = cov(V)
    Cu = [[sum(gi[b, d] * C[d][i] for d in range(4)) for i in range(4)] for b in range(4)]
    dsg = [sp.diff(sp.log(Sg * s), q) for q in x]
    return [
        sum(sp.diff(Cu[b][i], x[b]) + dsg[b] * Cu[b][i] + sum(Ga[i][b][q] * Cu[b][q] for q in range(4)) for b in range(4))
        for i in range(4)
    ]


B1 = box1(Wu)
pts = [
    (sp.Rational(23, 10), sp.Rational(7, 5), sp.Rational(3, 5), sp.Rational(9, 5)),
    (sp.Rational(31, 4), sp.Rational(1, 3), sp.Rational(1, 7), 2),
    (sp.Rational(5, 2), sp.Rational(11, 9), sp.Rational(19, 10), 2),
]
val = max(abs(sp.N(q.subs({r: p[0], th: p[1], a: p[2], rp: p[3]}), 40)) for p in pts for q in B1)
print("     box w_s0 at three points (40 digits): max", sp.N(val, 3))
test("(C4) box w_s0 = 0 (numerically, 40 digits)", sp.Integer(0) if val < 1e-35 else sp.Integer(1))
test("(C4) divergence of w_s0 = 0", sp.simplify(sum(sp.diff(Sg * s * Wu[i], x[i]) for i in range(4))))


def mean(V):  # (1/2) int_{-1}^{1} Sigma*(box(T V))^r dx on r=r_+, x=cos(theta), for box V = 0
    C, xc = cov(V), sp.symbols("x", real=True)
    q = (2 * Sg * sum(uT[b] * C[b][1] for b in range(4))).subs(r, rp).subs(th, sp.acos(xc))
    return sp.simplify(sp.integrate(sp.apart(sp.factor(sp.together(sp.expand(q))), xc), (xc, -1, 1)) / 2)


b1, b2 = mean([1, 0, 0, 0]), mean(Wu)
print("     horizon means of Sigma*box^r:  T d_T:", sp.factor(b1), "  T w_s0:", b2)
test("(C4) means are -2M and -1", [b1 + 2 * M, b2 + 1])
eta = sp.diag(-1, 1, 1, 1)
n = [sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)]
m_ = sp.symbols("M", positive=True)
kap = lambda j: sp.Matrix(
    4, 4, lambda A, B: -2 * m_ * n[j - 1] * (1 if A == B else 0) + 4 * m_ * ((A == 0) * (B == j) + (B == 0) * (A == j))
)
dot = lambda P, Q: sum(eta[A, A] * eta[B, B] * P[A, B] * Q[A, B] for A in range(4) for B in range(4))
tr = lambda P: sum(eta[A, A] * P[A, A] for A in range(4))
fl = lambda i, j: sp.integrate(
    sp.integrate(sp.expand(dot(kap(i), kap(j)) - tr(kap(i)) * tr(kap(j)) / 2) * sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2 * sp.pi)
) / (32 * sp.pi)
test(
    "(C5) scri flux = -(11/3) M^2 delta_ij",
    [sp.simplify(fl(i, j) + sp.Rational(11, 3) * m_**2 * int(i == j)) for i in (1, 2, 3) for j in (1, 2, 3)],
)
X = sp.symbols("T X Y Z")
e = lambda i: [sp.Integer(k == i) for k in range(4)]
K = lambda j: [X[j]] + [X[0] * int(k == j) for k in (1, 2, 3)]
com = lambda A, B: [sp.expand(sum(A[q] * sp.diff(B[i], X[q]) - B[q] * sp.diff(A[i], X[q]) for q in range(4))) for i in range(4)]
rot = [0, -X[2], X[1], 0]
test(
    "(C6) [d_X,K_X]=d_T, [d_T,K_X]=d_X, [K_X,K_Y]=d_phi",
    [p - q for p, q in zip(com(e(1), K(1)), e(0))]
    + [p - q for p, q in zip(com(e(0), K(1)), e(1))]
    + [p - q for p, q in zip(com(K(1), K(2)), rot)],
)
r0, m1 = sp.symbols("r0 M1", positive=True)
ut = 1 / sp.sqrt(1 - 3 * m1 / r0)
test("(C6) a=0: (E-1/u^t)/M = u^t/r0", sp.simplify(((1 - 2 * m1 / r0) * ut - 1 / ut) / m1 - ut / r0))
b3 = mean([0, 0, 0, 1])
print("     horizon mean of Sigma*box^r(T d_phi):", sp.factor(b3))
test("(C7) horizon mean of box(T d_phi) = 4 a M", b3 - 4 * a * M)
En, Lz, Jh, q, p, a1, rr = sp.symbols("E L J q p a1 r1", positive=True)  # r0 = q^2, M = p^2 makes Omega rational


def constraint(MM, JJ):  # g^{ab}u_a u_b + 1 in the equatorial plane, p_r = 0
    A1 = JJ / MM
    De = rr**2 - 2 * MM * rr + A1**2
    gpp, gtp, gtt = rr**2 + A1**2 + 2 * MM * A1**2 / rr, -2 * JJ / rr, -(1 - 2 * MM / rr)
    return (-gpp * En**2 - 2 * gtp * En * Lz - gtt * Lz**2) / De + 1


Gc = constraint(m1, Jh)
circ = {m1: p**2, Jh: a1 * p**2, rr: q**2}
Om = p / (q**3 + a1 * p)
g0 = [-(1 - 2 * p**2 / q**2), -2 * a1 * p**2 / q**2, q**4 + a1**2 + 2 * p**2 * a1**2 / q**2]
el = {En: -(g0[0] + Om * g0[1]), Lz: g0[1] + Om * g0[2]}  # E/u^t and L/u^t
dE = lambda y: sp.simplify(
    (-sp.diff(Gc, y) / sp.diff(Gc, En)).subs(circ).subs(el)
)  # (dE/dy)/u^t: numerator quadratic, denominator linear in (E, L)
k1 = (1 - a1**2 * Om**2 * (q**2 + p**2) / p**2) / q**2
k2 = Om * (2 - a1 * Om * (q**2 + 2 * p**2) / p**2) / q**2
test("(C7) kappa1 = -dE/dM|_J, kappa2 = dE/dJ|_M", [sp.simplify(dE(m1) + k1), sp.simplify(dE(Jh) - k2)])
test("(C7) kappa1 - 2 a kappa2 = Omega L/M", sp.simplify(k1 - 2 * a1 * k2 - Om * el[Lz] / p**2))
norm = 1 / sp.sqrt(-(g0[0] + 2 * Om * g0[1] + Om**2 * g0[2]))
num = {p: 1, a1: sp.Rational(3, 5), q: sp.sqrt(6)}
print(
    "     a=0.6M, r0=6M: kappa2 =",
    sp.N((k2 * norm).subs(num), 12),
    " Omega L =",
    sp.N((Om * el[Lz] * norm).subs(num), 12),
    "  (arXiv:2306.16459: Delta c_F = 0.025072823, Delta c_D = 0.19491814)",
)
p, q, e_ = sp.symbols("p q e", positive=True)  # r_+ = p^2, r_- = q^2, a = p q, r = r_+ + e: everything rational
Rp, Rm, aa, R1 = p**2, q**2, p * q, p**2 + e_
De, A1 = e_ * (Rp - Rm + e_), R1**2 + aa**2
kH, OH = (Rp - Rm) / (2 * (Rp**2 + aa**2)), aa / (Rp**2 + aa**2)
co = sp.symbols("c0:12")
hrt, hrp, hrr, hpp = [
    co[3 * k] + co[3 * k + 1] * e_ + co[3 * k + 2] * e_**2 for k in range(4)
]  # smooth data in the ingoing chart
htp = -(De * hrp + aa * hpp) / A1  # h(d_r^BL, d_phi) = 0
htt = -(De * hrt + aa * htp) / A1  # h(d_r^BL, d_t) = 0
hct, hcp, ff = htt + OH * htp, htp + OH * hpp, De / (2 * kH * A1)


def lowest(x, n):
    num_, den_ = sp.fraction(sp.together(x))
    assert sp.Poly(sp.expand(den_), e_).coeff_monomial(1) != 0
    return [sp.expand(sp.Poly(sp.expand(num_), e_).coeff_monomial(e_**k)) for k in range(n)]


test(
    "(C8) h_VV = U^2 (smooth), h_Vphi = U (smooth) at the bifurcation sphere",
    lowest((hct + OH * hcp) / kH**2 + 2 * ff / kH * (hrt + OH * hrp) + ff**2 * hrr, 2) + lowest(hcp / kH + ff * hrp, 1),
)
K1, K2 = sp.symbols("kappa1 kappa2")
Mm = (Rp + Rm) / 2
Jac = sp.Matrix([[sp.diff(f, y) for y in (p, q)] for f in (Mm, aa * Mm)])  # d(M,J)/d(p,q)
dMh = -Mm * (K1 - 2 * aa * K2)
dJh = 2 * aa * dMh - Rp * (Rp - Rm) ** 2 * K2 / 2
dpq = Jac.LUsolve(sp.Matrix([dMh, dJh]))
var = lambda f: sp.diff(f, p) * dpq[0] + sp.diff(f, q) * dpq[1]
test(
    "(C8) dM_H, dJ_H of (6.8) solve delta kappa_H = kappa1 kappa_H, delta Omega_H = kappa1 Omega_H - kappa2 (all M, J; identity in kappa1, kappa2)",
    [sp.simplify(var(kH) - K1 * kH), sp.simplify(var(OH) - K1 * OH + K2)],
)
# (C9)
tt, X1, X2, X3 = sp.symbols("t x1 x2 x3", real=True)
X_, eta = [tt, X1, X2, X3], sp.diag(-1, 1, 1, 1)
R_ = sp.sqrt(X1**2 + X2**2 + X3**2)
xi_ = [0, 0, 0, (tt - R_) ** 2 / (tt + R_)]
hf = sp.Matrix(4, 4, lambda i, j: sp.diff(xi_[j], X_[i]) + sp.diff(xi_[i], X_[j]))
hbf = hf - eta * sum(eta[i, i] * hf[i, i] for i in range(4)) / 2
Vf = [sum(eta[j, j] * sp.diff(hbf[i, j], X_[j]) for j in range(4)) for i in range(4)]
nf = [0, X1 / R_, X2 / R_, X3 / R_]
hnn = sum(hf[i, j] * nf[i] * nf[j] for i in range(4) for j in range(4))
Ff = [0] + [3 / R_ * (hf[i, 0] + sum(hf[i, j] * nf[j] for j in range(4)) - nf[i] * hnn / 2) for i in (1, 2, 3)]
test("(C9) flat example: V_t = 0, V_i = (3/r)(h_ib l^b - n_i h_nn/2)", [Vf[i] - Ff[i] for i in range(4)])
# with q = (t-r)/(t+r) in (0,1) this gives |h_ab| <= 2 max|d phi| <= 6
Rs = sp.Symbol("R", positive=True)
ph1 = (tt - Rs) ** 2 / (tt + Rs)
qv = (tt - Rs) / (tt + Rs)
test(
    "(C9) d_t phi = 2q - q^2, d_r phi = -(2q + q^2), q = (t-r)/(t+r)",
    [sp.diff(ph1, tt) - 2 * qv + qv**2, sp.diff(ph1, Rs) + 2 * qv + qv**2],
)
# (C10)
R1, b_, En, l_, Q_, c2 = sp.symbols("R b E l Q c2", positive=True)  # r, a, energy, -L, Carter constant, cos^2(theta)
Dl, LL = R1**2 - 2 * R1 + b_**2, l_**2 + Q_
Rl = (En * (R1**2 + b_**2) + b_ * l_) ** 2 - Dl * (R1**2 + (l_ + b_ * En) ** 2 + Q_)
cf = sp.Poly(sp.expand(-Rl / (1 - En**2)), R1).all_coeffs()  # = (R-r1)(R-r2)(R-r3)(R-r4)
S1, S2, S3 = -cf[1], cf[2], -cf[3]
test(
    "(C10) 1-E^2 = 2/S1, L^2+Q = 2(S2-a^2)/S1, 2a|L|E = (S3-2S2+4a^2-a^2 S1)/S1",
    [cf[0] - 1, 1 - En**2 - 2 / S1, LL - 2 * (S2 - b_**2) / S1, 2 * b_ * l_ * En - (S3 - 2 * S2 + 4 * b_**2 - b_**2 * S1) / S1],
)
Sl = R1**2 + b_**2 * c2
utl = (En * ((R1**2 + b_**2) ** 2 - b_**2 * Dl * (1 - c2)) + 2 * b_ * R1 * l_) / (Dl * Sl)
test(
    "(C10) Delta Sigma (E u^t - 1) = R + Delta [L^2+Q-a^2(1-E^2)cos^2] - a^2 L^2 - 2a|L|E r",
    Dl * Sl * (En * utl - 1) - (Rl + Dl * (LL - b_**2 * (1 - En**2) * c2) - b_**2 * l_**2 - 2 * b_ * l_ * En * R1),
)
s1, s2, s3 = sp.symbols("s1 s2 s3")
low = 2 * Dl * (s2 - 2 * b_**2) - 2 * b_**2 * (s2 - b_**2) - R1 * (s3 - 2 * s2 + 4 * b_**2 - b_**2 * s1)
test("(C10) lower bound = r P(r)", low / R1 - (2 * (R1 - 1) * s2 - s3 + b_**2 * (s1 - 4 * R1 + 4 - 2 * b_**2 / R1)))
r1, r2, r3, r4 = sp.symbols("r1:5")
e2 = r1 * r2 + r1 * r3 + r1 * r4 + r2 * r3 + r2 * r4 + r3 * r4
e3 = r1 * r2 * r3 + r1 * r2 * r4 + r1 * r3 * r4 + r2 * r3 * r4
b2h = rp * (2 - rp)  # a^2 for M=1
test(
    "(C10) r2 S2 - S3 = r1(r2^2-r3 r4) + r2^2(r3+r4);  a^2(3r_+-4)+r_+^3 = 2r_+(4-r_+)(r_+-1);  r_+-a^2 = r_+(r_+-1)",
    [r2 * e2 - e3 - r1 * (r2**2 - r3 * r4) - r2**2 * (r3 + r4), b2h * (3 * rp - 4) + rp**3 - 2 * rp * (4 - rp) * (rp - 1), rp - b2h - rp * (rp - 1)],
)
print("ALL PASS" if ok else "SOME CHECK FAILED")
