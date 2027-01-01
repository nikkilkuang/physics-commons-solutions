"""The inequalities of Section S3 of slope_bound.md (Lemma S.4), for all c in [0, 4/5] and all a >= a_1(c), in ball arithmetic (Arb).

python3 check_slope_tail.py BOXES_PER_UNIT_OF_C PROCESSES [OUT.json]

Equation numbers (S...) are those of slope_bound.md, the others those of extension.md.  Boxes of c, rounding and the meaning of `need` are as in check_tail_family.py (extension.md,
Section 4.3).  The function numbers() is the first part of the function chain() of that program, copied without any change (main() compares the two texts): it verifies the
inequalities marked in Sections 4 and 5.1 of extension.md, here with a_1(c) in place of a_0(c).  New is the function slope()."""

import inspect, json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from flint import arb
from check_tail_family import ETA, STEPS, Functions, below_zero, chain, largest, lo, need, positive_part, smallest, up

# (S1): c from, c to, a_1(c), True in the windows of type A
WINDOWS = [
    (0.0, 0.06, 3.6, True),
    (0.06, 0.2, 3.75, True),
    (0.2, 0.28, 3.85, True),
    (0.28, 0.32, 4.0, True),
    (0.32, 0.36, 4.3, True),
    (0.36, 0.5, 4.7, False),
    (0.5, 0.6, 4.85, False),
    (0.6, 0.7, 5.1, False),
    (0.7, 0.75, 5.35, False),
    (0.75, 0.8, 5.7, False),
]


def numbers(c0, c1, a0, second):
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

    return locals()


def slope(c0, c1, a1, second):
    """verifies the inequalities of Section S3 of slope_bound.md for c in [c0, c1] and a >= a1; returns the lower bound (S12) for P' and some other numbers"""
    n = numbers(c0, c1, a1, second)
    c, p, l, Phi, f, FF, a, one, zero, pos = [n[k] for k in "c p l Phi f FF a one zero pos".split()]
    eps, q, K, y, sig, ct, lam, X2, xlow, A0, m, g, rho, D, dt, h, H, w, phi, F0, qa, qz, mu_up = [
        n[k] for k in "eps q K y sig ct lam X2 xlow A0 m g rho D dt h H w phi F0 qa qz mu_up".split()
    ]
    need(X2 > 0 and A0 >= a, "(S5)")
    k1 = up(p * w * (1 + p * H))  # (5.10)
    inv_m, gam, gam1 = up(1 / m), up(Phi(rho - a)), up(Phi(rho - 2 * a))
    need(gam1 < 1, "(5.16)")
    speed = up(1 / c) if pos else None  # the number nu_1
    if second:  # (5.19), (5.20)
        v5 = lo(g - a)
        top = -X2 - D(v5)
        need(g > 0 and top < 0 and (pos or v5 >= 0), "(5.20), signs")
        need(c - 4 + p * (1 - sig) / (c + sig) >= 0 and (1 - c) * (p / (c + sig) - 2) >= 1, "(5.20), growth")
        gam2 = up(gam + Phi(-X2 - lam * g) / lam)
        need(gam2 < 1, "(5.20), gamma_2")
        gam3 = up(gam1 + (Phi(top) / lam if bool(v5 >= 0) else c * (Phi(top) - Phi(-X2)) + Phi(-X2) / lam))
        F3, Fhat = up(largest(phi, gam1, Phi(top))), up(Phi(a - l(one) + l(eps)))
        if bool(p / (c + sig) >= 5) and bool(A0 >= 3 * a):
            speed = one
    need(speed is not None, "nu_1 for c = 0")

    def Psi(N):
        """the numbers b, beta, n_a, n_b and the bound (S6) for N_2 that result from N_2 <= N"""
        b = up(p * w + phi * (1 + p * w) + k1 * N)  # (5.10)
        beta = up(phi + b)
        na = up(largest(1 + positive_part((1 + beta) * qz - (1 - beta)) * mu_up, qa + (1 + beta) * mu_up - c / p) + beta * (1 + qa))  # (5.12) for beta <= 1
        nb = up(((1 + inv_m) * na + 1 / F0) / (1 - gam1))  # (5.16)
        return b, beta, na, nb, up((F3 + gam3 * (Fhat * nb + 4 * speed)) / (1 - gam2) if second else (p * nb + 4) / c)

    growth = k1 * (1 + qa + (1 + qz) * mu_up) * (1 + inv_m) / (1 - gam1)
    growth = up(growth * (gam3 * Fhat / (1 - gam2) if second else p / c))
    need(growth < 1, "(S7)")
    N = zero
    for _ in range(100):
        N = Psi(N)[4]
        need(N < 1e6, "(S8): no bound for N_2")
    N = up(N * (1 + arb("1e-6")) + arb("1e-9"))
    b, beta, na, nb, value = Psi(N)
    need(value <= N and beta < 1, "(S8)")

    # ---- the integral with Q, (S10)
    top_x = a - l(one) + l(eps)
    U = lambda v: top_x + v - ((q + ct * (p * v).exp()) / (q + ct)).log() / ct  # (5.7)
    steps = []  # the pairs r_j, omega_j
    for k in range(STEPS - 1, 0, -4):  # d_j = k dt
        d = dt * k
        v = a - d
        if not bool(p / (ct + q * (-p * v).exp()) >= 2) or not bool(U(v) <= top_x) or not bool(f(xlow(v)) > 0):
            continue
        theta = up(Phi(-d + h[k]))
        if not bool(theta < 1) or not bool(theta / (1 - theta) < qa):
            break
        steps.append((up(theta / (1 - theta)), up((1 + 1 / lo(f(xlow(v)))) * Phi(U(v)) / Phi(top_x))))
    r = [s[0] for s in steps] + [qa]
    eQ = up(r[0] * (mu_up + (1 + inv_m) / F0))
    for j, (rj, omega) in enumerate(steps):
        eQ = up(eQ + positive_part(r[j + 1] - rj) * omega)

    # ---- the integral with M(v), (S11)
    if second:
        eM = up(mu_up * Phi(-X2) / lam)
    else:
        d = l(one) + ETA
        eM = up(p**4 / (c**3 * lam) * (-p * (X2 + y)).exp() * (y + d * (p * d * (1 / c - lam)).exp()) / F0)

    # ---- the lower bound (S12)
    low = p * (1 - beta) - beta - (p * Phi(-A0) + b) / F0 - (1 + beta) * (eQ + eM) - ((1 + beta) * qa + beta) * Phi(-X2) / lam - nb * gam
    need(low > 0, "(S12), sign")
    bound = lo(F0 * low)
    need(bound > 4, "(S12): %s" % bound)
    names = "bound beta b N na nb eQ eM growth X2 A0 g lam m rho phi w H qa qz mu F0".split()
    values = (bound, beta, b, N, na, nb, eQ, eM, growth, X2, A0, g, lam, m, rho, phi, w, H, qa, qz, mu_up, F0)
    return {k: float(v) for k, v in zip(names, values)}


