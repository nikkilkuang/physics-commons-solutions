"""Exponent bookkeeping of the proof of Proposition 5.4 (solution.md, Sections 5.4 and 5.5).

r = h^(1/2-2e), s = s0+e, n = vt log(1/h), |B(T,r)| <= r^(2-2s), P = |Pr_beta|, lC = log C0, lL = log Lambda.
Part 1: exact exponents with sympy, compared with the simplified ones in the text.
Part 2: random parameters that satisfy the constraints (1), (2) of Section 5.4, in exact rational arithmetic: all inequalities between
exponents that the proof uses must hold.  Part 3: the explicit value of vt at the end of Section 7 satisfies constraint (1).  Part 4: size of the gain in an example."""
import random
from fractions import Fraction as Q

import sympy as sp

s0, e, vt, P, lC, lL = sp.symbols("s0 e vt P lC lL", positive=True)
half = sp.Rational(1, 2)
s, r = s0 + e, half - 2 * e
main = sp.expand(-2 + r * (4 - 2 * s) + vt * (P - e))                     # h^-2 r^(4-2s) e^{n(Pr+e)}
err = sp.expand(-2 + 2 * r * (2 - 2 * s) + 1 - 4 * e - 2 * vt * (lC + 3 * lL))   # h^-2 |B(T,r)|^2 ||e_n||^2 with the bound (5.5)
print("main term, exponent of h      :", sp.collect(main, e))
print("error term, exponent of h     :", sp.collect(err, e))
assert sp.simplify(main - (-s0 - 9 * e + vt * (P - e) + 4 * e * (e + s0))) == 0
assert sp.simplify(err - (1 - 2 * s0 - 14 * e - 2 * vt * (lC + 3 * lL) + 8 * e * (e + s0))) == 0
f = {k: sp.lambdify((s0, e, vt, P, lC, lL), v, "math") for k, v in {"main": main, "err": err}.items()}

rnd = random.Random(7)
R = lambda lo, hi: Q(lo) + (Q(hi) - Q(lo)) * Q(rnd.randint(1, 10 ** 6 - 1), 10 ** 6)
slack = {}
for _ in range(20000):
    S0, LC, LL, PP = R(0, 1) if rnd.random() < .9 else Q(0), R(Q(69, 100), 12), R(Q(69, 100), 9), R(0, 6) ** 2 / 6
    bounds = [Q(1), 1 / (8 * LL), (1 - S0) / (8 * (LC + 3 * LL)), (1 - S0) / (4 * PP)]
    VT = min(bounds) * (1 if rnd.random() < .5 else R(0, 1))              # part 3 is the case of equality
    assert VT <= 1 and VT * LL <= Q(1, 8) and 2 * VT * (LC + 3 * LL) <= (1 - S0) / 4 and VT * PP <= (1 - S0) / 4
    EE = min(Q(1, 33), (1 - S0) / 52, VT * PP / 22) * (1 if rnd.random() < .5 else R(0, 1))
    assert EE < Q(1, 32) and 13 * EE <= (1 - S0) / 4 and 11 * EE <= VT * PP / 2
    a = (S0, EE, VT, PP, LC, LL)
    e0 = VT * PP / 2                                                       # the gain eps0
    for name, val in {
        "main >= -s0 + gain": f["main"](*a) - (-S0 + e0),
        "main >= -s0-10e+vt P": f["main"](*a) - (-S0 - 10 * EE + VT * PP),
        "error >= -s0 + vt P": f["err"](*a) - (-S0 + VT * PP),
        "Lambda^n r <= h^(5/16)": Q(1, 2) - 2 * EE - VT * LL - Q(5, 16),
        "distance to orbit <= h^(1/4)": Q(1, 2) - 2 * EE - Q(1, 8) - Q(1, 4),
        "||kappa|| <= h^(-1/8)": Q(1, 8) - VT * LL,
        "case (B): h^1 <= h^(-s0+gain)": 1 - (-S0 + e0),
    }.items():
        slack[name] = min(slack.get(name, val), val)
for k, v in slack.items():
    print(f"smallest margin over 20000 admissible parameter sets, {k:32s}: {float(v):.2e}")
assert all(v >= 0 for v in slack.values())
# Part 4: size of the gain in a model example (not a flow): five-strip linear open baker map, three strips kept, t_ret = 1, beta = 0.2.
from math import exp, log
LL, S0, PR, LC = log(5), log(3) / log(5), log(3 / 5) + 0.4, log(exp(0.2) + 1)
VT = min(1, 1 / (8 * LL), (1 - S0) / (8 * (LC + 3 * LL)), (1 - S0) / (4 * abs(PR)))
print(f"example: s0 = {S0:.4f}, Pr_beta = {PR:.4f}, vartheta = {VT:.5f}, gain eps0 = {VT * abs(PR) / 2:.2e}; "
      f"gain |Pr_beta|/(6 log 5) as in (6.5) of arXiv:2301.11077 = {abs(PR) / (6 * LL):.2e}")
print("OK")
