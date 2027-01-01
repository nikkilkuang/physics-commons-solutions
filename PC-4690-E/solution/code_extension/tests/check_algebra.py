"""Test: the algebraic identities of extension.md with sympy (and a few inequalities between explicit functions on a grid).   python3 check_algebra.py"""
import numpy as np
import sympy as sp

x, y, a, v, h, t = sp.symbols("x y a v h t", positive=True)
c = sp.symbols("c", positive=True)
p = 1 + c
checks = {}


def zero(name, e, n=6):
    """simplify, and if that is not conclusive, evaluate with 40 digits at random rational points"""
    e = sp.sympify(e)
    ok = sp.simplify(e) == 0
    if not ok:
        rng = np.random.default_rng(1)
        s = sorted(e.free_symbols, key=str)
        ok = all(abs(sp.N(e.subs({q: sp.Rational(int(rng.integers(5, 95)), 100) for q in s}), 40)) < sp.Float(10) ** -30 for _ in range(n))
    checks[name] = bool(ok)


def S(f, x):
    d = [sp.diff(f, x, i) for i in (1, 2, 3)]
    return d[2] / d[0] - sp.Rational(3, 2) * (d[1] / d[0]) ** 2


f = (sp.exp(p * x) - 1) / (1 + c * sp.exp(p * x))
Phi = lambda u: p / (c + sp.exp(-p * u))
l = lambda u: sp.log(1 + c * u) / c
FF = lambda u: l(sp.exp(p * u)) - l(1) - u
Lam = lambda u: sp.log(Phi(u))
# Section 1
zero("S f_c = -p^2/2", S(f, x) + p**2 / 2)
c1, c2, b = sp.symbols("c1 c2 b", positive=True)
g = (sp.exp(b * x) - 1) / (b * (c1 + c2) * (c1 * sp.exp(b * x) + c2))
zero("Lemma 1.1: f' = e^{bx}/(c1 e^{bx} + c2)^2", sp.diff(g, x) - sp.exp(b * x) / (c1 * sp.exp(b * x) + c2) ** 2)
zero("Lemma 1.1: S f = -b^2/2", S(g, x) + b**2 / 2)
zero("(1.2)", sp.diff(f, x) - (1 + f) * (1 - c * f))
zero("(1.2) f_c'(0) = 1", sp.diff(f, x).subs(x, 0) - 1)
k = sp.symbols("kappa", positive=True)
u = sp.symbols("u", real=True)
zero("food-limited, kappa <= 1", (sp.exp(u) - 1) / (1 + k * sp.exp(u)) - f.subs({x: u / p}).subs(c, k))
zero("food-limited, kappa >= 1", (sp.exp(u) - 1) / (1 + k * sp.exp(u)) + f.subs({x: -u / p}).subs(c, 1 / k) / k)
# Section 1.1, Example (2): y = K e^u in Nazarenko's equation; u stands for u(t-h)
aa, r, n = sp.symbols("aa r n", positive=True)
b2 = aa * r * (1 + k)
du = -aa + b2 / (r + (b2 / aa - r) * sp.exp(n * u))
zero("Nazarenko: first form", du - (-aa + (1 + k) / (1 + k * sp.exp(n * u)) * aa))
zero("Nazarenko: second form", du + aa * k * (sp.exp(n * u) - 1) / (1 + k * sp.exp(n * u)))
zero("Nazarenko: mu", -sp.diff(du, u).subs(u, 0) - aa * n * (1 - aa * r / b2))
# Section 0: logistic form; Section 8: maximum of f_c'
sig = lambda u: 1 / (1 + sp.exp(-u))
zero("logistic form of f_c", f - p / c * (sig(p * x + sp.log(c)) - sig(sp.log(c))))
zero("f_1 = tanh", (f.subs(c, 1) - sp.tanh(x)).rewrite(sp.exp))
Y = sp.symbols("Y", real=True)
zero("max f_c' = (1+c)^2/(4c)", (1 + Y) * (1 - c * Y) - ((1 + c) ** 2 / (4 * c) - c * (Y - (1 - c) / (2 * c)) ** 2))
checks["2 pi c/(1+c)^2 > 37/24 for c >= 0.7603, c <= 1"] = bool(np.all(2 * np.pi * np.linspace(0.7603, 1, 100001) / (1 + np.linspace(0.7603, 1, 100001)) ** 2 > 37 / 24))
zero("Section 8: f_c = x + (1-c)x^2/2 + ...", sp.diff(f, x, 2).subs(x, 0) - (1 - c))
# (3.7)
z2 = (1 - c) * (2 - sp.I) / 5
zero("(3.7)", (2 * sp.I - 1) * z2 - sp.I * (1 - c))
# Section 3.4
T = sp.symbols("T")
nodes = [-sp.Rational(1, 2), -sp.Rational(1, 6), sp.Rational(1, 6), sp.Rational(1, 2)]
ell = [sp.prod([(T - nodes[j]) / (nodes[i] - nodes[j]) for j in range(4) if j != i]) for i in range(4)]
grid = np.linspace(-0.5, 0.5, 100001)
L = sum(abs(sp.lambdify(T, e)(grid)) for e in ell)
L1 = sum(abs(sp.lambdify(T, sp.diff(e, T))(grid)) for e in ell)
checks["(3.14): sum |l_a| <= 1.6312"] = bool(L.max() <= 1.6312)
checks["(3.14): 1.6312^2 <= 2.69, 1/(24*81) <= .000515"] = 1.6312**2 <= 2.69 and 1 / (24 * 81) <= 0.000515
checks["(3.14): max |(T^2-1/4)(T^2-1/36)| = 1/81"] = abs(abs((grid**2 - 0.25) * (grid**2 - 1 / 36)).max() - 1 / 81) < 1e-9
checks["(3.18): sum |l_a'| <= 20"] = bool(L1.max() <= 20 + 1e-9)
checks["(3.18): constants"] = 2 / 54 <= 0.0371 and 20 * 1.6312 <= 33 and 20 / (24 * 81) <= 0.0104


