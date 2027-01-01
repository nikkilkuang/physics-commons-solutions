"""The inequalities of Section S6 of slope_bound.md (Lemma S.12: 4/5 <= c < 1, a >= 7) in ball arithmetic (Arb).

python3 check_near_one_tail.py PROCESSES [OUT.json]

T = (1-c)/(1+c) lies in (0, 1/9], b = a/(1-T^2).  A box is a product of an interval of T and an interval of a; T, a, b, h, ... are balls that contain the values for all points of the box,
and every number below is an upper bound (or a lower bound where this is stated) that is valid for all points of the box.  The time is that of (S21); positions are given as multiples q
of b and are understood modulo the half period h.  The quantities D, F, zeta_e, N_e, ... are divided by T, so that a box may contain T = 0."""

import json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from flint import arb, ctx
from check_slope_tail import numbers

ctx.prec = 64
LOG2 = arb(2).log()
zero, one, half = arb(0), arb(1), arb(1) / 2
CELLS = 240  # cells on each side of the zero
A_FIRST, A_LAST = 7.0, 40.0  # boxes for a in [A_FIRST, A_LAST]; a >= A_LAST is treated by large()
FRAK_E = 1.6e-4  # the number frak_e_*
WMAX = arb("1.12")  # |w| <= (1+T) b <= 1.12 b


def need(ok, what):
    if ok is not True:
        raise ArithmeticError("NOT VERIFIED: " + what)


def up(x):
    return arb(x.upper())


def lo(x):
    return arb(x.lower())


def big(*xs):
    """an upper bound for the maximum"""
    r = xs[0]
    for x in xs[1:]:
        r = arb.max(r, x)
    return up(r)


def small(*xs):
    """a lower bound for the minimum"""
    r = xs[0]
    for x in xs[1:]:
        r = arb.min(r, x)
    return lo(r)


def pos(x):
    return arb.max(x, zero)


def hull(x, y):
    return lo(arb.min(x, y)).union(up(arb.max(x, y)))


def lam(mu, u):
    """lambda_mu(u) = log(1 + e^{-2 mu u})/mu, the integral of 1 - tanh(mu t) over t > u"""
    return (1 + (-2 * mu * u).exp()).log() / mu


def sech2(m):
    return 1 / m.cosh() ** 2


