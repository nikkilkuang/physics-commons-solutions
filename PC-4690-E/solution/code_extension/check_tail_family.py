"""The scalar inequalities of Sections 4 and 5 of extension.md (Lemma 4.1), for all c in [0, 1] and all a >= a_0(c), in ball arithmetic (Arb).

python3 check_tail_family.py BOXES_PER_UNIT_OF_C PROCESSES [OUT.json]

The numbers (4.x) and (5.x) are those of extension.md.  Every window is divided into boxes [c0, c1].  A box is treated as one ball c; every number below is a ball that contains the
number of the text for all c in the box, or (after lo or up) a lower or an upper bound of it for all these c, see "Rounding" in Section 4.3.  A comparison of balls is True only if it
holds for all points of the balls, and `need` stops the computation of the box otherwise.  Floating-point numbers are used only to choose t_0, rho, d_0, v_0 and N.
"""

import json, sys, time
from concurrent.futures import ProcessPoolExecutor
from flint import arb, ctx

ctx.prec = 80
ETA = arb("0.03")
STEPS = 300  # number of steps for the integrals over [0, a_0]

# c from, c to, a_0, True if the second bound (5.19) for N_2 is used
WINDOWS = [
    (0.0, 0.28, 3.6, True),
    (0.28, 0.32, 3.8, True),
    (0.32, 0.4, 3.8, False),
    (0.4, 0.7, 3.7, False),
    (0.7, 0.8, 4.0, False),
    (0.8, 0.9, 4.4, False),
    (0.9, 1.0, 4.8, False),
]
# (3.1): c from, c to, a_0(c); the same double-precision numbers as in certify_family.py
LEVELS = [(0.0, 0.28, 3.6), (0.28, 0.34, 3.8), (0.34, 0.4, 3.8), (0.4, 0.7, 3.7), (0.7, 0.8, 4.0), (0.8, 0.9, 4.4), (0.9, 1.0, 4.8)]


def need(ok, what):
    if ok is not True:
        raise ArithmeticError("NOT VERIFIED: " + what)


def lo(x):
    return arb(x.lower())


def up(x):
    return arb(x.upper())


def largest(first, *others):
    for x in others:
        first = arb.max(first, x)
    return first


def smallest(first, *others):
    for x in others:
        first = arb.min(first, x)
    return first


def positive_part(x):
    return largest(x, arb(0))


class Functions:
    """the functions of Section 4.1 for all c in [c0, c1].  l (argument >= 0), Phi, f_c and FF (argument >= 0) decrease in c and increase in the argument; so two values enclose the range"""

    def __init__(self, c0, c1):
        self.c0, self.c1 = arb(c0), arb(c1)
        self.c = self.c0.union(self.c1)
        self.p = 1 + self.c

    @staticmethod
    def l_(c, u):
        return u if c == 0 else (c * u).log1p() / c

    @staticmethod
    def Phi_(c, x):
        return (1 + c) / (c + (-(1 + c) * x).exp())

    @staticmethod
    def FF_(c, x):
        return Functions.l_(c, ((1 + c) * x).exp()) - Functions.l_(c, arb(1)) - x

    def enclose(self, g, x):
        return lo(g(self.c1, lo(x))).union(up(g(self.c0, up(x))))

    def l(self, u):
        """(3.11)"""
        return self.enclose(self.l_, u)

    def Phi(self, x):
        """(4.1)"""
        return self.enclose(self.Phi_, x)

    def f(self, x):
        return self.Phi(x) - 1

    def FF(self, x):
        """(4.4): the integral of f_c from 0 to x"""
        return self.enclose(self.FF_, x)

    def Lam(self, x):
        """(4.4): log Phi"""
        return (self.p / (self.c + (-self.p * x).exp())).log()

    def dLam(self, x):
        """(4.4): p - c Phi(x) = p / (1 + c e^{px})"""
        return self.p / (1 + self.c * (self.p * x).exp())


def below_zero(g, a, b):
    """floating point only: a number slightly below the zero of the increasing function g in [a, b]"""
    for _ in range(60):
        m = (a + b) / 2
        if g(m) < 0:
            a = m
        else:
            b = m
    return a * (1 - 1e-9)


