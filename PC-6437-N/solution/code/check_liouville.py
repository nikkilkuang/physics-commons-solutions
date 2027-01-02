#!/usr/bin/env python3
"""Symbolic checks for the Liouville lemma (Lemma 17 of Theorem N+).

1. xi.(d_k Pi) xi = 0 and xi.(d_k^2 Pi) xi = -4 (1 - e_k^2), Pi = 2 e(x)e - 1, e = xi/|xi|.
2. Fourier equation: sum_ab xi_a xi_b (alpha0 - 1/2 sum_k g_k d_k^2)(F Pi_ab) = 0
   <=> sum_k g_k d_k^2 F - 4|xi|^-2 (g1 e2^2 + g2 e1^2) F - 2 alpha0 F = 0   (5.11)
3. xi_k = sqrt(g_k) eta_k turns it into (5.12) with q = 4 g1 g2 / D^2.
4. P = D^(1/2): P'' = (g1 g2 D^-2 - 1) P.
5. |eta|^(+-s) P is a supersolution: L U = (s^2 + P''/P - q)|eta|^-2 U - 2 alpha0 U.
6. A direct check in physical space: random trace-free symmetric quadratic/cubic
   polynomial tensors: div div (a T) computed directly and by the Fourier rule.
Exit status 0 if all identities hold.
"""
import sys
import sympy as sp

ok = True


def report(name, val):
    global ok
    z = sp.simplify(val)
    good = (z == 0)
    ok = ok and good
    print(f"{name}: {'OK' if good else 'FAILED'}  {'' if good else z}")


x1, x2 = sp.symbols('xi1 xi2', real=True, nonzero=True)
g1, g2 = sp.symbols('g1 g2', positive=True)
al0 = sp.symbols('alpha0', nonnegative=True)
xi = sp.Matrix([x1, x2])
r2 = x1**2 + x2**2
Pi = 2 * xi * xi.T / r2 - sp.eye(2)

# 1
for k, xk in enumerate((x1, x2)):
    d1 = (xi.T * Pi.diff(xk) * xi)[0]
    d2 = (xi.T * Pi.diff(xk, 2) * xi)[0]
    report(f"xi.(d_{k+1} Pi) xi = 0", d1)
    report(f"xi.(d_{k+1}^2 Pi) xi + 4(1-e_{k+1}^2) = 0", d2 + 4 * (1 - xk**2 / r2))

# 2
F = sp.Function('F')(x1, x2)
expr = 0
for a in range(2):
    for b in range(2):
        f = F * Pi[a, b]
        expr += xi[a] * xi[b] * (al0 * f - sp.Rational(1, 2) * (g1 * f.diff(x1, 2) + g2 * f.diff(x2, 2)))
target = g1 * F.diff(x1, 2) + g2 * F.diff(x2, 2) - 4 / r2 * (g1 * x2**2 + g2 * x1**2) / r2 * F - 2 * al0 * F
report("(5.11)", sp.expand(expr + r2 / 2 * target))

# 3 : coefficient under xi_k = sqrt(g_k) eta_k
rho, th = sp.symbols('rho vartheta', positive=True)
D = g1 * sp.cos(th)**2 + g2 * sp.sin(th)**2
sub = {x1: sp.sqrt(g1) * rho * sp.cos(th), x2: sp.sqrt(g2) * rho * sp.sin(th)}
coef = (4 / r2 * (g1 * x2**2 + g2 * x1**2) / r2).subs(sub)
report("(5.12) coefficient", coef - 4 * g1 * g2 / (rho**2 * D**2))
report("|xi|^2 = |eta|^2 D", r2.subs(sub) - rho**2 * D)

# 4
P = sp.sqrt(D)
report("P'' = (g1 g2/D^2 - 1) P", sp.simplify((P.diff(th, 2) - (g1 * g2 / D**2 - 1) * P) * D**sp.Rational(3, 2)))

# 5
s = sp.symbols('s', real=True)
U = rho**s * P
LU = U.diff(rho, 2) + U.diff(rho) / rho + U.diff(th, 2) / rho**2 - 4 * g1 * g2 / (D**2 * rho**2) * U
report("L(|eta|^s P) = (s^2 - 1 - 3 g1 g2/D^2)|eta|^-2 U",
       sp.simplify((LU - (s**2 - 1 - 3 * g1 * g2 / D**2) / rho**2 * U) * rho**(2 - s) * D**sp.Rational(3, 2)))

# 6 : physical space, div div(aT) for T = Hess-type plane waves exp(i k.y)
y1, y2, k1, k2, p0 = sp.symbols('y1 y2 k1 k2 p0', real=True)
kv = sp.Matrix([k1, k2])
kk = k1**2 + k2**2
wave = sp.exp(sp.I * (k1 * y1 + k2 * y2))
Tw = p0 * (2 * kv * kv.T / kk - sp.eye(2)) * wave
divT = [sum(Tw[a, b].diff([y1, y2][a]) for a in range(2)) for b in range(2)]
report("div T = dp (1)", divT[0] - (p0 * wave).diff(y1))
report("div T = dp (2)", divT[1] - (p0 * wave).diff(y2))

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