class Profile:
    """the numbers (S27), the conditions (S28), W_0, W_1, and the function m^+, see (S29)"""

    def __init__(self, T, a, frak_e):
        self.T = T
        b = self.b = a / (1 - T * T)
        mu, nu = self.mu, self.nu = 1 - T, 1 + T
        L = self.L = LOG2 / mu
        C, C1, c = arb(2) ** (2 / mu) - 1, arb(2) ** (2 / nu) - 1, mu / nu
        atanh = ((1 + T) / (1 - T)).log() / 2
        Phi = up((1 + c) / (c + (-(1 + c) * (-lo(a) + arb("0.2"))).exp()))  # Phi(-a + 0.2)
        need(arb("0.2") - frak_e - arb("0.2") * Phi > nu * atanh, "(S28), 1")
        e1 = up(frak_e / nu + 2 * (frak_e + arb("0.2") * Phi) / (mu * nu))
        e2 = up(((2 * e1).exp() - 1) / mu + 2 * C * (2 * e1).exp() * b * (-2 * mu * b).exp())
        need(mu * b - L - e1 - nu > 1 and e2 < 0.5, "(S28), 2 and 3")
        eZ = big(4 * e2 / 3, e1 + lam(mu, (mu * b - L - e1) / nu))
        need(eZ < 0.1, "(S28), 4")
        z0, z1 = self.z0, _ = (mu * b - arb("0.1")) / nu, (mu * b + arb("0.1")) / nu  # z0 <= z - b <= z1
        E = (8 * e2 / 3).exp()
        e3 = up((E - 1) / nu + 2 * C * E * z1 * (-2 * mu * z0).exp() + (b - z0) * 2 * (-2 * mu * z0 + 2 * L + 2 * e1).exp())
        E = (2 * e3).exp()
        rest = (2 * T * b + arb("0.1")) / mu  # y_1 - b
        e4 = up((E - 1) / nu + 2 * C1 * E * b * (-2 * nu * b).exp() + rest * 2 * (-2 * (mu * b - LOG2 / nu - e3 - arb("0.1"))).exp())
        need(lam(nu, b) + e4 < 0.1 and e3 + LOG2 / nu < 1 and e3 + lam(nu, b - 1) < 0.02, "(S28), 5 to 7")
        eY = up(big(e3, e4) + lam(nu, b - 1))
        ej = self.ej = up((eY / mu + eZ / nu) / 2)
        need(ej < 0.04, "(S28), 8")
        self.em = up(e1 + 4 * e2 / 3 + e3 + e4 + 4 * ej)
        self.eps = [float(x) for x in (e1, e2, e3, e4, ej, self.em)]
        self.h = 2 * b / (1 - T * T) + arb(0, 1) * ej
        self.per = 2 / (1 - T * T) + arb(0, 1) * ej / b  # h/b
        self.jp = up(2 * T * b / (1 - T * T) + ej)  # j_+
        self.iota = 2 * T / (1 - T * T) + ej / b  # j_+/b
        W0, W1 = lo(mu * b - arb("0.1") - arb("2.3") * ej - L - self.em), lo(mu * z0 - L - self.em)
        need(W1 > 1 and W0 > 1, "W_0, W_1")
        self.ek = up(2 * (-2 * W0).exp())
        self.eta_psi = up((2 * W1 + 1) * (-2 * W1).exp())

    def m(self, q):
        """the lower bound m^+ >= 0 for min(|w(s)|, |w(s + h)|) at s = q b modulo h; q is a ball"""
        per, b = self.per, self.b
        n = round(float(q.mid()) / float(per.mid()))
        out = None
        for i in (-n - 1, -n, -n + 1):
            x = q + i * per
            if not bool(x < 0) and not bool(x > 1):  # part of x may lie in [0, 1]
                y = arb.min(x if bool(x >= 0) else hull(pos(x), pos(x)), one)
                v = self.mu * b * y - lam(self.mu, b * pos(1 - y)) - self.em
                out = lo(v) if out is None else small(out, v)
            if not bool(x > 0) and not bool(-x > per - 1):  # part of x may lie in [1 - h/b, 0]
                y = pos(-x)
                v = self.nu * b * (y - self.iota) - lam(self.mu, b * pos(per - 1 - y)) - self.em
                out = lo(v) if out is None else small(out, v)
        need(out is not None, "position")
        return arb.max(out, zero)


def phi1(m):
    """(S42): sup of |phi'(u)| over |u| >= m, phi(u) = u sech^2 u"""
    return up(arb.min(one, (8 * m + 1) * (-2 * m).exp())) if bool(m >= 0.5) else one


def phi0(m):
    """(S42): sup of |phi(u)| over |u| >= m"""
    return up(arb.min(arb("0.448"), 4 * m * (-2 * m).exp())) if bool(m > 0.8) else arb("0.448")


def g1(m):
    """(S42): sup of |(sech^2)'(u)| over |u| >= m"""
    return up(arb.min(arb("0.77"), 8 * (-2 * m).exp()))


