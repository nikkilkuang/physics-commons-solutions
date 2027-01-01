"""(a) constants of A.4 Step 6 and A.5 in exact / interval-safe arithmetic; (b) Laplacian of Y^i - (m/2)Y^i/|Y| in psi^4 delta;
(c) a numerical instance of the glued superharmonic barrier of A.4 Step 5 in gbar = psi^4 delta + f'^2 d rho^2, f = c rho^(-1/2)."""
import sympy as sp, numpy as np
from fractions import Fraction as Fr
from mpmath import iv, mpf
ok = True
def chk(name, c):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + name)
# (a)
chk("20*5*(5/4)*3*64 = 24000", Fr(20 * 5) * Fr(5, 4) * 3 * 64 == 24000)
chk("4(5/8)^3 < 1", 4 * Fr(5, 8) ** 3 < 1)
chk("det G^(1/2) >= (3/4)^(3/2) >= 1/2, i.e. (3/4)^3 >= 1/4", Fr(3, 4) ** 3 >= Fr(1, 4))
c = 2 * iv.mpf(27) ** iv.mpf(1.5) * (24000 * iv.pi) ** 2; chk(f"2*27^(3/2)*(24000 pi)^2 = {c.b} <= 2e12", c.b <= 2e12)
q, g, h, f = sp.symbols('q g h f', real=True)      # q=|q|, g=|D phi|, h=|D chi| (times chi weights), f = sqrt(phi)
c0 = sp.symbols('chi', real=True)
d = 2*c0**2*q**2*f**2 + sp.Rational(3,4)*c0**2*g**2/f**2 + 6*h**2*f**2 - 2*c0**2*q*g - 4*c0*h*q*f**2
X, Y, Z = c0*q*f, c0*g/f, h*f
chk("Step 6 absorption = 2(X-(Y+2Z)/2)^2 + (1/4)(Y-4Z)^2", sp.simplify(d - 2*(X-(Y+2*Z)/2)**2 - sp.Rational(1,4)*(Y-4*Z)**2) == 0)
# (b)
r, m = sp.symbols('r m', positive=True); psi = 1 + m/(2*sp.sqrt(r**2+1)); a = r - m/2     # u = a(r) Y^i/|Y|
lap = psi**-4*(sp.diff(a,r,2) + 2*sp.diff(a,r)/r - 2*a/r**2 + 2*sp.diff(psi,r)/psi*sp.diff(a,r))
ser = sp.limit(lap*r**2, r, sp.oo), sp.limit(lap*r**3, r, sp.oo); chk(f"Delta(Y-(m/2)Y/|Y|): r^2 coeff {ser[0]}, r^3 coeff {ser[1]}", ser[0] == 0 and ser[1].is_finite)
# (c)  gbar = psi^4(d rho^2 + rho^2) + f'^2 d rho^2;  operator on a(rho)cos(th):  (1/(w p^2 rho^2))( p^2 rho^2 a'/w )' - 2a/(p^2 rho^2), p = psi^2, w^2 = p^2+f'^2
def test(m3, R3, cf, ra, A):
    t = np.geomspace(ra, 1e7*ra, 200001); p = lambda s: (1+m3/(2*np.sqrt(s*s+1)))**2; f1 = lambda s: -.5*cf*s**-1.5
    w = lambda s: np.sqrt(p(s)**2+f1(s)**2)
    def L(a1, ell, a):                               # a1 = derivative (function), a = function
        flux = lambda s: p(s)**2*s*s*a1(s)/w(s); hh = 1e-5*t
        return (flux(t+hh)-flux(t-hh))/(2*hh)/(w(t)*p(t)**2*t*t) - ell*(ell+1)*a(t)/(p(t)*t)**2
    LY = L(lambda s: 1+0*s, 1, lambda s: s-m3/2); LB = L(lambda s: -.5*s**-1.5, 0, lambda s: s**-.5)
    c1 = np.max(LB*t**2.5) <= -1/8                    # Delta |Y|^(-1/2) <= -(1/8)|Y|^(-5/2)
    c2 = np.max((np.abs(LY)+A*LB)*t**2.5) < 0         # +-Y~ + A|Y|^(-1/2) superharmonic
    rb = 2*ra; hi = rb-m3/2+A*rb**-.5; lo = -(ra-m3/2)+A*ra**-.5
    return c1, c2, hi < lo, hi, lo
for m3, R3, cf in ((1, 30, 5.), (.5, 20, 40.), (.01, 10.2, 3.)):
    ra = 2*R3*4; A = 12*ra**1.5; res = test(m3, R3, cf, ra, A)
    chk(f"barrier m3={m3}, R3={R3}, r_a={ra}, A={A:.3g}: Delta|Y|^(-1/2) bound {res[0]}, superharmonic {res[1]}, max_rb={res[3]:.1f} < min_ra={res[4]:.1f}", all(res[:3]))
print("ALL PASS" if ok else "SOME FAIL")
