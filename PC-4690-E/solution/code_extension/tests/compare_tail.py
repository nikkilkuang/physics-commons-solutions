"""Test (not a step of the proof): all bounds of Sections 4 and 5 of extension.md against orbits computed by time integration (floating point).

python3 compare_tail.py PROCESSES

For some c and some a >= a_0(c) the slow orbit of x'(s) = 1 - Phi(x(s-a)) and its derivative xi with respect to a are computed, and every inequality of Lemmas 4.2 to 5.2 and of Steps 1 to 5
(for the true xi, theta = 1) is evaluated with the numbers that check_tail_family.py uses for that c."""
import sys, os
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import check_tail_family as tail

ETA = 0.03


def orbit(a, c, n=3000, rounds=8):
    """the slow orbit by the method of steps with quadrature of order 4 on a grid of step a/n: returns x as a periodic function with x(0) = 0 < x'(0), and the period"""
    p = 1 + c
    Phi = lambda x: p / (c + np.exp(-p * x))
    h = a / n

    def cumulative(f):
        inc = np.empty(len(f) - 1)
        inc[1:-1] = h * (-f[:-3] + 13 * f[1:-2] + 13 * f[2:-1] - f[3:]) / 24
        inc[0] = h * (9 * f[0] + 19 * f[1] - 5 * f[2] + f[3]) / 24
        inc[-1] = h * (9 * f[-1] + 19 * f[-2] - 5 * f[-3] + f[-4]) / 24
        return np.concatenate([[0], np.cumsum(inc)])

    hist = np.linspace(-a, 0, n + 1)
    parts, zeros, k, extra = [hist], [], 0, 0
    b = h * np.arange(n + 1)
    while extra < 2:
        new = hist[-1] + b - cumulative(Phi(hist))
        zeros += [k * n + i for i in np.where((new[:-1] < 0) & (new[1:] >= 0))[0]]
        parts.append(new[1:])
        hist, k = new, k + 1
        extra += len(zeros) >= rounds
    x = np.concatenate(parts)
    s = -a + h * np.arange(len(x))

    def zero(i):
        i += n
        spline = CubicSpline(s[i - 20 : i + 21], x[i - 20 : i + 21])
        r = spline.roots(extrapolate=False)
        return r[np.argmin(abs(r - s[i]))]

    z0, z1 = zero(zeros[-3]), zero(zeros[-2])
    f = CubicSpline(s, x)
    return (lambda t: f(z0 + np.mod(t, z1 - z0))), z1 - z0


