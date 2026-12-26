"""Independent checks of the hydrostatic barrier (30d), the constant in (30c), the Buchdahl-type step (27)
and the vacuum functions A, T against the Schwarzschild l=2 decaying mode."""
import sympy as sp
import mpmath as mp

c, z, t = sp.symbols('c z t', positive=True)
b = 1 - 2*c
cdot = t - c
zdot = 2*z - (t + z)*(c + z)/b
Z = 3*c - sp.Rational(24, 5)*c**2 - sp.Rational(96, 25)*c**3 - sp.Rational(128, 25)*c**4
# derivative of z - Z(c) along the flow
flow = zdot - sp.diff(Z, c)*cdot
coef_t = sp.diff(flow, t)
assert sp.diff(flow, t, 2) == 0
print('coef of t at z=Z:', sp.factor(sp.simplify(coef_t.subs(z, Z)*b)))
val = sp.factor(sp.simplify((flow*b).subs({t: Z}).subs({z: Z})))
print('b*(flow) at t=z=Z:', val)
# positivity of 75-140c-208c^2-448c^3 on [0,1/4]
poly = 75 - 140*c - 208*c**2 - 448*c**3
print('poly decreasing; value at 1/4:', poly.subs(c, sp.Rational(1, 4)))
assert sp.simplify(sp.diff(poly, c)) .subs(c, 0) < 0
# Barrier H
Hf = 3*(c + z)/((3*c + z)*sp.sqrt(b))
Hdot = sp.diff(Hf, c)*cdot + sp.diff(Hf, z)*zdot
claim = 3*(3*c - t)/((3*c + z)**2*sp.sqrt(b))*(2*z - (c + z)**2/b)
assert sp.simplify(Hdot - claim) == 0
Hs = Hf.subs(z, Z).subs(c, sp.Rational(1, 4))
print('H at c=1/4,z=Z:', sp.nsimplify(sp.simplify(Hs)), ' claimed 93 sqrt2/56 =', sp.simplify(Hs - 93*sp.sqrt(2)/56) == 0)
Cs = sp.simplify((1 - 1/Hs**2)/2)
print('C_* =', Cs, float(Cs))
eta = lambda C: 9*(1 + C)*(1 - 2*C)**2/(50*C)
print('eta(C_*) =', sp.nsimplify(eta(Cs)), float(eta(Cs)), ' > 1/50:', eta(Cs) > sp.Rational(1, 50))
print('(30a) constant 2(1-2C)^2/(25C) at 4/9:', 2*(1 - 2*sp.Rational(4, 9))**2/(25*sp.Rational(4, 9)), ' 1/450 =', sp.Rational(1, 450))
# disc of 2zb-(c+z)^2 in z
zz = sp.Symbol('zz')
q2 = sp.expand(2*zz*b - (c + zz)**2)
print('discriminant:', sp.factor(sp.discriminant(q2, zz)))

# vacuum functions
mp.mp.dps = 40
def I(n, C):
    return 30*mp.quad(lambda x: x**2*(1 - x)**2/(1 - 2*C*x)**n, [0, 1])
def A(C): return I(1, C)/(1 - 2*C)
def T(C): return -I(2, C)/(2*(1 - 2*C))
for C in [mp.mpf('0.05'), mp.mpf('0.2'), mp.mpf('0.4')]:
    bb = 1 - 2*C
    Ap = mp.diff(A, C); Tp = mp.diff(T, C)
    r1 = C*Ap - ((-1 + 2*C/bb)*A(C) - 2*T(C))
    r2 = C*Tp - (-4*T(C) - 2*A(C)/bb)
    # Schwarzschild l=2 decaying mode in Hartle form: Q_2^2(r/M-1) normalized to r^-3 at infinity
    M = 1; R = M/C
    xx = R/M - 1
    Q22 = (xx**2 - 1)*(mp.mpf(3)/2*mp.log((xx + 1)/(xx - 1)) - (3*xx**3 - 5*xx)/(xx**2 - 1)**2)
    # asymptotically Q22 ~ 8/(5 xx^3); normalise: h_D = Q22 * 5 M^3/8 ... compare r^3 h_D with A(C)
    hD = Q22*5/(8*M**3)
    print(f'C={C}: ODE residuals {mp.nstr(r1, 5)}, {mp.nstr(r2, 5)};  r^3*hD(Q22) = {mp.nstr(hD*R**3, 15)}, A = {mp.nstr(A(C), 15)}')