def chain(c0, c1, a0, second=False):
    """verifies all inequalities marked in Sections 4 and 5 for c in [c0, c1] and a >= a0; returns some of the numbers"""
    T = Functions(c0, c1)
    c, p, l, Phi, f, FF, Lam, dLam = T.c, T.p, T.l, T.Phi, T.f, T.FF, T.Lam, T.dLam
    a, one, zero = arb(a0), arb(1), arb(0)
    pos = c0 > 0  # all c in the box are positive

    # ---- Section 4.3: the numbers of the window ---------------------------------------------------------------------------------------------------
    eps, q, K = (-p * a).exp(), (p * ETA).exp(), (p * l(one)).exp()  # (4.7)
    y = a - l(one) - ETA
    sig = (-p * y).exp()
    ct = c + q * (K - 1) * eps
    need(y > 2, "(4.7)")
    lam = lo(FF(y) / y)  # (4.8)
    t0 = arb(below_zero(lambda t: float((FF(arb(t)) - y).upper()), 0.1, a0))
    need(lam > 0 and FF(t0) <= y and t0 > 0, "(4.8)")
    X2 = ((q + ct / eps) / (q + ct)).log() / ct - 2 * a + l(one) - l(eps)  # (4.9)
    if not bool(2 * sig <= 1 - c):
        need(pos, "(4.9): c > 0")
        X2 = X2 - 2 * sig / (c * p)
    X2 = lo(X2)
    neg = positive_part(-X2)
    xlow = lambda v: v - l(eps * (p * v).exp()) + l(eps) - ETA  # (4.14)
    dz = up(neg / lam)  # (4.10)
    A0 = lo(X2 + lam * t0)
    m = lo(smallest(f(xlow(t0)), lam - neg / a))
    need(A0 > 0 and m > 0, "(4.10)")
    g = lo((1 + lam) * t0 - 2 * a + X2 + (c * (l(one) - l((-p * A0 / c).exp())) if pos else 0))  # (4.11)
    need(g > -a, "(4.11)")
    rho = 1.0  # (4.12)
    for _ in range(200):
        rho = min(float((l(one) / m + l(eps * (p * arb(rho)).exp())).upper()), 60.0)
    rho = arb(rho * (1 + 1e-6) + 1e-6)
    need(l(one) / m + l(eps * (p * rho).exp()) < rho and rho < a, "(4.12)")
    mono = c - 3 + p * (1 - sig) / (c + sig)  # (4.13), first condition
    if pos:  # (4.13), second condition
        last = Lam(y) - y * dLam(y)
        other = y * y * (1 - c) ** 2 / c + Lam(t0) * last / c - (p * y / c) ** 2 * sig
        if bool(last > 0) and (bool(other > mono) or not bool(mono > 0)):
            mono = other
    need(mono > 0, "(4.13)")

    # ---- Section 4.5: the past of the pulse ---------------------------------------------------------------------------------------------------------
    need(X2 >= 0 or g <= 0, "(4.19), first part")
    need(pos or g >= 0, "(4.19), second part")

    def D(v):  # a lower bound for all c in the box if v is a ball
        if bool(v >= 0):
            return lam * v
        need(pos, "D: c > 0")
        return v / lo(c) if bool(v < 0) else (lo(v) / lo(c)).union(up(v) * lam)

    dt = a / STEPS
    e = [(-p * dt * i).exp() for i in range(STEPS + 1)]
    h, ex = [
        zero
    ], zero  # h[i]: upper bound of hbar(i dt), (4.21); on [i dt, (i+1) dt] the first entry of the maximum is largest at the left end, the second one at the right end
    for i in range(STEPS):
        h.append(up(h[-1] + dt * largest(Phi(-a - dt * i + rho), Phi(-X2 - D(g + a - dt * (i + 1))))))
        ex = up(
            ex + (l(e[i]) - l(e[i + 1])) * ((p * h[-1]).exp() - 1)
        )  # the integral in (4.23); the factor of the bracket has the primitive -l(e^{-pt})
    if bool(g >= 0):  # (4.22)
        tail = l((-p * (X2 + lam * g)).exp()) / lam
    else:
        need(pos and g < 0, "(4.22)")
        tail = -g * Phi(-X2 - g / c) + l((-p * X2).exp()) / lam
    H = up(largest(h[-1], l(eps * (p * rho).exp()) + tail))
    last = up(eps * ((p * H).exp() - 1))
    ex = up(ex + last)  # (4.23)
    need(ex < ETA, "(4.23)")
    w = up(ex + last)  # (4.24)
    phi = up(Phi(-a + H))
    need(phi < 1, "(4.24)")
    j0 = up(positive_part(dz - g) * positive_part(f(-X2 - D(g))))

    # ---- Section 5.1: Q and M ------------------------------------------------------------------------------------------------------------------------
    need(j0 == 0 or (p * j0).exp() <= p * (1 - phi), "(5.4)")
    F0 = lo(Phi(y))
    qa = phi / (1 - phi)  # (5.5); on [i dt, (i+1) dt] delta(t) is largest at the left end, W_+(t) and hbar(t) at the right end
    for i in range(STEPS):
        t, t1 = dt * i, dt * (i + 1)
        delta = up(smallest(q * (-p * (t - l(one) + l(e[i]))).exp(), one))
        W = up((-p * (y - t1 + l(one) - l(e[i + 1]))).exp())
        if bool(2 * delta >= 1):  # (5.6)
            R = p * (c / W + delta) / (1 + c / W) ** 2
        elif pos:
            W = smallest(W, c / (1 - 2 * delta))
            R = p * W * (c + W * delta) / (c + W) ** 2
        else:
            R = p / (4 * (1 - delta))  # the maximum over all W > 0 for c > 0; not smaller than delta, the value for c = 0
        qa = up(qa + dt * smallest(Phi(-t + h[i + 1]), one) * R)
    need(qa < 1, "(5.5)")
    qz, d0 = qa, None
    if second:
        U = lambda v: a - l(one) + l(eps) + v - ((q + ct * (p * v).exp()) / (q + ct)).log() / ct
        k = int(below_zero(lambda d: float(U(a - arb(d)).upper()), 0.0, a0 - 1) / float(dt))
        d0 = dt * k
        need(k >= 1 and U(a - d0) <= 0 and p / (ct + q * (-p * (a - d0)).exp()) >= 2, "(5.7)")
        r = largest(phi, Phi(-d0 + h[k]))
        need(r < 1, "(5.7)")
        qz = up(smallest(qa, r / (1 - r)))  # (5.8)
    mu_low = lo(p * (1 - Phi(neg) / F0))  # (5.9)
    mu_up = None
    for k in range(2, 60):
        v = arb(k) / 16
        fv = f(xlow(v))
        if bool(v < a) and bool(fv > 0):
            value = up(1 / p + p * v / (1 + c * (p * (y - FF(v))).exp()) + 1 / (p * fv))
            mu_up = value if mu_up is None else smallest(mu_up, value)

    # ---- Section 5.2: the constants of Steps 1 to 5 ---------------------------------------------------------------------------------------------------
    k1 = up(p * w * (1 + p * H))  # (5.10)
    need(pos or dz == 0, "(5.13)")
    long = up(1 + dz * p * p / (4 * c)) if pos else one  # the last factor in (5.12) and (5.13)
    inv_m = up(1 / m)
    gam, gam1 = up(Phi(rho - a)), up(Phi(rho - 2 * a))
    need(gam1 < 1, "(5.16)")
    x1 = up(1 / c) if pos else None
    if second:  # (5.19), (5.20)
        v5 = lo(g - a)
        top = -X2 - D(v5)
        need(X2 > 0 and g > 0 and top < 0, "(5.20), signs")
        need(c - 4 + p * (1 - sig) / (c + sig) >= 0 and (1 - c) * (p / (c + sig) - 2) >= 1, "(5.20), growth")
        gam2 = up(gam + Phi(-X2 - lam * g) / lam)
        need(gam2 < 1, "(5.20), gamma_2")
        gam3 = gam1 + (Phi(top) / lam if bool(v5 >= 0) else c * (Phi(top) - Phi(-X2)) + Phi(-X2) / lam)
        gam3 = up(gam3)
        F3 = up(largest(phi, gam1, Phi(top)))
        Fhat = up(Phi(a - l(one) + l(eps)))
        if bool(p / (c + sig) >= 5) and bool(A0 >= 3 * a):
            x1 = one
    need(x1 is not None, "(5.18): x_1 for c = 0")

    def Psi(theta, N):
        """theta = 0 or 1: the numbers b, beta, n_a, n_b and Psi_theta(N) of Section 5.3"""
        b = up(theta * (p * w + phi * (1 + p * w)) + k1 * N)  # (5.10)
        beta = up(theta * phi + b)
        if theta == 1:  # (5.12), (5.16); the positive parts in (5.12) are zero because of (5.25)
            na = up((largest(one, qa + (1 + beta) * mu_up - c / p) + beta * (1 + qa)) * long)
            nb = up(((1 + inv_m) * na + 1 / F0) / (1 - gam1))
            J = zero
        else:  # (5.13), (5.16), (5.18)
            na = up(beta * (1 + qa + (1 + qz) * mu_up) * long)
            nb = up((1 + inv_m) * na / (1 - gam1))
            J = up(x1 / (1 - phi) * (na * (1 + inv_m) + gam * nb))
        value = (theta * F3 + gam3 * Fhat * (nb + J)) / (1 - gam2) if second else p / c * (nb + J)
        return b, beta, na, nb, up(value)

    # ---- Section 5.3: conclusion ------------------------------------------------------------------------------------------------------------------------
    hom = Psi(0, one)[4]
    need(hom < 1, "(5.24)")
    N = zero
    for _ in range(80):
        N = Psi(1, N)[4]
        need(N < 1e6, "(5.25): no bound for N_2")
    N = up(N * (1 + arb("1e-6")) + arb("1e-9"))
    b, beta, na, nb, value = Psi(1, N)
    bracket = 1 - beta - (1 + beta) * qz
    need(value <= N and beta < 1 and bracket > 0, "(5.25)")
    v0 = zero
    for k in range(1, 200):  # (5.26)
        v = arb(k) / 32
        Y, Yv = (-p * y).exp(), (-p * (y - FF(v))).exp()
        rv, sv = (c + Y) / (c + Yv), p * Yv / (c + Yv)
        if not bool(v <= t0) or not bool(rv - beta * (1 + qa) - qa - (1 + beta) * smallest(1 - rv + v * sv, Phi(v) * v * sv) >= 0):
            break
        v0 = v
    need(-X2 - lam * v0 <= 0, "(5.26)")
    kappa = up(Phi(-X2 - lam * v0) / lam + dz * p * Phi(-X2 - lam * a))
    bad = up(inv_m * positive_part((1 + beta) * qa - (1 - beta)))
    per = lo(-b / F0 - beta + mu_low * bracket - na * kappa - nb * gam - bad)  # (5.27)
    need(per > 0, "(5.27)")
    names = "per hom ex mono X2 g m A0 t0 lam rho H phi w qz qa mu_low mu_up beta b N na nb v0 j0 dz d0".split()
    values = (per, hom, ex, lo(mono), X2, g, m, A0, t0, lam, rho, H, phi, w, qz, qa, mu_low, mu_up, beta, b, N, na, nb, v0, j0, dz, d0)
    return {k: None if v is None else float(v) for k, v in zip(names, values)}


