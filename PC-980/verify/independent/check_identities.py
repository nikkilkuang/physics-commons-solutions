# Copied from the review agent's scratch (a separate Claude review agent, not the solver); only change: none.
# Independent checks of algebraic identities on the critical path of PC-000980 (R2)-(R3), section 3.
import sympy as sp
import mpmath as mp

y = sp.symbols('y', real=True)
al, d, lam, s = sp.symbols('alpha d lambda s', real=True)
m = sp.symbols('m', real=True)
x = sp.exp(y)
# k_b with d = 2 alpha - m kept symbolic via m
k = al*x + 2*al + (2*al - m)/x
kp = sp.diff(k, y)
assert sp.simplify(sp.diff(k, y, 3) - kp) == 0
print("k''' = k' : ok")

# (R2): conversion check. Teukolsky radial operator in x with D_x = x d/dx, conj by x^{s+1/2}
X = sp.symbols('X', positive=True)
z, A_s = sp.symbols('z A_s')
r = X + 1
K = z*(r**2 + 1) - m
kr = K/X
R = sp.Function('R')
# Delta^{-s} d/dr (Delta^{s+1} dR/dr) with Delta = X^2 ; multiplication term
for sv in (1, -1):
    u = sp.Function('u')
    Rexpr = X**(-(sv + sp.Rational(1, 2)))*u(X)
    op = X**(-2*sv)*sp.diff(X**(2*sv + 2)*sp.diff(Rexpr, X), X) \
        + ((K**2 - 2*sp.I*sv*X*K)/X**2 + 4*sp.I*sv*z*r - A_s - z**2 + 2*m*z)*Rexpr
    op = sp.simplify(op*X**(sv + sp.Rational(1, 2)))
    # (R2) in y: u_yy + (k^2 - lam + 2 i s k_y) u with u_yy = X^2 u'' + X u'
    ky = X*sp.diff(kr, X)
    lam_s = A_s + (sv + sp.Rational(1, 2))**2 + z**2 - 2*m*z
    target = X**2*sp.diff(u(X), X, 2) + X*sp.diff(u(X), X) + (kr**2 - lam_s + 2*sp.I*sv*ky)*u(X)
    print("R2 conversion s=%d:" % sv, sp.simplify(sp.expand(op - target)) == 0)

# Current J and its variation, and 4 k J = |v|^2 - C|u|^2
a, b, c, e, p, q = sp.symbols('a b c e p q', real=True)
for sv in (1, -1):
    d0 = lam - sp.Rational(1, 4)
    C = d0**2 + 4*al*(m - al)
    kpp = sp.diff(k, y, 2)
    uu = a + sp.I*b      # u
    up = c + sp.I*e      # u'
    g = p + sp.I*q
    V = k**2 - lam + 2*sp.I*sv*kp
    upp = -V*uu + g
    def J(u0, u1):
        return (k*(u1*sp.conjugate(u1)) + (k*(k**2 - lam) + kpp/2)*(u0*sp.conjugate(u0))
                - sv*(d0 - 2*k**2)*sp.im(sp.conjugate(u0)*u1) - kp*sp.re(sp.conjugate(u0)*u1))
    Jexpr = sp.expand(J(uu, up))
    # derivative along solutions: d/dy with a'=c, b'=e, (c+ie)' = upp
    dJ = (sp.diff(Jexpr, y) + sp.diff(Jexpr, a)*c + sp.diff(Jexpr, b)*e
          + sp.diff(Jexpr, c)*sp.re(upp) + sp.diff(Jexpr, e)*sp.im(upp))
    var = 2*k*sp.re(sp.conjugate(up)*g) - sv*(d0 - 2*k**2)*sp.im(sp.conjugate(uu)*g) - kp*sp.re(sp.conjugate(uu)*g)
    print("J' = variation, s=%d:" % sv, sp.simplify(sp.expand(dJ - var)) == 0)
    v = (d0 - 2*k**2 - sp.I*sv*kp)*uu + 2*sp.I*sv*k*up
    lhs = 4*k*Jexpr
    rhs = sp.expand(v*sp.conjugate(v) - C*uu*sp.conjugate(uu))
    print("4kJ = |v|^2 - C|u|^2, s=%d:" % sv, sp.simplify(sp.expand(lhs - rhs)) == 0)

# collar formula k(y0+v) = k'(y0) sinh v + 2 alpha (1 - cosh v), k'(y0) = sqrt(4 alpha (m-alpha))
alv, mv = sp.Rational(3, 10), sp.Integer(1)
x0 = -1 + sp.sqrt((mv - alv)/alv)
kk = lambda xx: alv*xx + 2*alv + (2*alv - mv)/xx
vv = sp.Rational(7, 10)
lhs = kk(x0*sp.exp(vv))
kp0 = sp.sqrt(4*alv*(mv - alv))
print("collar formula:", sp.N(lhs - (kp0*sp.sinh(vv) + 2*alv*(1 - sp.cosh(vv))), 30))

# Gamma ratio identity at the horizon threshold zeta = m/2, kappa_e = 2 i zeta - e s = i m - e s
mp.mp.dps = 40
def ratio(mm, nu, sv):
    out = []
    for ee in (1, -1):
        kap = 1j*mm - ee*sv
        Ae = (-2j)**(0.5 + 1j*nu - kap)*mp.gamma(-2j*nu)/mp.gamma(0.5 - 1j*nu - kap)
        Be = (-2j)**(0.5 - 1j*nu - kap)*mp.gamma(2j*nu)/mp.gamma(0.5 + 1j*nu - kap)
        out.append((Ae, Be))
    (AL, BL), (AR, BR) = out
    return abs(BL*BR/(AL*AR))*mp.e**(2*mp.pi*nu), mp.cosh(mp.pi*(mm - nu))/mp.cosh(mp.pi*(mm + nu))
for mm, nu in [(1, 0.3), (2, 1.7), (3, 0.05), (5, 4.2)]:
    for sv in (1, -1):
        r1, r2 = ratio(mm, nu, sv)
        print("gamma ratio m=%d nu=%.2f s=%d: %s vs %s" % (mm, nu, sv, mp.nstr(r1, 15), mp.nstr(r2, 15)))
# |Gamma(3/2 - iv) Gamma(-1/2 - iv)| = |Gamma(1/2 - iv)|^2 = pi/cosh(pi v)
for vv in (0.3, 2.5):
    print("gamma modulus:", mp.nstr(abs(mp.gamma(1.5 - 1j*vv)*mp.gamma(-0.5 - 1j*vv)), 15), mp.nstr(abs(mp.gamma(0.5 - 1j*vv))**2, 15), mp.nstr(mp.pi/mp.cosh(mp.pi*vv), 15))

# (R56) constants on x>0
import numpy as np
xs = np.logspace(-6, 6, 200001)
pp = xs + 2 + 2/xs
ppr = xs - 2/xs
kap = np.sqrt(pp**2 - 1)
Om = 1/(xs**2 + 2*xs + 2)
Omp = -xs*(2*xs + 2)*Om**2
print("R56: min kappa %.4f (>4), max 4|p'|/kappa^2 %.4f (<=1), max p/kappa %.5f (<1.05), max|Omega'| %.5f (<=1/4)" %
      (kap.min(), (4*abs(ppr)/kap**2).max(), (pp/kap).max(), abs(Omp).max()))
print("int p^-2 dy =", np.trapezoid(1/pp**2, np.log(xs)), "(claimed <= 1/4)")