def box(arg, details=False):
    T0, T1, a0, a1, frak_e = arg
    T, a = arb(T0).union(arb(T1)), arb(a0).union(arb(a1))
    B = Profile(T, a, arb(frak_e))
    b, h, mu, nu, L, ek, jp = B.b, B.h, B.mu, B.nu, B.L, B.ek, B.jp
    top_T = arb(T1)

    # ---- the cells: on the right s in [0, h - b + 0.1], on the left v = -s in [0, b + j_+ + 0.1]; "in": the cells that are needed to cover the half period [b - h, b]
    ratio = [B.per - 1 + arb("0.1") / b, 1 + (jp + arb("0.1")) / b]
    limit = [b, h - b]
    cells = []
    for side in (0, 1):
        row = []
        for i in range(CELLS):
            t = arb(2 * i + 1, 1) / (2 * CELLS) * ratio[side]
            q = t if side == 0 else -t
            m, m_, mp = B.m(q), B.m(q - 1), B.m(q + 1)
            row.append({"x": b * t, "q": q, "m": m, "m_": m_, "mp": mp, "g": up(sech2(m)), "g_": up(sech2(m_)), "in": not bool(b * t > limit[side])})
        cells.append(row)
    width = [up(b * ratio[side] / CELLS) for side in (0, 1)]

    def cum(row, side, f):
        """upper bounds for the integral of f from the zero to the far end of every cell"""
        out, s = [], zero
        for cell in row:
            s = up(s + width[side] * f(cell))
            out.append(s)
        return out

    def total(f, which):
        return up(cum(which[0], 0, f)[-1] + cum(which[1], 1, f)[-1])

    for side in (0, 1):
        row = cells[side]
        for c, G in zip(row, cum(row, side, lambda c: c["g_"])):
            c["G"] = G  # the function G: integral of ghat over [-b, s - b] on the right, over [-b - v, -b] on the left
        other = (lambda c: abs(b - c["x"])) if side == 0 else (lambda c: abs(h - b - c["x"]))
        for c, K in zip(row, cum(row, side, lambda c: half * c["g_"] * up(other(c)))):
            c["K"] = K  # the function K
    K_p = cum(cells[0], 0, lambda c: half * c["g"] * up(c["x"]))[-1]
    K_m = cum(cells[1], 1, lambda c: half * c["g"] * up(c["x"]))[-1]
    Gam = total(lambda c: c["g"], cells)
    # tau_*: the inner integral may start at every point of [-b - j_+, -b + eps_j]
    inner = up((jp + B.ej) * sech2(B.m(-1 + hull(-jp / b, B.ej / b))))
    tau = total(lambda c: c["g"] * up(c["G"] + inner), cells)
    Kst = up(nu * (2 * (K_p + K_m) + jp * Gam))

    # ---- D = w(s) + w(s + h), divided by T: Lemma S.9
    d0 = (h + 2 * K_m) / (1 - ek)
    for side in (0, 1):
        for c in cells[side]:
            x, K, G = c["x"], c["K"], c["G"]
            if side == 0:
                c["D"] = big(d0 + 2 * x + 4 * K, d0 * (G - 1) - 2 * x + 4 * K)
            else:
                c["D"] = big(d0 * (1 + G) - 2 * x + 4 * K, 2 * x)
    rows = [[c for c in cells[side] if c["in"]] for side in (0, 1)]  # from here on only one half period is needed
    top = big(*[c["D"] for row in rows for c in row])
    GL = big(*[c["G"] for row in rows for c in row])
    factor = up((1 + (1 + GL) / (2 * (1 - ek))) * tau)
    need(factor < 0.5, "the bound for D")
    Dmax = up(top / (1 - factor))
    need(4 * K_p <= h and h - 2 * K_p - tau * Dmax / 2 > 0, "Lemma S.9: 4 K_+ <= h, D(0) < 0")
    for row in rows:
        for c in row:
            c["D"] = up(c["D"] + factor * Dmax)
    lookup = [[math.nextafter(float(c["D"]), math.inf) for c in row] for row in rows]

    def Dat(q):
        """upper bound for |D|/T at s = q b modulo h"""
        per = B.per
        k = round(float(q.mid()) / float(per.mid()))
        r = 0.0
        for i in (-k - 1, -k, -k + 1):
            x = q + i * per
            for side, y in ((0, x), (1, -x)):
                u0, u1 = float((y / ratio[side]).lower()) * CELLS - 1e-6, float((y / ratio[side]).upper()) * CELLS + 1e-6
                i0, i1 = int(u0) if u0 > 0 else 0, min(len(rows[side]) - 1, int(u1) if u1 > 0 else -1)
                if i0 <= i1:
                    r = max(r, max(lookup[side][i0 : i1 + 1]))
        need(r > 0, "position")
        return arb(r)

    # ---- R_0 and the bound sy0 + chi sy1 for |zeta|: Lemma S.10
    beta = small(b - jp, B.z0)
    tail = up(sum((width[s] * c["g"] for s in (0, 1) for c in cells[s] if not bool(c["x"] < beta)), zero))
    R0 = up(2 * WMAX * b * (total(lambda c: c["g"] * up((-2 * c["m_"]).exp()), cells) + tail))
    den = 1 - (2 + Gam) * tau
    need(den > 0.5, "the bound for zeta")
    sy0 = up((L + (2 + Gam) * ((B.eta_psi + R0) / mu + WMAX * b * tau)) / den)
    sy1 = up((2 + Gam) * (WMAX * b * tau + (2 + WMAX) * b + Kst) / den)

    # ---- F (S42) and zeta_e (Lemma S.11), divided by T;  every quantity is a pair (part without chi, factor of chi)
    def F(m, g, D):
        first, second = D * phi1(m), D * g1(m)  # second: the factor of the bound for |zeta|
        if T0 > 0:
            first, second = arb.min(first, 2 * phi0(m) / arb(T0)), arb.min(second, g / arb(T0))
        return up(first + second * sy0), up(second * sy1)

    for side in (0, 1):
        row = rows[side]
        for c in row:
            c["D_"], c["Dp"] = Dat(c["q"] - 1), Dat(c["q"] + 1)
            c["F"], c["F_"] = F(c["m"], c["g"], c["D"]), F(c["m_"], c["g_"], c["D_"])
        for k in (0, 1):
            for c, s in zip(row, cum(row, side, lambda c: c["F_"][k])):
                c["FL%d" % k] = s
    jump = (zero, up((2 * b + 2) * Dmax))
    half_mass = lo(2 * (1 - ek))
    for k in (0, 1):
        F1 = total(lambda c: c["F"][k], rows)
        rough = up(Dmax * ((1 + 2 * WMAX * b if k == 0 else 0) + 2 * (sy0, sy1)[k]) * tau)
        FL = big(rows[0][-1]["FL%d" % k], rows[1][-1]["FL%d" % k])
        # (S44): |zeta_e(0)| <= base + tau S/half_mass and S <= |zeta_e(0)| (1 + GL) + FL + rough + tau S + (1 + GL) jump, S = sup |zeta_e|
        base = (F1 + rough + Gam * jump[k]) / half_mass
        q = 1 - tau - (1 + GL) * tau / half_mass
        need(q > 0.5, "the bound for zeta_e")
        S = up((base * (1 + GL) + FL + rough + (1 + GL) * jump[k]) / q)
        Y0 = up(base + tau * S / half_mass)
        for row in rows:
            for c in row:
                Y = up(Y0 * (1 + c["G"]) + c["FL%d" % k] + rough + tau * S + (1 + GL) * jump[k])
                c["Y%d" % k], c["M%d" % k] = Y, up((c["F"][k] + c["g"] * Y) / 2)  # M: bound for the derivative of N_e

    # ---- Section S6.6: N_e, divided by T, and the numbers (S45) to (S49)
    def Ne(m, g, D):  # (S37)
        r = D * g / 2
        return up(arb.min(r, (-2 * m).exp() / arb(T0)) if T0 > 0 else r)

    for row in rows:
        for c in row:
            c["N"], c["N_"], c["Np"] = Ne(c["m"], c["g"], c["D"]), Ne(c["m_"], c["g_"], c["D_"]), Ne(c["mp"], up(sech2(c["mp"])), c["Dp"])
    e = up(total(lambda c: c["N"] * c["N_"], rows) / h)
    A = [up(total(lambda c: c["M%d" % k] * (c["N_"] + c["Np"]), rows) / h) for k in (0, 1)]
    hat_e = up(top_T * nu * total(lambda c: c["N"] * c["g_"], rows))
    lag = hull(one, B.per - 1)  # every lag between b and h - b
    E2 = [
        up(nu * total(lambda c: c["g"] * up(arb.min(nu * (c["x"] + jp), WMAX * b) + sy0) * up(sech2(B.m(c["q"] - lag))), rows)),
        up(nu * total(lambda c: c["g"] * sy1 * up(sech2(B.m(c["q"] - lag))), rows)),
    ]
    tiny = up(2 * ek + 2 * nu * (total(lambda c: c["g"] * up((-2 * B.m(c["q"] + lag)).exp()), rows) + tail))
    need(e < 0.5 and tiny < 0.5, "e, c_o")
    dbar = up(top_T**2 * (1 + e) / (1 - tiny / 2))
    left = up(A[0] / (1 - e) + E2[0] + dbar * (A[1] / (1 - e) + E2[1]))
    right = lo((1 - dbar) / 2 * (2 - tiny - hat_e))
    need(left < right, "(S49): %.4g, %.4g" % (float(left), float(right)))
    values = dict(e1=B.eps[0], e2=B.eps[1], e3=B.eps[2], e4=B.eps[3], ej=B.eps[4], em=B.eps[5], e=e, hat_e=hat_e, tiny=tiny, tau=tau, Gam=Gam, d0=up(d0), Dmax=Dmax, sy0=sy0, sy1=sy1, A0=A[0], A1=A[1], B0=E2[0], B1=E2[1], left=left, right=right)
    values = {k: float(v) for k, v in values.items()}
    return (values, B, cells, rows) if details else values


