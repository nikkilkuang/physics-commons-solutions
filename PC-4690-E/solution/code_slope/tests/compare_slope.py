"""Test (not a step of the proof): all bounds of Section S3 of slope_bound.md against orbits computed by time integration (floating point).

python3 compare_slope.py PROCESSES

For some c and some a >= a_1(c) the slow orbit, its derivative xi with respect to a and P'(a) are computed (functions orbit() of compare_tail.py), and every inequality of Section S3 is
evaluated with the numbers that check_slope_tail.py uses for this c and the window.  The proof assumes P' <= 4, which is false for these orbits; so the bound (S6) is tested with the true
value of P' in place of 4, that is, for N_2 - (P' - 4)^+ * (the coefficient of P')."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
for folder in ("..", "../../code_extension", "../../code_extension/tests"):
    sys.path.append(os.path.join(HERE, folder))
import check_slope_tail as tail
from compare_tail import orbit


def one(arg):
    c, a1, second, a = arg
    k = tail.slope(c, c, a1, second)
    p, B = 1 + c, k["bound"] / k["F0"]
    Phi = lambda x: p / (c + np.exp(-p * np.asarray(x, float)))
    dPhi = lambda x: Phi(x) * (p - c * Phi(x))
    x, P = orbit(a, c)
    da = 1e-4
    (xm, Pm), (xp, Pp) = orbit(a - da, c), orbit(a + da, c)
    Pi = (Pp - Pm) / (2 * da)
    m = 600000
    g = np.linspace(-3 * a, P, m + 1)
    d = g[1] - g[0]
    X = x(g)
    F, G, Fa = Phi(X), dPhi(X), Phi(x(g - a))
    dx = 1 - Fa
    # xi on [0, P] as a difference quotient, elsewhere by xi(s + P) = xi(s) - P' x'(s)
    s0 = np.mod(g, P)
    shift = np.round((g - s0) / P)
    last = g >= P - 1e-12
    s0, shift = np.where(last, P, s0), np.where(last, 0, shift)
    top = min(P, Pm, Pp) - 1e-9
    inner = np.clip(s0, 0, top)
    xi = np.where(s0 > top, -Pi * (1 - Phi(x(-a))), (xp(inner) - xm(inner)) / (2 * da)) - shift * Pi * dx
    I = lambda v: np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * d)])
    integral = lambda v, s, t: float(np.interp(t, g, I(v)) - np.interp(s, g, I(v)))
    at = lambda v, t: float(np.interp(t, g, v))
    sup = lambda v, s, t: float(v[(g >= s) & (g <= t)].max())
    z = g[(g > 0.5) & (g < P - 0.01) & (X < 0)][0]
    z = brentq(x, z - 2 * d, z + d, xtol=1e-13)
    out, FA = {}, at(F, a)
    le = lambda name, small, large: out.__setitem__(name, float(large - small))  # must be >= 0
    out["(5.3) identity"] = -abs(Pi * (1 - at(F, -a)) - integral(G * xi, -a, P - a)) + 1e-4
    le("z <= 2a", z, 2 * a)
    le("P - a >= z + a", z + a, P - a)
    le("A >= A_0", k["A0"], -at(X, z + a))
    N2 = sup(abs(xi), -2 * a, -a)
    if not second:
        le("(S6)", N2, k["N"] + max(0.0, Pi - 4) / c)
    elif Pi > 4:  # only for c > 0
        le("(S6)", N2, k["N"] * (1 + 10 * (Pi - 4)))
    b = integral(G * abs(xi), -a, 0)
    le("b", b, k["b"])
    le("beta", at(F, -a) + b, k["beta"])
    le("n_a", sup(abs(xi), a, z + a), FA * k["na"])
    le("n_b", sup(abs(xi), a, P - a), FA * k["nb"])
    be = k["beta"]
    # Q on [0, a], M(v) on [0, z - a]
    v = np.linspace(0, a, 200001)
    h = v[1] - v[0]
    cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * h)])
    Q = cum(dPhi(x(v)) * Phi(x(v - a)))
    M = cum(dPhi(x(a + v)) * Phi(x(v)))
    V = z - a
    q = v <= V
    pts = np.interp(2 * a + v, g, xi)
    le("xi on [0, a]", float((Phi(x(v - a)) - be - np.interp(v, g, xi)).max()), 0)
    le("xi on [a, 2a]", float(((1 - be) * Phi(x(v)) - (1 + be) * Q - np.interp(a + v, g, xi)).max()), 0)
    le("(S9)", float((Phi(x(a + v)) - (be + (1 + be) * k["qa"]) * FA - (1 + be) * M - pts)[q].max()), 0)
    le("main term", p * (FA - Phi(-k["A0"])), integral(G * Fa, a, z + a))
    le("(S10)", float(cum(dPhi(x(a + v)) * Q)[-1]) / FA, k["eQ"])
    le("(S11)", float(cum(np.where(q, dPhi(x(2 * a + v)) * M, 0))[-1]) / FA, k["eM"])
    le("int G on [2a, z + a]", integral(G, 2 * a, z + a), Phi(-k["X2"]) / k["lam"])
    le("part [-a, 0]", -k["b"], integral(G * xi, -a, 0))
    le("part [0, a]", -be * FA, integral(G * xi, 0, a))
    two = p * (1 - be) * (FA - Phi(-k["A0"])) - (1 + be) * (k["eQ"] + k["eM"]) * FA - ((1 + be) * k["qa"] + be) * FA * Phi(-k["X2"]) / k["lam"]
    le("part [a, z + a]", two, integral(G * xi, a, z + a))
    le("part [z + a, P - a]", -FA * k["nb"] * Phi(k["rho"] - a1), integral(G * xi, z + a, P - a))
    le("(S12)", FA * B, Pi * (1 - at(F, -a)))
    le("P' > 4", 4, Pi)
    return arg, Pi, k["bound"], FA * B, out


if __name__ == "__main__":
    points = []
    for c0, c1, a1, second in tail.WINDOWS:
        for c in sorted({max(c0, 0.0), (c0 + c1) / 2, c1}):
            points += [(c, a1, second, a1), (c, a1, second, a1 + 0.6)]
    worst = {}
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        for (c, a1, second, a), Pi, low, here, out in pool.map(one, points):
            bad = [name for name, value in out.items() if value < 0]
            print("c %.3f a_1 %.2f a %.2f: P' = %.6f, bound of the window %.4f, with the true F(a) %.4f; violated: %s" % (c, a1, a, Pi, low, here, bad or "none"), flush=True)
            for name, value in out.items():
                if value < worst.get(name, (np.inf,))[0]:
                    worst[name] = (value, c, a)
    print("smallest differences (large side minus small side) over %d orbits:" % len(points))
    for name, (value, c, a) in worst.items():
        print("  %-22s %.3e  at c = %.3f, a = %.2f" % (name, value, c, a))
    print("ALL INEQUALITIES TRUE" if all(value[0] >= 0 for value in worst.values()) else "SOME INEQUALITY IS VIOLATED")
