"""Independent symbolic check of Eqs. (24), (26), (28), the L formula, (30b), (30e) and the kappa-hat sources,
starting from the l=2 system (25) that derive_hartle.py/compare25.py re-derived from the Einstein tensor.

Dimensionless setting (dot = r d/dr): c=m/r, z=4 pi r^2 p, t=4 pi r^2 rho, b=1-2c, d=c+z, Y=t+z.
TOV: cdot=t-c, zdot=2z-Y d/b.  First order: e=r wbar'/wbar, edot=(4+e)Y/b-e(e+3) [re-derived below from
(r^4 j wbar')' + 4 r^3 j' wbar = 0], K=r^4 j^2 wbar'^2/36, S2=-(2/3) r^3 j j' wbar^2.
"""
import sympy as sp

r = sp.Symbol('r', positive=True)
# --- (24) from the first-order equation in physical variables
m, nu, wb, rho, p = [sp.Function(n)(r) for n in ('m', 'nu', 'wb', 'rho', 'p')]
nup = 2*(m + 4*sp.pi*r**3*p)/(r*(r - 2*m))
def bg(e):
    return e.subs(sp.Derivative(nu, r), nup).subs(sp.Derivative(m, r), 4*sp.pi*r**2*rho)
j = sp.exp(-nu/2)*sp.sqrt(1 - 2*m/r)
jp = bg(sp.diff(j, r))
wpp = sp.solve(sp.diff(r**4*j*sp.Derivative(wb, r), r).subs(sp.Derivative(j, r), jp) + 4*r**3*jp*wb,
               sp.Derivative(wb, (r, 2)))[0]
wpp = bg(wpp)
def D(e):
    e = sp.diff(e, r)
    e = e.subs(sp.Derivative(wb, (r, 2)), wpp)
    e = bg(e)
    return e
c_, z_, t_ = m/r, 4*sp.pi*r**2*p, 4*sp.pi*r**2*rho
b_, d_, Y_ = 1 - 2*c_, c_ + z_, t_ + z_
e_ = r*sp.diff(wb, r)/wb
K_ = r**4*j**2*sp.diff(wb, r)**2/36
S2_ = -sp.Rational(2, 3)*r**3*j*jp*wb**2
assert sp.simplify(r*D(e_) - ((4 + e_)*Y_/b_ - e_*(e_ + 3))) == 0
assert sp.simplify(r*D(K_) - (S2_*e_/3 - 4*K_)) == 0
assert sp.simplify(K_/S2_ - b_*e_**2/(24*Y_)) == 0
print('(24) verified from the first-order equation')

# --- abstract dimensionless calculus
c, z, t, e, K, S2 = sp.symbols('c z t e K S2', positive=True)
b, d, Y = 1 - 2*c, c + z, t + z
cdot, zdot, edot, Kdot = t - c, 2*z - Y*d/b, (4 + e)*Y/b - e*(e + 3), S2*e/3 - 4*K
# check zdot against TOV in physical variables
pp = -(rho + p)*nup/2
assert sp.simplify(r*bg(sp.diff(z_, r)).subs(sp.Derivative(p, r), pp) - (2*z_ - Y_*d_/b_)) == 0
assert sp.simplify(r*bg(sp.diff(c_, r)) - (t_ - c_)) == 0
gamma = -2*d/b + (Y - 2*c)/d
S = 6*K + S2
def rhs(h, v):
    return gamma*h + 2*v/d + (d/b)*S + (S - 12*K)/(2*d), 2*(d/b)*h - (1 + d/b)*S
# S2 has its own derivative but only K, c, z, e derivatives are needed for the trial functions
A, T = sp.Function('A'), sp.Function('T')
def dot(f):
    # f depends on c, z, K, e (and A(c), T(c)); total derivative along the radial flow
    res = sp.diff(f, c)*cdot + sp.diff(f, z)*zdot + sp.diff(f, K)*Kdot + sp.diff(f, e)*edot
    return res
# vacuum homogeneous ODEs for A, T (to be verified separately): c A' = (-1+2c/b)A - 2T, c T' = -4T - 2A/b
Ap = ((-1 + 2*c/b)*A(c) - 2*T(c))/c
Tp = (-4*T(c) - 2*A(c)/b)/c
def subsAT(ex):
    return ex.subs({sp.Derivative(A(c), c): Ap, sp.Derivative(T(c), c): Tp})

hs, vs = (1 + 1/c)*K, K
rh, rv = rhs(hs, vs)
Fh = sp.simplify(rh - dot(hs)); Fv = sp.simplify(rv - dot(vs))
Fv_run = (2*z/c)*K - S2*(1 + d/b + e/3)
Fh_run = K*(Y*(c**2 + 2*c + z) + z*(2*c - (1 + 2*c)*z))/(c**2*d) + S2*(d/b + 1/(2*d) - (1 + 1/c)*e/3)
assert sp.simplify(Fh - Fh_run) == 0 and sp.simplify(Fv - Fv_run) == 0
print('(26) verified')