def one(arg):
    c, a0, second, a = arg
    k = tail.chain(c, c, a0, second)
    here = tail.chain(c, c, a, second) if a > a0 else k  # the numbers with a_0 = a
    p = 1 + c
    Phi = lambda x: p / (c + np.exp(-p * np.asarray(x, float)))
    l = (lambda u: np.log1p(c * u) / c) if c > 0 else (lambda u: u)
    FF = lambda x: l(np.exp(p * np.asarray(x, float))) - l(1.0) - x
    D = lambda v: np.where(np.asarray(v) >= 0, k["lam"] * np.asarray(v), np.asarray(v) / (c if c > 0 else 1e-300))
    dPhi = lambda x: Phi(x) * (p - c * Phi(x))
    x, P = orbit(a, c)
    da = 1e-4
    (xm, Pm), (xp, Pp) = orbit(a - da, c), orbit(a + da, c)
    Pi = (Pp - Pm) / (2 * da)
    # one fine grid on [-3a, P]; x(.; a) is used on one period and continued by x(s + P) = x(s), xi by (5.2)
    m = 600000
    g = np.linspace(-3 * a, P, m + 1)
    d = g[1] - g[0]
    X = x(g)
    F, G = Phi(X), dPhi(X)
    dx = 1 - Phi(x(g - a))
    s0 = np.mod(g, P)
    shift = np.round((g - s0) / P)
    s0 = np.where(g >= P - 1e-12, P, s0)  # the end point
    shift = np.where(g >= P - 1e-12, 0, shift)
    inner = np.clip(s0, 0, min(P, Pm, Pp) - 1e-9)
    xi = (xp(inner) - xm(inner)) / (2 * da)
    xi = np.where(s0 > min(P, Pm, Pp) - 1e-9, -Pi * (1 - Phi(x(-a))), xi) - shift * Pi * dx
    I = lambda v: np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * d)])
    at = lambda V, t: float(np.interp(t, g, V))
    seg = lambda u, v: (g >= u - 1e-9) & (g <= v + 1e-9)
    integral = lambda V, u, v: at(I(V), v) - at(I(V), u)
    z = g[(g > 0.5) & (g < P - 0.01) & (X < 0)][0]
    z = brentq(x, z - 2 * d, z + d, xtol=1e-13)
    eps = np.exp(-p * a)
    y, y0 = a - l(1.0) - ETA, a0 - l(1.0) - ETA
    V = min(z - a, a)
    out = {}

    def le(name, small, large):
        out[name] = min(out.get(name, np.inf), float(np.min(np.asarray(large) - np.asarray(small))))

    # Lemma 4.2
    for name in ("lam", "t0", "X2", "A0", "g"):
        le("4.2 " + name, k[name], here[name])
    # Lemma 4.3
    q = seg(0, a)
    v = g[q]
    low = v - l(eps * np.exp(p * v)) + l(eps) - ETA
    le("4.3a lower", low, X[q])
    le("4.3a upper", X[q], v)
    le("4.3a max", X.max(), a - l(1.0) + l(eps))
    le("4.3a y", y, at(X, a))
    q = seg(a, 2 * a)
    le("4.3b", y - FF(g[q] - a), X[q])
    le("4.3b t_0", here["t0"], z - a)
    le("4.3c 2a", here["X2"], -at(X, 2 * a))
    q = seg(2 * a, z + a)
    le("4.3c", X[q], -k["X2"] - k["lam"] * np.minimum(g[q] - 2 * a, a))
    le("4.3d z", z, 2 * a + k["dz"])
    A = -at(X, z + a)
    le("4.3d A", here["A0"], A)
    q = seg(z, z + a)
    le("4.3e right", X[q], -k["m"] * (g[q] - z))
    q = seg(z, P)
    if c > 0:
        le("4.3e left", -(g[q] - z) / c, X[q])
    le("4.3f int F", integral(F, z, P - a), k["rho"])
    q = seg(z + a, P)
    le("4.3f x", X[q], -(P - g[q]) + k["rho"])
    le("4.3f g_1", here["g"], P - 4 * a)
    le("4.3f P", z + a + A, P)
    out["(4.18)"] = -abs(P - z - a - A - integral(F, z, P - a))
    # Section 4.5
    t = np.linspace(0, a, 20001)
    le("(4.20)", x(-a - t), np.maximum(-a - t + k["rho"], -k["X2"] - D(k["g"] + a - t)))
    h = lambda t: x(-t) + t
    ex = a - l(1.0) + l(eps) - at(X, a)
    le("(4.6)", 0, ex)
    le("4.5a H", h(a), k["H"])
    le("4.5a phi", Phi(x(-a)), k["phi"])
    le("4.5b", ex, k["ex"])
    w = integral(F * Phi(x(g - a)), -a, 0)
    le("4.5c", w, k["w"])
    out["4.5c identity"] = -abs(w - (ex - l(eps) + l(eps * np.exp(p * h(a)))))
    q = seg(-a, 0)
    le("4.5d", np.exp(-p * k["j0"]) * Phi(x(-a)), F[q])
    i = np.argmin(F[q])
    le("4.5d decreasing", np.diff(F[q][: i + 1]), 1e-12) if i > 0 else None
    le("4.5d increasing", -np.diff(F[q][i:]), 1e-12)
    # Lemma 5.2
    GF = G * Phi(x(g - a))
    Q = I(np.where(g >= 0, GF, 0))
    q = seg(0, a * (1 - 1e-6))
    Fd = Phi(x(g[q] - a))
    le("5.2a", Q[q], F[q] * Fd / (1 - Fd) + 1e-9)
    le("5.2a increasing", -np.diff(Q[q] / F[q]), 1e-10)
    Fa = at(F, a)
    le("5.2b q_a", at(Q, a) / Fa, k["qa"])
    le("5.2b q_z", at(Q, V) / at(F, V), k["qz"])
    M = integral(GF, a, a + V)
    le("5.2c lower", k["mu_low"], M / Fa)
    le("5.2c upper", M / Fa, k["mu_up"])
    if k["d0"] is not None:
        le("(5.7) z", z, 2 * a - k["d0"])
    # Steps 1 to 5 for theta = 1 and the true xi; b and beta from the orbit
    pw, phi = p * k["w"], k["phi"]
    N2, N3 = abs(xi[seg(-2 * a, -a)]).max(), abs(xi[seg(-3 * a, -2 * a)]).max()
    b = integral(G * abs(xi), -a, 0)
    k1 = pw * (1 + p * k["H"])
    le("(5.10)", b, pw + phi * (1 + pw) + k1 * N2)
    beta = phi + b
    tol = 2e-5
    q = seg(0, a)
    le("(5.11) first", abs(xi[q] - Phi(x(g[q] - a))), beta + tol)
    Fv, Qv = F[q], Q[q]
    xs = np.interp(g[q] + a, g, xi)
    le("(5.11) second", abs(xs - (Fv - Qv)), beta * (Fv + Qv) + tol * Fa)
    pos = lambda u: max(u, 0)
    qa, qz, mu = k["qa"], k["qz"], k["mu_up"]
    factor = 1 + k["dz"] * p * p / (4 * c) if c > 0 else 1
    na = (max(1 + pos((1 + beta) * qz - (1 - beta)) * mu, qa + (1 + beta) * mu - c / p + pos(beta - 1) * qz * mu) + beta * (1 + qa)) * factor
    le("(5.12)", abs(xi[seg(a, z + a)]).max() / Fa, na)
    le("(5.17) first", integral(G, z, z + a), 1 / k["m"])
    for j in (1, 2):
        le("(5.17) second", integral(G, z + a, P - j * a) if P - j * a > z + a else 0, Phi(k["rho"] - j * a))
    nb = ((1 + 1 / k["m"]) * na + 1 / Phi(y0)) / (1 - Phi(k["rho"] - 2 * a0))
    le("(5.16)", abs(xi[seg(a, P - a)]).max() / Fa, nb)
    if second:
        v5 = k["g"] - a0
        gam2 = Phi(k["rho"] - a0) + Phi(-k["X2"] - k["lam"] * k["g"]) / k["lam"]
        gam3 = Phi(k["rho"] - 2 * a0) + (
            Phi(-k["X2"] - k["lam"] * v5) / k["lam"] if v5 >= 0 else c * (Phi(-k["X2"] - v5 / c) - Phi(-k["X2"])) + Phi(-k["X2"]) / k["lam"]
        )
        F3 = max(phi, Phi(k["rho"] - 2 * a0), Phi(-k["X2"] - float(D(v5))))
        q = seg(-3 * a, -2 * a)
        le("(5.21) F_3", F[q].max(), F3)
        le("(5.21) gamma_2", integral(G, -2 * a, -a), gam2)
        le("(5.23)", integral(G, -3 * a, -2 * a) * Fa, gam3 * Phi(a0 - l(1.0) + l(np.exp(-p * a0))))
        le("(5.21)", N2, F3 + gam2 * N2 + integral(G * abs(xi), -3 * a, -2 * a))
    # the integral in the case theta = 1: (5.3) at s = 0, and the lower bound (5.27) before the contradiction (with the true beta)
    total = integral(G * xi, -a, P - a)
    out["(5.3)"] = -abs(total - Pi * (1 - Phi(x(-a)))) / total
    q = seg(2 * a, 2 * a + k["v0"])
    le("(5.26)", 0, xi[q])
    kappa = Phi(-k["X2"] - k["lam"] * k["v0"]) / k["lam"] + k["dz"] * p * Phi(-k["X2"] - k["lam"] * a0)
    bound = (
        -b / Phi(y0) - beta + k["mu_low"] * (1 - beta - (1 + beta) * qz) - na * kappa - nb * Phi(k["rho"] - a0) - pos((1 + beta) * qa - (1 - beta)) / k["m"]
    )
    le("(5.27)", bound, total / Fa)
    return arg, out, dict(P=P, dP=Pi, b=b, N2=N2, total=total / Fa, bound=bound, xi_a=abs(xi[seg(a, z + a)]).max() / Fa, n_a=na, xi_b=abs(xi[seg(a, P - a)]).max() / Fa, n_b=nb)


if __name__ == "__main__":
    jobs = []
    for c0, c1, a0, second in tail.WINDOWS:
        for c in (c0, (c0 + c1) / 2, c1):
            jobs += [(c, a0, second, a) for a in (a0, a0 + 0.5, a0 + 2)]
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        results = list(pool.map(one, jobs))
    names = list(dict.fromkeys(name for _, out, _ in results for name in out))
    violated = 0
    for name in names:
        values = [(out[name], arg) for arg, out, _ in results if name in out]
        worst, arg = min(values, key=lambda v: v[0])
        exact = "identity" in name or name in ("(4.18)", "(5.3)")
        bad = worst < (-1e-4 if exact else -2e-6)
        violated += bad
        print("%-18s %s %10.2e at c = %.3f, a = %.1f%s" % (name, "error     " if exact else "min margin", worst, arg[0], arg[3], "   VIOLATED" if bad else ""))
    for arg, _, info in results:
        print("c %.3f a_0 %.1f a %.1f  " % (arg[0], arg[1], arg[3]) + "  ".join("%s %.4g" % v for v in info.items()))
    print("%d orbits, %d of %d statements violated" % (len(results), violated, len(names)))
