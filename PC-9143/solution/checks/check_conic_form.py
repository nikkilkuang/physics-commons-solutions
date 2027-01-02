"""Check of Lemma 8.4 (solution.md, §8.9): an asymptotically conic end has the form (8.1) in geodesic normal coordinates.

Part 1 (computer algebra, arbitrary functions of theta): for the cone g_c = dr^2 + a(t)^2 r^2 dt^2 the curvature is 0 and Hess(r^2/2) = g_c; for
g = (1+p/r) dr^2 + 2 (q/r) dr (r dt) + (a^2 + s/r) (r dt)^2 (the case tau = 1 to leading order) r^3 K and r (Hess_g(r^2/2) - g) (coefficients with respect to dr, r dt) stay bounded as r -> oo.
Part 2 (numerical): a metric of this kind without symmetry; geodesics normal to {r = R1}: F'' = -K F, F(0) = 1, F'(0) = geodesic curvature.  Checked: 1/(2 R1) <= F' <= 3/(2 R1)
and r >= R1 + s/2 for 0 <= s <= 2000, as in the proof."""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

r, t = sp.symbols('r t', positive=True)


def geometry(E, F, G):
    """Christoffel symbols and curvature of E dr^2 + 2F dr dt + G dt^2"""
    x = (r, t); g = sp.Matrix([[E, F], [F, G]]); gi = g.inv()
    Ga = [[[sum(gi[k, l]*(sp.diff(g[l, i], x[j]) + sp.diff(g[l, j], x[i]) - sp.diff(g[i, j], x[l])) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
    R = [sp.diff(Ga[k][1][1], r) - sp.diff(Ga[k][0][1], t) + sum(Ga[k][0][l]*Ga[l][1][1] - Ga[k][1][l]*Ga[l][0][1] for l in range(2)) for k in range(2)]      # R^k_{212}
    return g, Ga, sum(g[0, k]*R[k] for k in range(2))/g.det()


def hess_minus_g(g, Ga):
    u = r**2/2; x = (r, t)
    H = sp.Matrix(2, 2, lambda i, j: sp.diff(u, x[i], x[j]) - sum(Ga[k][i][j]*sp.diff(u, x[k]) for k in range(2)))
    D = H - g
    return [D[0, 0], D[0, 1]/r, D[1, 1]/r**2]                       # coefficients with respect to dr, r dt


a, p, q, s = (sp.Function(n)(t) for n in 'apqs')
g, Ga, K = geometry(sp.Integer(1), sp.Integer(0), a**2*r**2)
assert sp.simplify(K) == 0 and all(sp.simplify(e) == 0 for e in hess_minus_g(g, Ga))
print("part 1: cone: K = 0 and Hess(r^2/2) = g")
w = sp.symbols('w', positive=True)
g, Ga, K = geometry(1 + p/r, q, (a**2 + s/r)*r**2)
lead = sp.simplify(sp.limit(sp.together((r**3*K).doit().subs(r, 1/w)), w, 0)); assert lead.is_finite is not False and not lead.has(sp.oo, sp.zoo, sp.nan)
print("part 1: perturbed cone: lim r^3 K =", lead)
for name, e in zip(('rr', 'rt', 'tt'), hess_minus_g(g, Ga)):
    l = sp.simplify(sp.limit(sp.together((r*e).doit().subs(r, 1/w)), w, 0)); assert not l.has(sp.oo, sp.zoo, sp.nan)
    print(f"part 1: lim r (Hess_g(r^2/2) - g)_{name} =", l)

# part 2
E_ = 1 + sp.cos(t)/(2*r) + sp.sin(3*t)/r**2; F_ = sp.Rational(1, 2)*sp.sin(2*t) + 1/r; G_ = ((1 + sp.Rational(3, 10)*sp.cos(t))**2 + sp.sin(t)/r)*r**2
g, Ga, K = geometry(E_, F_, G_)
gf = [sp.lambdify((r, t), e, 'numpy') for e in (E_, F_, G_)]; Gf = [[[sp.lambdify((r, t), Ga[k][i][j], 'numpy') for j in range(2)] for i in range(2)] for k in range(2)]; Kf = sp.lambdify((r, t), K, 'numpy')
R1 = 40.; worst = [9, -9, 9]
for t0 in np.linspace(0, 2*np.pi, 12, endpoint=False):
    e, f, gg = (h(R1, t0) for h in gf); det = e*gg - f*f
    nu = np.array([gg, -f])/np.sqrt(gg*det)                          # unit normal = grad r / |grad r|
    k = -Gf[0][1][1](R1, t0)/gg*np.sqrt(det/gg)                      # Hess r(T,T)/|grad r|, T = d/dt / sqrt(G), |grad r|^2 = G/det
    def rhs(_, y):
        v = y[2:4]; c = [sum(Gf[m][i][j](y[0], y[1])*v[i]*v[j] for i in range(2) for j in range(2)) for m in range(2)]
        return [v[0], v[1], -c[0], -c[1], y[5], -Kf(y[0], y[1])*y[4]]
    ss = np.linspace(0, 2000, 401); S = solve_ivp(rhs, (0, 2000), [R1, t0, nu[0], nu[1], 1., k], t_eval=ss, rtol=1e-9, atol=1e-11); assert S.success
    worst = [min(worst[0], (S.y[5]*R1).min()), max(worst[1], (S.y[5]*R1).max()), min(worst[2], (S.y[0] - R1 - ss/2).min())]
print(f"part 2: R1 = {R1:.0f}: R1 F' between {worst[0]:.3f} and {worst[1]:.3f}; min of r - R1 - s/2: {worst[2]:.1e}")
assert worst[0] >= .5 and worst[1] <= 1.5 and worst[2] >= -1e-9
print("PASS")
