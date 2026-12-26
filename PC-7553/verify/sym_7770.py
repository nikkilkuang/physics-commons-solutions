"""Consistency of Theorem 9(d) (PC-007553) with the explicit 5D computations of issue #7770 (sympy).
Conventions: PC-007553: 16 pi L = R + lam_s GB, y = (D-3)(D-4) lam_s / R^2, p = D-2.   #7770: alpha_GB = lam_s, lambda = alpha_GB / r_h^2.
Units of #7770: entropies in Omega_3 r_h^3/(4G), r_h = 1, G = 1.  Their shear: K = eps diag(h0', -h0', 0)  ->  |sigma|^2 = 2 (h0')^2.
"""
import sympy as sp

p, y, lam, Rh, v = sp.symbols("p y lam R_h v", positive=True)
h = sp.Function("h0")
c_gen = ((p - 1) + 2 * (p - 3) * y * (1 + y)) / (4 * (p - 1) * (1 + 2 * y))

# 1. c from (9.3) re-derived from the equilibrium quadratic form of (9.2) (B.4(c)):  c = 1/4 - lam (kappa/R)(p-2) + lam (p-2)(p-3)/(2 R^2)
lam_s = y * Rh**2 / ((p - 1) * (p - 2))
kR = ((p - 1) + (p - 3) * y) / (2 * (1 + 2 * y))  # kappa R for Lambda = 0 Boulware-Deser
c_form = sp.Rational(1, 4) - lam_s * (kR / Rh**2) * (p - 2) + lam_s * (p - 2) * (p - 3) / (2 * Rh**2)
print("c(9.3) - c(B.4c quadratic form) =", sp.simplify(c_gen - c_form))

# kappa R from f = 1 - r^2 chi, chi + lamhat chi^2 = mu / r^(p+1), lamhat = (p-1)(p-2) lam_s
r, mu = sp.symbols("r mu", positive=True)
lh = (p - 1) * (p - 2) * lam_s
chi = sp.Function("chi")(r)
# f' = -2 r chi - r^2 chi',  chi' = -(p+1) h/(r h'),  h = chi + lh chi^2, h' = 1 + 2 lh chi;  at the horizon chi = 1/R^2
chiH = 1 / Rh**2
hH, hpH = chiH + lh * chiH**2, 1 + 2 * lh * chiH
fp = -2 * Rh * chiH + Rh**2 * (p + 1) * hH / (Rh * hpH)
print("kappa R from BD minus formula used:", sp.simplify(fp / 2 * Rh - kR))

# 2. D = 5: conversion to #7770
lam7 = sp.symbols("lambda", positive=True)
c5 = sp.simplify(c_gen.subs(p, 3).subs(y, 2 * lam7))
print("D=5: c =", c5, "  with y = 2 lambda_7770")
kappa5 = sp.simplify((kR.subs(p, 3).subs(y, 2 * lam7)) / Rh)
print("D=5: kappa =", kappa5, " (#7770: 1/(r_h (1+4 lambda)))")
hp, hpp = h(v).diff(v), h(v).diff(v, 2)
sig2 = 2 * hp**2
# rate of S_GB in units Omega_3 R^3 / 4 (G=1): 4 c v |sigma|^2
rate_GB = sp.simplify(4 * c5 * v * sig2)
print("Theorem 9(d) rate in #7770 units:", rate_GB, "   (#7770 integrated shift: 2/(1+4 lambda) * v (h0')^2)")
rate_E = 2 * v * (hp**2 + 4 * lam7 / (1 + 4 * lam7) * v * hp * hpp)  # #7770 eq. (5.3) E-MOTS rate
diff = sp.simplify(rate_E - rate_GB)
cand = sp.diff(4 * lam7 / (1 + 4 * lam7) * v**2 * hp**2, v)
print("E-MOTS rate - Thm 9(d) rate =", sp.factor(diff), ";  minus d/dv[4 lam/(1+4 lam) v^2 h0'^2] =", sp.simplify(diff - cand))

# 3. the boundary term predicted by the extra -lam W.Kb in Theta_GB:  S_GB - S_EMOTS = int V lam W.Kb dA  (at O(eps^2))
# on a cut v = const of round BD: K = sigma (tr-free), W = |sigma|^2 q/2 - sigma^2, tr W = |sigma|^2/2 (p = 3), Kb = -(kappa/R) v q (from B.3), V = v
trW = sig2 / 2
WKb = -(kappa5 / Rh) * v * trW
S_diff = sp.simplify(lam7 * Rh**2 * v * WKb * 4 * Rh**3 / Rh**3)  # lam_s = lam7 R^2, units Omega_3 R^3/4
print("predicted S_GB - S_EMOTS (units Omega_3 R^3/4, R=1):", sp.simplify(S_diff.subs(Rh, 1)))
print("check d/dv(S_GB - S_EMOTS) + (rate_E - rate_GB) = ", sp.simplify(sp.diff(S_diff.subs(Rh, 1), v) + diff.subs(Rh, 1)))

# 4. planar AdS case of #7770: integrated 2(1 - lambda_AdS) int v h0'^2  <->  c = (1 - lambda_AdS)/4 ; Lovelock (9.8) with k0 = 0, D = 5
Lam, lamAdS = sp.symbols("Lambda lambda_AdS")
lh2 = 2 * lam  # lamhat_2 = lam (p-1)!/(p-3)! with p=3
h0val = -2 * Lam / (3 * 4)
c_planar = sp.Rational(1, 4) * (1 - 2 * 4 / 2 * lh2 * h0val)
print("planar D=5: c(9.8) =", sp.simplify(c_planar), "; with lambda_AdS = -4/3 Lambda alpha:", sp.simplify(c_planar.subs(Lam, -3 * lamAdS / (4 * lam))))

# 5. sanity: at turning point h0'=0 the E-MOTS rate is >= -8 v (lam/(1+4lam))^2 (v h0'')^2 (their bound) -- completing the square
a, b = sp.symbols("a b", real=True)
expr = 2 * v * (a**2 + 4 * lam7 / (1 + 4 * lam7) * v * a * b)
sq = 2 * v * (a + 2 * lam7 / (1 + 4 * lam7) * v * b) ** 2 - 8 * v * (lam7 / (1 + 4 * lam7)) ** 2 * (v * b) ** 2
print("their square completion identity:", sp.simplify(expr - sq))