def job(arg):
    i, c0, c1 = arg
    try:
        return arg, slope(c0, c1, *WINDOWS[i][2:]), None
    except ArithmeticError as error:
        return arg, None, str(error)


def main(per_unit, workers, out=None):
    start, jobs, failed, good = time.time(), [], [], {}
    old, new = inspect.getsource(chain), inspect.getsource(numbers)
    need(old.split("\n", 2)[2].split("    # ---- Section 5.2")[0] == new.split("\n", 1)[1].rsplit("    return locals()", 1)[0], "numbers() is a copy of the first part of chain()")
    for i, (c0, c1, *_) in enumerate(WINDOWS):
        k = max(2, int(per_unit * (c1 - c0)))
        ends = [c0 + (c1 - c0) * j / k for j in range(k)] + [c1]
        jobs += [(i, *pair) for pair in zip(ends, ends[1:])]
    with ProcessPoolExecutor(workers) as pool:
        while jobs:  # a box that fails is divided
            again = []
            for (i, c0, c1), values, error in pool.map(job, jobs, chunksize=2):
                if values is not None:
                    good.setdefault(i, []).append((c0, c1, values))
                elif c1 - c0 < 1e-4:
                    failed.append((WINDOWS[i], c0, c1, error))
                else:
                    again += [(i, c0, (c0 + c1) / 2), (i, (c0 + c1) / 2, c1)]
            jobs = again
    need(not failed, "%d boxes, the first one: %s" % (len(failed), failed[:1]))
    for i, (c0, c1, a1, second) in enumerate(WINDOWS):
        boxes = sorted(good[i], key=lambda box: box[0])
        need(boxes[0][0] == c0 and boxes[-1][1] == c1 and all(u[1] == v[0] for u, v in zip(boxes, boxes[1:])), "the boxes cover the window")
        col = lambda name: [box[2][name] for box in boxes]
        down, upward = lambda v: math.floor(v * 1e4) / 1e4, lambda v: math.ceil(v * 1e4) / 1e4  # the printed numbers are rounded in the safe direction
        print("c in [%s, %s], a >= %s, type %s: %d boxes; P' >= %.4f, beta <= %.4f, growth <= %.4f" % (c0, c1, a1, "BA"[second], len(boxes), down(min(col("bound"))), upward(max(col("beta"))), upward(max(col("growth")))))
    need(WINDOWS[0][0] == 0 and WINDOWS[-1][1] == 0.8 and all(u[1] == v[0] for u, v in zip(WINDOWS, WINDOWS[1:])), "the windows cover [0, 4/5]")
    if out:
        with open(out, "w") as file:
            rows = [json.dumps(dict(window=i + 1, c=[c0, c1], **v)) for i in sorted(good) for c0, c1, v in sorted(good[i], key=lambda box: box[0])]
            file.write("[\n" + ",\n".join(rows) + "\n]\n")
    print("VERIFIED: %d boxes, %.0f s" % (sum(len(v) for v in good.values()), time.time() - start))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else None)