def job(arg):
    i, c0, c1 = arg
    try:
        return arg, chain(c0, c1, *WINDOWS[i][2:]), None
    except ArithmeticError as error:
        return arg, None, str(error)


def main(per_unit, workers, out=None):
    start, jobs, failed, good = time.time(), [], [], {}
    for i, (c0, c1, *_) in enumerate(WINDOWS):
        k = max(2, int(per_unit * (c1 - c0)))
        ends = [c0 + (c1 - c0) * j / k for j in range(k)] + [c1]
        jobs += [(i, *pair) for pair in zip(ends, ends[1:])]
    with ProcessPoolExecutor(workers) as pool:
        while jobs:  # a box that fails is divided
            again = []
            for (i, c0, c1), numbers, error in pool.map(job, jobs, chunksize=2):
                if numbers is not None:
                    good.setdefault(i, []).append((c0, c1, numbers))
                elif c1 - c0 < 1e-4:
                    failed.append((WINDOWS[i], c0, c1, error))
                else:
                    again += [(i, c0, (c0 + c1) / 2), (i, (c0 + c1) / 2, c1)]
            jobs = again
    need(not failed, "%d boxes, the first one: %s" % (len(failed), failed[:1]))
    for i, (c0, c1, a0, _) in enumerate(WINDOWS):
        boxes = sorted(good[i], key=lambda box: box[0])
        need(boxes[0][0] == c0 and boxes[-1][1] == c1 and all(u[1] == v[0] for u, v in zip(boxes, boxes[1:])), "the boxes cover the window")
        col = lambda name: [box[2][name] for box in boxes]
        print(
            "c in [%s, %s], a >= %s: %d boxes; (5.27) >= %.3f, (5.24) <= %.3f, (4.23) <= %.4f, (4.13) >= %.4f"
            % (c0, c1, a0, len(boxes), min(col("per")), max(col("hom")), max(col("ex")), min(col("mono")))
        )
    for c0, c1, a0 in LEVELS:  # every c with a_0(c) = a0 lies in a window with this a_0
        cuts = sorted({c0, c1} | {x for W in WINDOWS for x in W[:2] if c0 < x < c1})
        for u, v in zip(cuts, cuts[1:]):
            need(any(W[0] <= u and v <= W[1] and W[2] == a0 for W in WINDOWS), "the windows cover the level")
    need(LEVELS[0][0] == 0 and LEVELS[-1][1] == 1 and all(u[1] == v[0] for u, v in zip(LEVELS, LEVELS[1:])), "the levels cover [0, 1]")
    if out:
        with open(out, "w") as file:
            rows = [json.dumps(dict(window=i + 1, c=[c0, c1], **q)) for i in sorted(good) for c0, c1, q in sorted(good[i], key=lambda box: box[0])]
            file.write("[\n" + ",\n".join(rows) + "\n]\n")
    print("VERIFIED: %d boxes, %.0f s" % (sum(len(v) for v in good.values()), time.time() - start))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else None)
