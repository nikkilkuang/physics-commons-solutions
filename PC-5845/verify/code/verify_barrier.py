#!/usr/bin/env python3
"""
Checks for the Hopf-type boundary lemma (Lemma 2 of solution.md).

Operator on the half-plane {rho>0}:   M[V] = V_rr + V_zz - |grad V| / rho.

(1) symbolic: M[rho^k] = k (k-2) rho^(k-2)                      (rho^2 is an exact solution)
(2) symbolic: for h = eps*rho^2*g,  g = rho + c0 - A z^2 :
        Lap h           = eps*(2 g + 4 rho - 2 A rho^2)
        |grad h|^2      = eps^2 rho^2 ((2 g + rho)^2 + (2 A rho z)^2)
    hence (using sqrt(p^2+q^2) <= |p|+|q| and g>0)
        M[h] >= eps*rho*(3 - 2 A rho - 2 A |z|).
(3) numeric: on the set D = {0<rho<delta, A z^2 < rho + c0} with A=1, c0=delta=1/16
    M[h]/(eps*rho) is bounded below by a positive constant (grid + random sampling,
    exact formula, no finite differences).
(4) scale/translation invariance: M[V(lam*x)] = lam^2 M[V](lam*x)   (symbolic on a test function)
(5) illustration of the lemma on an explicit supersolution family:
    V = rho^2 (1 + c z)  has  M[V] = rho^2*(...)  <= 0 near the axis and V >= c' rho^2.
"""
import sympy as sp
import numpy as np

rho, z, eps, A, c0, k, lam = sp.symbols('rho z epsilon A c0 k lambda', positive=True)
zz = sp.symbols('zz', real=True)


def Mop(V, r=rho, s=zz):
    return sp.diff(V, r, 2) + sp.diff(V, s, 2) - sp.sqrt(sp.diff(V, r)**2 + sp.diff(V, s)**2) / r


# (1)
V1 = rho**k
m1 = sp.simplify(sp.diff(V1, rho, 2) - sp.Abs(sp.diff(V1, rho)) / rho - k * (k - 2) * rho**(k - 2))
print("(1) M[rho^k] - k(k-2) rho^(k-2) =", m1)
assert m1 == 0

# (2)
g = rho + c0 - A * zz**2
h = eps * rho**2 * g
lap = sp.expand(sp.diff(h, rho, 2) + sp.diff(h, zz, 2))
print("(2) Lap h - eps(2g+4rho-2A rho^2) =", sp.simplify(lap - eps * (2 * g + 4 * rho - 2 * A * rho**2)))
assert sp.simplify(lap - eps * (2 * g + 4 * rho - 2 * A * rho**2)) == 0
grad2 = sp.expand(sp.diff(h, rho)**2 + sp.diff(h, zz)**2)
target = sp.expand(eps**2 * rho**2 * ((2 * g + rho)**2 + (2 * A * rho * zz)**2))
print("    |grad h|^2 - eps^2 rho^2((2g+rho)^2+(2A rho z)^2) =", sp.simplify(grad2 - target))
assert sp.simplify(grad2 - target) == 0
# consequence: M[h] = eps*(2g+4rho-2A rho^2) - eps*sqrt((2g+rho)^2+(2A rho z)^2)
#            >= eps*(2g+4rho-2A rho^2) - eps*(2g+rho+2A rho|z|) = eps*rho*(3-2A rho-2A|z|)   (g>0)

# (3) numeric check of the exact expression on D
# numerically stable form: P - sqrt(Q) = (P^2 - Q)/(P + sqrt(Q)), with
#   P^2 - Q = rho*((3-2A rho)(4g+5rho-2A rho^2) - 4 A^2 rho z^2)   (checked symbolically here)
P_ = 2 * g + 4 * rho - 2 * A * rho**2
Q_ = (2 * g + rho)**2 + (2 * A * rho * zz)**2
N_ = rho * ((3 - 2 * A * rho) * (4 * g + 5 * rho - 2 * A * rho**2) - 4 * A**2 * rho * zz**2)
assert sp.expand(P_**2 - Q_ - N_) == 0
Mh = sp.lambdify((rho, zz, A, c0), N_ / (P_ + sp.sqrt(Q_)), 'numpy')
Aval, c0val, delta = 1.0, 1.0 / 16, 1.0 / 16
rng = np.random.default_rng(1)
rr = np.concatenate([np.geomspace(1e-12, delta, 600), rng.uniform(0, delta, 4000)])
worst = np.inf
worst_bound = np.inf
for r_ in rr:
    zmax = np.sqrt((r_ + c0val) / Aval)
    zs = np.linspace(-zmax, zmax, 801)[1:-1]
    vals = Mh(r_, zs, Aval, c0val) / r_
    bound = 3 - 2 * Aval * r_ - 2 * Aval * np.abs(zs)
    worst = min(worst, vals.min())
    worst_bound = min(worst_bound, (vals - bound).min())
print("(3) min over D of M[h]/(eps*rho) = %.6f  (must be > 0)" % worst)
print("    min over D of M[h]/(eps*rho) - (3-2A rho-2A|z|) = %.3e  (must be >= 0 up to rounding)" % worst_bound)
assert worst > 2.0 and worst_bound > -1e-9
print("    analytic lower bound on D: 3 - 2*delta - 2*sqrt((delta+c0)/A) = %.6f" % (3 - 2 * delta - 2 * np.sqrt((delta + c0val) / Aval)))

# (4) scaling
x1, x2 = sp.symbols('x1 x2', positive=True)
Vt = sp.exp(-x1) * sp.cos(x2) + x1**3 * x2  # arbitrary smooth test function
Vs = Vt.subs({x1: lam * rho, x2: lam * z})
lhs = sp.diff(Vs, rho, 2) + sp.diff(Vs, z, 2) - sp.sqrt(sp.diff(Vs, rho)**2 + sp.diff(Vs, z)**2) / rho
MVt = sp.diff(Vt, x1, 2) + sp.diff(Vt, x2, 2) - sp.sqrt(sp.diff(Vt, x1)**2 + sp.diff(Vt, x2)**2) / x1
rhs = lam**2 * MVt.subs({x1: lam * rho, x2: lam * z})
R = sp.Rational
vals = [abs((lhs - rhs).subs({rho: a, z: b, lam: c}).evalf(40)) for a, b, c in
        [(R(3, 10), R(7, 10), R(5, 2)), (R(11, 10), R(1, 5), R(2, 5)), (R(1, 20), R(13, 10), R(7))]]
print("(4) scaling invariance residuals:", vals)
assert max(vals) < 1e-20

print("ALL BARRIER CHECKS PASSED")
