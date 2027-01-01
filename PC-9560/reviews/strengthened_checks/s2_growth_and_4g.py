"""(A) Step 3(g): extremal solution of (4.10) with y(eta_0)=0 for theta from 1 to 1e4 (log variables), how large does s(eta_1)/A_0 get?
    Which exponent instead of 80 would be enough for the exact ODE?
(B) Step 4(g): the largest possible value of int_{.7}^1 s^+ dlambda allowed by: s^+ nonincreasing, s^+ <= (1+.0092/(th lam)) s,
    (*) outside an exceptional set I_0 of measure 1e-4/th^2 -- the position of I_0 is OPTIMIZED -- and jumps downwards allowed.
    Compare with the lower bound (.3-.0415/th)s.
(C) a direct test of the measure-theoretic inequality used twice: for a monotone function with a singular part (Cantor function + jumps)
    the integral of the a.e. derivative is <= the increment: so y(eta_1-) >= int y' and log s^+(b)-log s^+(a) <= int (log s^+)'.
"""
import numpy as np
from math import log, sqrt, exp, pi

def extremal(th, L):           # L = log(1/A_0)
    e1 = 1 / (4 * sqrt(th))
    # Y = y/sqrt(A_0), eta = eta_0*exp(x); (th/A_0) eta y = th*eta/sqrt(A_0) * Y ; with a = th*eta_0/sqrt(A_0) = .7 th^-1/2
    a = 0.7 / sqrt(th)
    X = -log(800 * th) - (log(0.7) - 1.5 * log(th) - L / 2)          # log(eta_1/eta_0)
    # dY/dx = e1^2 a e^x /(2.02 (3 e1 + a e^x Y))   -> integrate RK4 with a graded grid; for x>45 use Y dY/dx = e1^2/2.02/th * th/a... exactly
    f = lambda x, Y: e1 ** 2 * a * exp(x) / (2.02 * (3 * e1 + a * exp(x) * Y)) * (1 / th ** 0 ) / th * th / 1.0
    # note: y' = e1^2/(2.02(3e1+(th/A0) eta y)); dY/dx = eta y'/sqrt(A0) = e1^2 (eta/sqrt(A0))/(2.02(3 e1 + th (eta/sqrt A0) Y)); eta/sqrt(A0) = (a/th) e^x
    f = lambda x, Y: e1 ** 2 * (a / th) * exp(x) / (2.02 * (3 * e1 + a * exp(x) * Y))
    x, Y = 0.0, 0.0
    xe = min(X, 60.0)
    n = 60000; h = xe / n
    for _ in range(n):
        k1 = f(x, Y); k2 = f(x + h / 2, Y + h / 2 * k1); k3 = f(x + h / 2, Y + h / 2 * k2); k4 = f(x + h, Y + h * k3)
        Y += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); x += h
    if X > 60:                 # 3 e1 negligible (factor e^-60): Y^2 grows linearly
        Y = sqrt(Y * Y + 2 * e1 ** 2 / (2.02 * th) * (X - 60))
    return Y * Y

print('(A) extremal s(eta_1)/A_0 for A_0 = 1e-7 exp(-80 th^2)   [needs > 1.003]')
for th in [1, 1.1, 1.5, 2, 5, 10, 100, 1e4]:
    L = 7 * log(10) + 80 * th ** 2
    v = extremal(th, L)
    # smallest L that still gives a contradiction for the exact ODE
    lo, hi = 14.0, L
    for _ in range(18):
        mid = (lo + hi) / 2
        if extremal(th, mid) > 1.003: hi = mid
        else: lo = mid
    print(f'  theta={th:8.4g}: s(eta_1)/A_0 = {v:.4f}   smallest sufficient log(1/A_0)/theta^2 = {hi/th**2:.2f}')
    assert v > 1.003

print('(B) max of int s^+ / s, position of the exceptional set optimized;   upper - (.3-.0415/th) must be < 0')
def maxint(th, lam0):          # exceptional interval [lam0, lam0+|I_0|] (moving it changes the result only through the lost decay)
    l1 = 1 - 0.01 / th; r = 1.385 / th; m = 1e-4 / th ** 2
    lam = np.unique(np.concatenate([np.linspace(0.7, l1, 4001), [lam0, min(lam0 + m, l1)], np.linspace(l1, 1, 201)]))
    cap = 1 + 0.0092 / (th * lam)
    # largest function: start at the cap value at .7, decay by (*) outside I_0, constant on I_0, constant after l1, always <= cap
    s = np.empty_like(lam); s[0] = cap[0]
    prim = lambda x: 0.5 * np.log((1 + x) / (1 - x))
    for i in range(1, len(lam)):
        a, b = lam[i - 1], lam[i]
        if b <= l1 + 1e-15 and not (a >= lam0 - 1e-15 and b <= lam0 + m + 1e-15):
            fac = np.exp(-r * (prim(min(b, l1)) - prim(a)))
        else: fac = 1.0
        s[i] = min(s[i - 1] * fac, cap[i])
    return np.sum((lam[1:] - lam[:-1]) * np.maximum(s[1:], s[:-1]))        # upper Riemann sum
for th in [1, 1.05, 1.3, 2, 5, 20, 100, 1e3, 1e5]:
    l1 = 1 - 0.01 / th
    best = max(maxint(th, x) for x in [0.7, 0.8, 0.9, 0.97, l1 - 1e-4 / th ** 2])
    lower = 0.3 - 0.0415 / th
    print(f'  theta={th:9.4g}: upper={best:.8f}  lower={lower:.8f}   theta*(lower-upper)={th*(lower-best):.4f}')
    assert best < lower

print('(C) monotone functions with singular part')
def cantor(x, d=30):
    y, f = 0.0, 0.5
    for _ in range(d):
        x *= 3; k = int(x); x -= k
        if k == 1: return y + f
        y += f * (k // 2); f /= 2
    return y
rng = np.random.default_rng(1)
ok = True
for _ in range(200):
    a, b, c = rng.random(3); j = rng.random(5); w = rng.random(5)
    F = lambda x: a * x + b * cantor(x) + c * np.sum(w * (x > j))        # nondecreasing, a.e. derivative = a
    ok &= F(0.999999) - F(0.0) >= a * 0.999999 - 1e-12
    G = lambda x: -log(1 + F(x))                                          # nonincreasing; a.e. derivative = -a/(1+F)
    xs = np.linspace(0, 0.999999, 2001); I = np.sum(-a / (1 + np.array([F(x) for x in xs[1:]]))) * (xs[1] - xs[0])   # >= integral of derivative
    ok &= G(xs[-1]) - G(0) <= I + 1e-3
print('  increments vs integrals of a.e. derivative:', 'ok' if ok else 'FAIL')
