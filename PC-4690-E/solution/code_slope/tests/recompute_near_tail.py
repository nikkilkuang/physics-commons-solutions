"""Test (not a step of the proof): a second implementation of all numbers of Section S6 of slope_bound.md, in floating point and written from the text, against check_near_one_tail.py.

python3 recompute_near_tail.py PROCESSES [NUMBER [CELLS]]        NUMBER = 0: a few points and boxes, without (C)
CELLS: number of cells on each side of the zero in the program, for the points in (A) (the proof uses 240; with more cells the comparison is sharper)
Integrals are calculated with the midpoint rule with 6000 points per period, suprema on grids; the half period h is only known up to eps_j, so every number is calculated for five values of h.
(A) points (T, a): number of the program / own number;  for upper bounds >= 1, for lower bounds <= 1, and not far from 1.
(B) boxes of the proof: the number of the program for the box against the largest own number at the corners and at the centre of the box.
(C) a >= 40: the own numbers against the list 1 to 8 in the proof of Lemma S.12."""

import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import check_near_one_tail as program

exp, log, tanh = np.exp, np.log, np.tanh
ESTAR = 1.6e-4


def el(nu, u):
    return np.logaddexp(0, -2 * nu * np.asarray(u, float)) / nu


def first(T, a):
    """(S27), (S28)"""
    b, tm, tp = a / (1 - T * T), 1 - T, 1 + T
    c, p = tm / tp, 2 / tp
    Phi = lambda x: p / (c + exp(-p * x))
    L = log(2) / tm
    C = lambda nu: 2 ** (2 / nu) - 1
    e1 = ESTAR / tp + 2 * (ESTAR + 0.2 * Phi(0.2 - a)) / (tm * tp)
    e2 = (exp(2 * e1) - 1) / tm + 2 * C(tm) * exp(2 * e1) * b * exp(-2 * tm * b)
    ez = max(4 * e2 / 3, e1 + el(tm, (tm * b - L - e1) / tp))
    z0, z1 = (tm * b - 0.1) / tp, (tm * b + 0.1) / tp
    e3 = (exp(8 * e2 / 3) - 1) / tp + 2 * C(tm) * exp(8 * e2 / 3) * z1 * exp(-2 * tm * z0) + 2 * (b - z0) * exp(-2 * tm * z0 + 2 * L + 2 * e1)
    e4 = (exp(2 * e3) - 1) / tp + 2 * C(tp) * exp(2 * e3) * b * exp(-2 * tp * b) + 2 * (2 * T * b + 0.1) / tm * exp(-2 * (tm * b - el(tp, 0) - e3 - 0.1))
    ey = max(e3, e4) + el(tp, b - 1)
    ej = (ey / tm + ez / tp) / 2
    em = e1 + 4 * e2 / 3 + e3 + e4 + 4 * ej
    ok = [0.2 - ESTAR - 0.2 * Phi(0.2 - a) > tp * np.arctanh(T), tm * b - L - e1 - tp > 1, e2 < 0.5, ez < 0.1, el(tp, b) + e4 < 0.1, e3 + el(tp, 0) < 1, e3 + el(tp, b - 1) < 0.02, ej < 0.04]
    return dict(T=T, b=b, tm=tm, tp=tp, L=L, e1=e1, e2=e2, e3=e3, e4=e4, ej=ej, em=em, z0=z0, jp=2 * T * b / (1 - T * T) + ej, ok=all(ok))