def worst_cubic():
    """max over |T| <= 1/2 and -1/2 <= x1 <= x2 <= x3 <= 1/2 of |(T-x1)(T-x2)(T-x3)| with x_i between consecutive nodes"""
    n = [float(q) for q in nodes]
    best = 0
    for x1 in np.linspace(n[0], n[1], 21):
        for x2 in np.linspace(n[1], n[2], 21):
            for x3 in np.linspace(n[2], n[3], 21):
                best = max(best, abs((grid[::500] - x1) * (grid[::500] - x2) * (grid[::500] - x3)).max())
    return best


checks["(3.18): |prod (T - xi_i)| <= 2/9 (found %.4f)" % worst_cubic()] = worst_cubic() <= 2 / 9 + 1e-12
# Section 4
zero("(4.2) Phi' = Phi (p - c Phi)", sp.diff(Phi(x), x) - Phi(x) * (p - c * Phi(x)))
zero("(4.2) (log Phi')' = p - 2 c Phi", sp.diff(sp.log(sp.diff(Phi(x), x)), x) - (p - 2 * c * Phi(x)))
zero("(4.3)", sp.diff(l(sp.exp(p * x)), x) - Phi(x))
zero("(4.4) F", FF(x) - (x - Lam(x)) / c)
zero("(4.4) F'", sp.diff(FF(x), x) - f)
zero("(4.4) Lambda'", sp.diff(Lam(x), x) - (1 - c * f))
w = sp.symbols("w", positive=True)
q_ = sp.symbols("q_", positive=True)
fc = (sp.exp((1 + q_) * x) - 1) / (1 + q_ * sp.exp((1 + q_) * x))
U = sp.exp((1 + q_) * x)
zero("4.1: d f_c / d c", sp.diff(fc, q_) - U * ((1 + q_) * x + 1 - U) / (1 + q_ * U) ** 2)
q, ct, e = sp.symbols("q ct e", positive=True)
zero("(4.15)", sp.diff(sp.log(q + ct * sp.exp(p * v)) / ct, v) - p / (ct + q * sp.exp(-p * v)))
sg = sp.symbols("sigma", positive=True)
zero("(4.16)", p / (c + sg) - 2 - (1 - c - 2 * sg) / (c + sg))
fy = Phi(y).subs(sp.exp(-p * y), sg) - 1
zero("c f_c(y) = 1 - p s/(c+s)", c * (p / (c + sg) - 1) - (1 - p * sg / (c + sg)))
zero("(4.17) second condition", c - 3 + p / c - (1 - c) ** 2 / c)
zero("p/c - p(1-s)/(c+s)", p / c - p * (1 - sg) / (c + sg) - p**2 * sg / (c * (c + sg)))
zero("4.2: f_c(y) - F(y)/y", f.subs(x, y) - FF(y) / y - (Lam(y) - y * sp.diff(Lam(y), y)) / (c * y))
zero("4.2: t - c F(t) = Lambda(t)", t - c * FF(t) - Lam(t))
zero("4.5(b)", Phi(-t + h) - Phi(-t) - p * sp.exp(-p * t) * (sp.exp(p * h) - 1) / ((1 + c * sp.exp(-p * t)) * (1 + c * sp.exp(p * (h - t)))))
zero("(4.23) primitive", sp.diff(-l(sp.exp(-p * t)), t) - p * sp.exp(-p * t) / (1 + c * sp.exp(-p * t)))
# Section 5
W, d = sp.symbols("W delta", positive=True)
R = p * W * (c + W * d) / (c + W) ** 2
zero("(5.6) derivative", sp.diff(R, W) - p * c * (c - W * (1 - 2 * d)) / (c + W) ** 3)
zero("(5.6) value", R.subs(W, c / (1 - 2 * d)) - p / (4 * (1 - d)))
zero("(5.5) G(a-t)/F(a)", sp.diff(Phi(x), x) / Phi(y) - (p**2 * sp.exp(-p * x) / (c + sp.exp(-p * x)) ** 2) * (c + sp.exp(-p * y)) / p)
zero("(5.9) p - c Phi(u)", p - c * Phi(x) - p / (1 + c * sp.exp(p * x)))
F = sp.symbols("F", positive=True)
zero("sup G = p^2/(4c)", (F * (p - c * F)).subs(F, p / (2 * c)) - p**2 / (4 * c))
bad = [name for name, ok in checks.items() if not ok]
for name, ok in checks.items():
    print("ok  " if ok else "BAD ", name)
print("%d identities and constants, %d wrong" % (len(checks), len(bad)))
raise SystemExit(bool(bad))