def large(frak_e):
    """a >= A_LAST: the arithmetic of the list in the proof of Lemma S.12.  ok(x, y) checks x <= y; a term c b^n with b >= B is written as c B^(n-n') times b^n'."""
    B, count = arb(A_LAST), 0
    for i in range(16):  # the numbers (S27) decrease in b; so a = A_LAST is the worst case
        T = arb(TOP_T * i / 16).union(arb(TOP_T * (i + 1) / 16))
        P = Profile(T, B, frak_e)
        need(P.em <= 0.025 and P.ej <= 0.004 and P.L + P.em <= 0.81, "eps_m, eps_j")

    def ok(x, y):
        nonlocal count
        count += 1
        need(arb(x) <= arb(y), "large a, inequality %d: %s <= %s" % (count, x, y))

    q = lambda x: arb(x)
    T = arb(1) / 9
    E = (-q("1.2") * B).exp()  # the exponential e^{-1.2 b} at b = B
    ex = lambda c, rate: (q(c) - (q(rate) - q("1.2")) * B).exp()  # e^{c - rate b}/e^{-1.2 b} at b = B; it decreases in b if rate > 1.2
    # 1
    ok(2 * T / (1 - T * T) + q("0.004") / B, q("0.2252"))
    ok(2 / (1 - T * T) + q("0.004") / B, q("2.0252"))
    ok(q("2.0252") + q("0.2252") + q("0.2") / B, q("2.26"))
    # 2: rates of decay (decreasing functions of T, values at T = 1/9), pairs
    ok(abs((1 - T) * (1 - 2 * T / (1 - T * T)) - q(31) / 45), q("1e-15"))
    ok(2 * q("0.004") + q("0.02") + q("0.12"), q("0.15"))
    ok(ex(2 * (q("1.62") + q("0.15")), q(62) / 45), q(1) / 20)
    # 3: tails
    ok(abs((1 + T) * (1 - 4 * T / (1 - T * T)) - q(11) / 18), q("1e-15"))
    ok(q(11) / 18, (1 - T) - 2 * T / (1 - T))
    ok(q("0.1") + (1 + T) * 2 * q("0.004"), q("0.12"))
    ok(q(11) / 18, (1 - T) ** 2 / (1 + T) - q("0.1") / B)
    ok(4 * ex("1.86", q(11) / 9), 11)
    ok(q("2.26") * 11, 25)
    ok(2 * ex("1.84", q(16) / 9), 1)
    ok((2 + 1 / B) * ex("1.8", "1.42"), 1)
    # 4
    ok(q("2.24") * (q("2.26") * q("0.2") + 25), 58)
    ok(q("2.26") ** 2 * q("0.8"), 5)
    ok(B**11 * E, q("1e-3"))
    small_ = q("1e-3")  # all terms with tau_*, R_0, eta_1, eps_kappa in Lemmas S.9 to S.11 are smaller than this part of the main terms; see below
    # 5
    c1 = q("0.81") + LOG2
    G = (c1 + half) * 2 / (1 - T * T)
    ok(G, q("4.059"))
    ok(q("0.2252") + q("4.06") / B, q("0.327"))
    x = c1 / (1 - T)
    ok((x * x / 2 + x / (2 * (1 - T)) + 1 / (4 * (1 - T) ** 2)) / 2, q("1.3499"))
    x = q("0.2252") + c1 / B
    ok((x * x / 2 + x / (2 * B) + 1 / (4 * B * B)) / 2, q("0.01899"))
    d0, g, D = q("0.089"), q("0.327"), q("0.032")
    ok((q("2.0252") / B + q("0.038")) * (1 + small_), d0)
    for top in (d0 / B + 2 / B**2 + q("0.076") / B, d0 * g + q("0.076") / B, d0 * (1 / B + g) + q("5.44") / B**3, 2 * q("1.0252") / B**2):
        ok(top * (1 + small_), D)
    # 6
    z0, z1, Ks = q("0.79"), q("0.078"), q("0.127")
    ok(L_MAX * (1 + small_) + small_, z0)
    ok((1 + T) * (q("2.7") / B**2 + q("0.038") + q("0.2252") * g), Ks)
    ok((2 / B + g) * (q("3.12") / B + Ks) * (1 + small_) + small_ / B**3, z1)
    # 7
    F0, F1 = q("0.074"), q("0.005")
    ok(D * (q("2.24") + (1 + 2 * z0) / B), F0)
    ok(2 * D * z1, F1)
    e0, e1 = q("0.0123"), q("0.00083")
    jump = D * (2 + 2 / B)
    ok(F0 * g / 2 * (1 + 2 * small_), e0)
    ok((F1 * g + g * jump / B**2) / 2 * (1 + 2 * small_), e1)
    y0, y1 = q("0.005"), q("0.00034")
    ok((e0 * (1 / B + g) + F0 * g / B) * (1 + 2 * small_), y0)
    ok((e1 * (1 / B + g) + F1 * g / B + (1 / B + g) * jump / B**3) * (1 + 2 * small_), y1)
    M0, M1, n = q("0.0026"), q("0.00018"), D / 2
    ok((F0 / B**2 + y0) / 2, M0)
    ok((F1 / B**2 + y1) / 2, M1)
    # 8
    pair, h = q("0.8"), q("2.0252")
    A0, A1, B0, B1, e, he, th = q("1e-4"), q("1e-5"), q(3), q("0.2"), q("1e-3"), q("0.01"), q(60)
    ok(2 * M0 * n * pair, A0)
    ok(2 * M1 * n * pair, A1)
    ok((1 + T) * h * (WMAX + z0 / B) * pair, B0)
    ok((1 + T) * h * z1 * pair, B1)
    ok(n * n * pair, e)
    ok(T * (1 + T) * n * pair * h, he)
    ok(2 / B + 2 * (1 + T) * (h * q("0.2") + 25), th)
    # the terms with tau_*, R_0, eta_1, eps_kappa at b = B, relative to the main terms (b^n E decreases for n <= 11)
    tau, R0, eta, ek = 5 * B**2 * E, 58 * B**2 * E, B * E, E
    Gm = g * B
    ok(11 / q("1.2"), B)
    ok((1 + (2 + Gm) / (2 * (1 - ek))) * tau + ek, small_ / 2)  # f, eps_kappa in Lemma S.9
    ok((2 + Gm) * ((eta + R0) / (1 - T) + WMAX * B * tau), small_ / 2)  # Lemma S.10
    ok((2 + Gm) * tau, small_ / 2)
    ok((1 + 2 * WMAX * B + 2 * z0 + 1) * tau, small_ / 2)  # the terms Q in Lemma S.11 relative to the integral of F-bar, and tau_* S
    ok((1 + tau) / ((1 - ek) * (1 - tau - (2 + Gm) * tau)), 1 + small_)
    # (S49)
    db = T * T * (1 + e * B**6 * E) / (1 - th * B * E / 2)
    left = A0 * B**9 * E / (1 - e * B**6 * E) + B0 * B**2 * E + db * (A1 * B**11 * E / (1 - e * B**6 * E) + B1 * B**4 * E)
    right = (1 - db) / 2 * (2 - th * B * E - he * B**4 * E)
    ok(left, q("1e-2"))
    ok(q("0.9"), right)
    return count