def numbers(T, a, sign, n=6000):
    """all numbers for h = 2b/(1-T^2) + sign eps_j"""
    q = first(T, a)
    b, tm, tp, L, ej, em, z0, jp = (q[k] for k in ("b", "tm", "tp", "L", "ej", "em", "z0", "jp"))
    h = 2 * b / (1 - T * T) + sign * ej

    def into(s):  # the representative in I = [b - h, b]
        return b - np.mod(b - s, h)

    def mp(s):  # (S29)
        s = into(np.asarray(s, float))
        right = tm * s - el(tm, b - s) - em
        left = tp * (-s - jp) - el(tm, h - b + s) - em
        return np.maximum(np.where(s >= 0, right, left), 0)

    g = lambda s: 1 / np.cosh(mp(s)) ** 2
    # primitives of ghat and of ghat |s|/2 on a long interval; the grid contains the points where the functions jump only approximately, which is enough here
    grid = np.linspace(-2.2 * h, 2.2 * h, 12 * n + 1)
    mid = (grid[1:] + grid[:-1]) / 2
    step = grid[1] - grid[0]
    prim = lambda values: np.concatenate([[0], np.cumsum(values) * step])
    Pg, Pk = prim(g(mid)), prim(g(mid) * abs(mid) / 2)
    Ig, Ik = (lambda u, v: np.interp(v, grid, Pg) - np.interp(u, grid, Pg)), (lambda u, v: np.interp(v, grid, Pk) - np.interp(u, grid, Pk))
    lo, hi = -b - jp - 0.1, h - b + 0.1  # I^+
    plus = lo + (hi - lo) * (np.arange(n) + 0.5) / n
    dp = (hi - lo) / n
    I = b - h + h * (np.arange(n) + 0.5) / n
    di = h / n
    G = lambda s: abs(Ig(-b, s - b))
    K = lambda s: np.where(s >= 0, Ik(-b, np.minimum(s, b) - b), Ik(h - b + s, h - b))  # s in I
    Gam, Kp, Km = Ig(lo, hi), Ik(0, hi), Ik(lo, 0)
    tau = max((g(plus) * abs(Ig(z - b, plus - b))).sum() * dp for z in np.linspace(-jp, ej, 9))
    W0, W1 = tm * b - 0.1 - 2.3 * ej - L - em, tm * z0 - L - em
    ek = 2 * exp(-2 * W0)
    GL = G(I).max()
    # Lemma S.9, divided by T
    d0 = (h + 2 * Km) / (1 - ek)

    def first_part(s):
        return np.where(s >= 0, np.maximum(d0 + 2 * s + 4 * K(s), d0 * (G(s) - 1) - 2 * s + 4 * K(s)), np.maximum(d0 * (1 + G(s)) + 2 * s + 4 * K(s), -2 * s))

    f = (1 + (1 + GL) / (2 * (1 - ek))) * tau
    ends = np.array([b - h, b - 1e-9])
    DD = max(first_part(I).max(), first_part(ends).max()) / (1 - f)
    Dbar = lambda s: first_part(into(s)) + f * DD
    # Lemma S.10
    beta = min(b - jp, z0)
    tail = (g(plus) * (abs(plus) >= beta)).sum() * dp
    R0 = 2.24 * b * ((g(plus) * exp(-2 * mp(plus - b))).sum() * dp + tail)
    eta1 = (2 * W1 + 1) * exp(-2 * W1)
    Ks = tp * (2 * Kp + 2 * Km + jp * Gam)
    den = 1 - (2 + Gam) * tau
    zz0 = (L + (2 + Gam) * ((eta1 + R0) / tm + 1.12 * b * tau)) / den
    zz1 = (2 + Gam) * (1.12 * b * tau + 3.12 * b + Ks) / den
    # (S42), divided by T
    phi1 = lambda m: np.where(m < 0.5, 1, np.minimum(1, (8 * m + 1) * exp(-2 * m)))
    phi0 = lambda m: np.where(m <= 0.8, 0.448, np.minimum(0.448, 4 * m * exp(-2 * m)))
    g1 = lambda m: np.minimum(0.77, 8 * exp(-2 * m))
    second = lambda s: np.minimum(Dbar(s) * g1(mp(s)), g(s) / T)
    F = (lambda s: np.minimum(Dbar(s) * phi1(mp(s)), 2 * phi0(mp(s)) / T) + second(s) * zz0, lambda s: second(s) * zz1)
    out = dict(e1=q["e1"], e2=q["e2"], e3=q["e3"], e4=q["e4"], ej=ej, em=em, tau=tau, Gam=Gam, d0=d0, Dmax=DD, sy0=zz0, sy1=zz1)
    # Lemma S.11
    A, B, M = [], [], []
    nbar = lambda s: np.minimum(g(s) * Dbar(s) / 2, exp(-2 * mp(s)) / T)
    Q = (DD * (1 + 2.24 * b + 2 * zz0) * tau, DD * 2 * zz1 * tau)
    J = (0, (2 * b + 2) * DD)
    s0 = []
    for i in (0, 1):
        PF = prim(F[i](mid))
        Fs = lambda s: abs(np.interp(s - b, grid, PF) - np.interp(-b, grid, PF))
        base = F[i](I).sum() * di + Q[i] + Gam * J[i]
        # S <= y0 (1 + GL) + max F_* + Q + tau S + (1 + GL) J,  y0 = (base + tau S)/(2 (1 - eps))
        most = Fs(ends).max()
        S = (base / (2 * (1 - ek)) * (1 + GL) + most + Q[i] + (1 + GL) * J[i]) / (1 - tau - (1 + GL) * tau / (2 * (1 - ek)))
        y0 = (base + tau * S) / (2 * (1 - ek))
        s0.append((y0, S))
        y = lambda s: y0 * (1 + G(s)) + Fs(s) + Q[i] + tau * S + (1 + GL) * J[i]
        Mi = (F[i](I) + g(I) * y(I)) / 2
        M.append((Mi / g(I)).max())
        A.append((Mi * (nbar(I - b) + nbar(I + b))).sum() * di / h)
    # Section S6.6
    e = (nbar(I) * nbar(I - b)).sum() * di / h
    hat = T * tp * (nbar(I) * g(I - b)).sum() * di
    lags = np.linspace(b, h - b, 9)
    theta = 2 * ek + 2 * tp * (max((g(I) * exp(-2 * mp(I + t))).sum() * di for t in lags) + tail)
    dbar = (1 + e) * T * T / (1 - theta / 2)
    size = np.minimum(tp * (abs(I) + jp), 1.12 * b) + zz0
    B = [tp * max((g(I) * size * g(I - t)).sum() * di for t in lags), tp * zz1 * max((g(I) * g(I - t)).sum() * di for t in lags)]
    left = A[0] / (1 - e) + B[0] + dbar * (A[1] / (1 - e) + B[1])
    right = (1 - dbar) / 2 * (2 - theta - hat)
    out.update(e=e, hat_e=hat, tiny=theta, A0=A[0], A1=A[1], B0=B[0], B1=B[1], left=left, right=right)
    extra = dict(h=h, b=b, L=L, jp=jp, Kp=Kp, Km=Km, Ks=Ks, R0=R0, eta1=eta1, ek=ek, y00=s0[0][0], y01=s0[1][0], S0=s0[0][1], S1=s0[1][1], M0=M[0], M1=M[1], nb=DD / 2, K_right=K(I[I >= 0]).max(), K_left=K(I[I < 0]).max(), W0=W0, W1=W1)
    marks = q["ok"] and W0 > 1 and W1 > 1 and 4 * Kp <= h and h - 2 * Kp - tau * DD / 2 > 0 and f < 0.5 and den > 0.5 and 1 - tau - (1 + GL) * tau / (2 * (1 - ek)) > 0.5 and e < 0.5 and theta < 0.5 and left < right
    return out, extra, marks