# --- vacuum check of A,T: h_D = r^-3 A(c), v_D = r^-3 c T(c) with c=M/r solve the homogeneous vacuum system
# In vacuum t=z=0, cdot=-c: hdot = -3h + r^-3 A'(c) (-c), etc.
hv = -3*A(c) - c*Ap  # r^3 * hdot
gv = (-2*c/b + (0 - 2*c)/c)*A(c) + 2*c*T(c)/c  # r^3 * (gamma h + 2 v/d) with d=c, Y=0
assert sp.simplify(hv - gv) == 0
vv = -4*c*T(c) - c**2*Tp   # r^3 * vdot
assert sp.simplify(vv - 2*(c/b)*A(c)) == 0
print('vacuum homogeneous pair consistent with A,T ODEs')

# --- L and G (28)
kap = b/(2*d)
L = 2/d + kap*gamma - 2*kap**2*d/b - dot(kap)
assert sp.simplify(2*d**2*L - (4*c**2 - 11*c*z - 3*z**2 + 6*z + t*(2 - 3*c + z))) == 0
G = Fh - kap*Fv
Gq = sp.simplify((G/S2).subs(K, S2*b*e**2/(24*Y)))
A0 = b/(24*c**2*d)*(c**2 + 2*c + z + (1 + 2*c)*(c - z)*z/Y)
B0 = (1 + 1/c - kap)/3
C1 = d/b + 1/(2*d) + kap*(1 + d/b)
assert sp.simplify(Gq - (A0*e**2 - B0*e + C1)) == 0
print('(28) and the L numerator verified')

# --- trial pair with eta; kappa-hat
eta = sp.Symbol('eta', positive=True)
he, ve = hs + eta*K*A(c)/c, vs + eta*K*T(c)
rh, rv = rhs(he, ve)
Fhe = subsAT(rh - dot(he)); Fve = subsAT(rv - dot(ve))
kh = (b/2 + c/5)/d
Lh = 2/d + kh*gamma - 2*kh**2*d/b - dot(kh)
Pz = 12*c**2*(5 - 12*c) + z*(576*c**2 - 720*c + 200) + z**2*(80*c - 60)
Pt = 5*(24*c**2 - 33*c + 10 + z*(3 - 8*c))
assert sp.simplify(50*b*d**2*Lh - (Pz + (t - z)*Pt)) == 0
print('(30e) verified')
# check that the V-diagonal is -1-2c/(5b) and the derived comparison system with kappa-hat
assert sp.simplify(-2*kh*d/b - (-1 - 2*c/(5*b))) == 0

Gh = Fhe - kh*Fve
mFv = -Fve
# substitute K and express in s=d/c, beta=z/Y, q=b e/d
s, beta, q, I1, I2, al = sp.symbols('s beta q I1 I2 alpha')
# A = I1/b, T = -I2/(2b) at the point; eta = alpha b^2/c (endpoint)
def to_sbq(ex):
    ex = (ex/S2).subs(K, S2*b*e**2/(24*Y))
    ex = ex.subs({A(c): I1/b, T(c): -I2/(2*b)})
    ex = ex.subs(eta, al*b**2/c)
    # z = c(s-1), t = z(1-beta)/beta -> use Y = z/beta; e = q d/(b) = q c s / b
    ex = ex.subs(e, q*c*s/b)
    ex = ex.subs(t, c*(s - 1)*(1 - beta)/beta).subs(z, c*(s - 1))
    return sp.simplify(ex)
Gs = to_sbq(Gh)
Vs = to_sbq(mFv)
# The run's (30b) with alpha; the kappa-hat versions are g + (2c/5) dpoly and dpoly
g2 = s**2*(c*(c + 1 + s + (1 + 2*c)*(2 - s)*beta) + al*((2*b*beta + 2*b*s*(1 - beta) - 2*c*s)*I1 + (b*(b + 2*c*beta) - b*s*(1 - beta))*I2))
g1 = -8*c*s**2*(c + 1) + 4*c*b*s - al*(8*b*s**2*I1 + 2*b**2*s*I2)
g0 = 24*c**2*s**2 + 12*b*(1 + b) + 12*c*b*s
d2 = -s**2*(c*beta + al*(I1 - b*(1 - beta)*I2))
d1 = 4*c*s - 2*al*b*s*I2
d0 = 12*b + 12*c*s
gpoly = g2*q**2 + g1*q + g0
dpoly = d2*q**2 + d1*q + d0
# kappa (not hat) versions first: G_eta with kappa=b/(2d)
Gk = to_sbq(Fhe - kap*Fve)
r1 = sp.simplify(24*b*s*c*Gk - gpoly)
r2 = sp.simplify(12*b*Vs - dpoly)
print('(30b) residuals (kappa):', r1, r2)
r3 = sp.simplify(24*b*s*c*Gs - (gpoly + sp.Rational(2, 5)*c*dpoly))
print('kappa-hat source residual:', r3)
# eta=0 limit must be positive by (26)-(28): report structure
print('Gh affine in eta?', sp.simplify(sp.diff(Gh, eta, 2)) == 0, ' Fv affine in eta?', sp.simplify(sp.diff(Fve, eta, 2)) == 0)