TOP_T = math.nextafter(1 / 9, 1)  # a double-precision number > 1/9
L_MAX = up(LOG2 / (1 - arb(1) / 9))


def past(arg):
    """Lemma S.12(i): the number (4.23) for c in [c0, c1] and a_0 = A_FIRST; numbers() checks the inequalities marked in Sections 4 and 5.1 of extension.md"""
    return float(up(numbers(*arg, A_FIRST, False)["ex"]))


def job(arg):
    try:
        return arg, box(arg), None
    except ArithmeticError as error:
        return arg, None, str(error)


def main(workers, out=None):
    start, good, jobs, k = time.time(), [], [], 50
    ends = [0.79] + [0.8 + 0.2 * i / k for i in range(1, k)] + [1.0]
    need(arb(ends[0]) < arb(4) / 5, "the intervals of c cover [4/5, 1]")
    T_ends = [TOP_T * i / 16 for i in range(16)] + [TOP_T]
    a_ends = [A_FIRST * (A_LAST / A_FIRST) ** (i / 60) for i in range(60)] + [A_LAST]
    need(arb(T_ends[-1]) * 9 >= 1 and a_ends[0] == A_FIRST, "the boxes cover [0, 1/9]")
    with ProcessPoolExecutor(workers) as pool:
        values = list(pool.map(past, zip(ends, ends[1:])))
        need(max(values) <= FRAK_E, "frak_e_*")
        print("Lemma S.12(i): frak_e <= %.5g for c in [4/5, 1], a >= %g (%d intervals of c)" % (math.ceil(max(values) * 1e8) / 1e8, A_FIRST, len(values)))
        jobs = [(T0, T1, a0, a1, FRAK_E) for T0, T1 in zip(T_ends, T_ends[1:]) for a0, a1 in zip(a_ends, a_ends[1:])]
        while jobs:  # a box that fails is divided into four
            again = []
            for (T0, T1, a0, a1, f), r, error in pool.map(job, jobs, chunksize=4):
                if r is not None:
                    good.append((T0, T1, a0, a1, r))
                    continue
                need(a1 - a0 > 1e-3, "box %r: %s" % ((T0, T1, a0, a1), error))
                Tm, am = (T0 + T1) / 2, (a0 + a1) / 2
                again += [(t0, t1, u0, u1, f) for t0, t1 in ((T0, Tm), (Tm, T1)) for u0, u1 in ((a0, am), (am, a1))]
            jobs = again
    area = sum((Fraction(T1) - Fraction(T0)) * (Fraction(a1) - Fraction(a0)) for T0, T1, a0, a1, _ in good)
    need(area == Fraction(TOP_T) * (Fraction(A_LAST) - Fraction(A_FIRST)), "the boxes cover the region")  # they do not overlap by construction
    for u, v in ((7, 7.5), (7.5, 8.5), (8.5, 10), (10, 15), (15, 40)):
        part = [r for T0, T1, a0, a1, r in good if u <= a0 < v]
        print("boxes with a from %g to %g: %d, left-hand side of (S49) <= %.3g, right-hand side >= %.4f" % (u, v, len(part), max(r["left"] for r in part) * 1.006, math.floor(min(r["right"] for r in part) * 1e4) / 1e4))
    count = large(arb(FRAK_E))
    print("a >= %g: %d inequalities verified" % (A_LAST, count))
    if out:
        with open(out, "w") as file:
            file.write("[\n" + ",\n".join(json.dumps(dict(T=[T0, T1], a=[a0, a1], **r)) for T0, T1, a0, a1, r in sorted(good, key=lambda g: g[:4])) + "\n]\n")
    print("VERIFIED: %d boxes, %.0f s" % (len(good), time.time() - start))


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None)