SIGNS = (-1, -0.5, 0, 0.5, 1)


def worst(T, a):
    rows = [numbers(T, a, s) for s in SIGNS]
    own = {k: (min if k == "right" else max)(r[0][k] for r in rows) for k in rows[0][0]}
    extra = {k: max(r[1][k] for r in rows) for k in rows[0][1]}
    return own, extra, all(r[2] for r in rows)


def point(arg):
    T, a, cells = arg
    keep, program.CELLS = program.CELLS, cells
    try:
        return arg, program.box((T, T, a, a, ESTAR)), worst(T, a)
    finally:
        program.CELLS = keep


def box(arg):
    T0, T1, a0, a1 = arg
    pts = [worst(max(T, 1e-5), a) for T, a in ((T0, a0), (T0, a1), (T1, a0), (T1, a1), ((T0 + T1) / 2, (a0 + a1) / 2))]
    own = {k: (min if k == "right" else max)(p[0][k] for p in pts) for k in pts[0][0]}
    return arg, program.box((T0, T1, a0, a1, ESTAR)), (own, None, all(p[2] for p in pts))


def large(arg):
    """(C): own number / bound of the list"""
    T, a = arg
    o, x, marks = worst(T, a)
    b = x["b"]
    E = exp(-1.2 * b)
    bound = {
        "1. L + eps_m": (x["L"] + o["em"], 0.81),
        "1. j_+": (x["jp"], 0.2252 * b),
        "1. h": (x["h"], 2.0252 * b),
        "3. eps_kappa": (x["ek"], E),
        "3. eta_1": (x["eta1"], b * E),
        "4. R_0": (x["R0"], 58 * b**2 * E),
        "4. tau_*": (o["tau"], 5 * b**2 * E),
        "5. Gamma_*": (o["Gam"], min(0.327 * b, x["jp"] + 4.06)),
        "5. K_+": (x["Kp"], 1.35),
        "5. K_-": (x["Km"], 0.019 * b**2),
        "5. K(s), s > 0": (x["K_right"], 0.019 * b**2),
        "5. K(-v)": (x["K_left"], 1.36),
        "5. d_0": (o["d0"], 0.089 * b**2),
        "5. D": (o["Dmax"], 0.032 * b**3),
        "6. z_0": (o["sy0"], 0.79),
        "6. K_*": (x["Ks"], 0.127 * b**2),
        "6. z_1": (o["sy1"], 0.078 * b**3),
        "7. zeta_e(0), 0": (x["y00"], 0.0123 * b**5),
        "7. zeta_e(0), 1": (x["y01"], 0.00083 * b**7),
        "7. zeta_e, 0": (x["S0"], 0.005 * b**6),
        "7. zeta_e, 1": (x["S1"], 0.00034 * b**8),
        "7. M_0": (x["M0"], 0.0026 * b**6),
        "7. M_1": (x["M1"], 0.00018 * b**8),
        "7. n": (x["nb"], 0.016 * b**3),
        "8. A_0": (o["A0"], 1e-4 * b**9 * E),
        "8. A_1": (o["A1"], 1e-5 * b**11 * E),
        "8. B_0": (o["B0"], 3 * b**2 * E),
        "8. B_1": (o["B1"], 0.2 * b**4 * E),
        "8. e": (o["e"], 1e-3 * b**6 * E),
        "8. hat e": (o["hat_e"], 0.01 * b**4 * E),
        "8. theta": (o["tiny"], 60 * b * E),
    }
    return arg, {k: u / v for k, (u, v) in bound.items()}, marks


if __name__ == "__main__":
    workers, number = int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 12
    rng = np.random.default_rng(2)
    top = program.TOP_T
    points = [(top, 7.0), (1e-4, 7.0), (0.02, 7.0), (top, 12.0), (0.06, 25.0), (top, 40.0)] + [(float(t), float(a)) for t, a in zip(top * rng.random(number), 7 * (40 / 7) ** (rng.random(number) ** 2))]
    Ts, As = [top * i / 16 for i in range(17)], [7.0 * (40 / 7) ** (i / 60) for i in range(61)]
    picks = [(15, 0), (0, 0), (3, 0)] + [(int(i), int(j)) for i, j in zip(rng.integers(16, size=number), 59 * rng.random(number) ** 2)]
    boxes = [(Ts[i], Ts[i + 1], As[j], As[j + 1]) for i, j in picks]
    if number == 0:
        points, boxes = points[:4], boxes[:2]
    far = [(T, a) for T in (1e-6, 0.03, 0.08, 1 / 9) for a in (40.0, 55.0, 90.0, 200.0)]
    wrong = []
    FINE = int(sys.argv[3]) if len(sys.argv) > 3 else program.CELLS
    with ProcessPoolExecutor(workers) as pool:
        for title, rows in (("(A) %d points" % len(points), list(pool.map(point, [(T, a, FINE) for T, a in points]))), ("(B) %d boxes" % len(boxes), list(pool.map(box, boxes)))):
            print(title + ": number of the program / own number, smallest and largest quotient")
            for k in rows[0][2][0]:
                v = [r[1][k] / r[2][0][k] for r in rows]
                bad = max(v) > 1 + 1e-9 if k == "right" else min(v) < 1 - 1e-4  # 1e-4: errors of the midpoint rule at the jumps of ghat
                wrong += [title[:3] + " " + k] if bad else []
                print("  %-6s %9.4f %9.4f  %s" % (k, min(v), max(v), "WRONG" if bad else ""))
            bad = [r[0] for r in rows if not r[2][2]]
            wrong += ["conditions at %r" % (x,) for x in bad]
            print("  all conditions are true with the own numbers: %s" % (not bad))
        rows = list(pool.map(large, far if number else far[:1]))
        print("(C) a >= 40, %d points: own number / bound of the list, largest quotient (must be <= 1)" % len(far))
        for k in rows[0][1]:
            v = max(r[1][k] for r in rows)
            wrong += ["(C) " + k] if v > 1 else []
            print("  %-18s %9.4f  %s" % (k, v, "WRONG" if v > 1 else ""))
        print("  all conditions are true: %s" % all(r[2] for r in rows))
        wrong += [] if all(r[2] for r in rows) else ["conditions for large a"]
    print("no contradiction" if not wrong else "%d WRONG: %s" % (len(wrong), "; ".join(wrong[:6])))
