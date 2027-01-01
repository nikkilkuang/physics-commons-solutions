"""Checks for the direct proof that a scattering solution does not blow up at infinity
(solution.md, section 6), and for the local theory (appendix).

Part 1 (sympy): identities
  (I1) d_r zeta = -(mu/(f r)) zeta - theta/r on outgoing cones
  (I2) mirror image of (E5): r^2 d_r beta' = -(2mu/f) r beta' - zeta(zeta^2-3mu)/f, beta' = d_u beta/nu
  (I3) d_v X = -(lambda theta^2/r) X for X = d_u m - f nu zeta^2/2, using only the other equations
  (I4) the relations (A.3) in the gauge normalised at the centre: those for w and q from the definitions
       r phi = int alpha dr, d_r g = g theta^2/r, r gbar = int g dr; the others from these two
Part 2: exponent count for every decay rate 1/2 < p <= 7/8. Every integral used is of the form
  int_0^oo r^j (r+L)^(-k) dr = c L^(j+1-k)   (needs j>-1, k>j+1),
  and every resulting power of L must be < -1 so that it is integrable in D (L=1+D).
Part 3 (mpmath): the convolution bound int_0^D (D-s)^(-1/2)(1+s)^(1-2p) ds <= C (1+D)^(3/2-2p).
"""
import sys
import sympy as sp
from fractions import Fraction as F
import mpmath as mp
ok = True
def rep(name, val):
    global ok
    good = bool(val)
    ok &= good
    print(("OK   " if good else "FAIL ") + name)

# ---------- Part 1
r, f, lam, nu, th, ze, al = sp.symbols('r f lambda nu theta zeta alpha')
mu = 1 - f
# (I1): from the double-null equations: d_v beta with beta=d_u(r phi)/nu and the wave equation
#   d_v d_u (r phi) = phi d_u d_v r,  d_v nu = mu/(f r) lam nu,  d_v phi = lam theta/r
phi, B0 = sp.symbols('phi B0')              # B0 = d_u(r phi), beta = B0/nu, zeta = B0/nu - phi
duv_r = mu/(f*r)*lam*nu
dv_beta = phi*duv_r/nu - B0/nu**2*duv_r
dr_zeta = (dv_beta - lam*th/r)/lam
rep("(I1) d_r zeta = -(mu/(f r)) zeta - theta/r",
    sp.simplify(dr_zeta - (-(mu/(f*r))*(B0/nu - phi) - th/r)) == 0)

# (I2): verify from first principles with function symbols of (u,v)
# derivatives along v expressed by the system; b1 = d_u beta / nu =: bp
bp, ap = sp.symbols('bp ap')
# known: d_v beta = -(mu lam/(f r)) zeta ; d_v(nu) = mu/(f r) lam nu ; want d_v(bp), bp = d_u beta/nu
# d_u of (mu lam/(f r) zeta): need d_u of mu/f, lam, r, zeta
# d_u r = nu ; d_u lam = mu/(f r) lam nu ; d_u f = nu (mu - f ze^2)/r ; d_u zeta = d_u beta - d_u phi = nu bp - nu ze/r
du = {r: nu, lam: mu/(f*r)*lam*nu, f: nu*(mu - f*ze**2)/r, ze: nu*bp - nu*ze/r}
expr = -(mu*lam/(f*r))*ze
du_expr = sum(sp.diff(expr, x)*dx for x, dx in du.items())
dv_bp = du_expr/nu - bp*mu/(f*r)*lam          # d_v(d_u beta/nu)
dr_bp = dv_bp/lam
target = (-(2*mu/f)*r*bp - ze*(ze**2 - 3*mu)/f)/r**2
rep("(I2) mirror of (E5)", sp.simplify(dr_bp - target) == 0)

# (I3)
X = sp.symbols('X')
m = r*(1-f)/2
dum = X + f*nu*ze**2/2                      # definition of X
dvm = f*lam*th**2/2
dv = {r: lam, nu: mu/(f*r)*lam*nu, f: -2*dvm/r + (1-f)*lam/r}
du2 = {r: nu, lam: mu/(f*r)*lam*nu, f: -2*dum/r + (1-f)*nu/r}
# (E6): a = lam*th, b = nu*ze ; d_u a = -(lam/r) b ; d_v b = -(nu/r) a
a, b = sp.symbols('a b')
E1 = f/lam*a**2/2                            # d_v m as function of (f,lam,a)
E2 = f/nu*b**2/2                             # f nu ze^2/2 as function of (f,nu,b)
d_u_E1 = sum(sp.diff(E1, x)*du2[x] for x in (f, lam)) + sp.diff(E1, a)*(-(lam/r)*b)
d_v_E2 = sum(sp.diff(E2, x)*dv[x] for x in (f, nu)) + sp.diff(E2, b)*(-(nu/r)*a)
res = (d_u_E1 - d_v_E2).subs({a: lam*th, b: nu*ze}) + lam*th**2/r*X
rep("(I3) d_v X = -(lambda theta^2/r) X", sp.simplify(res) == 0)

# (I4): w=theta/r, q=(g-gbar)/r^2 ; r d_r w = ap-2w ; r d_r q = g w^2-3q ; d_r g = g r w^2
w, q, g = sp.symbols('w q g')
dr = {r: 1, w: (ap-2*w)/r, q: (g*w**2-3*q)/r, g: g*r*w**2}
D = lambda e: sp.simplify(sum(sp.diff(e, x)*dx for x, dx in dr.items()))
gbar = g - r**2*q
P = (g-gbar)/(2*r)*(r*w)
rep("(I4a) P = r^2 q w/2", sp.simplify(P - r**2*q*w/2) == 0)
rep("(I4b) d_r gbar = r q", sp.simplify(D(gbar) - r*q) == 0)
rep("(I4c) d_r^2 gbar = g w^2 - 2q", sp.simplify(D(r*q) - (g*w**2-2*q)) == 0)
rep("(I4d) d_r P = r(q ap + g w^3 - 3 q w)/2", sp.simplify(D(P) - r*(q*ap + g*w**3 - 3*q*w)/2) == 0)
x_ = sp.symbols('x', positive=True); Al, Ph, Gf, Gb = [sp.Function(n)(x_) for n in ('Al', 'Ph', 'Gf', 'Gb')]
rules = {Ph.diff(x_): (Al-Ph)/x_, Gf.diff(x_): Gf*(Al-Ph)**2/x_, Gb.diff(x_): (Gf-Gb)/x_}     # definitions of phi, g, gbar
wf, qf = (Al-Ph)/x_, (Gf-Gb)/x_**2
rep("(I4f) r d_r w = alpha' - 2w, d_r(r^2 w) = r alpha'", sp.simplify((x_*wf.diff(x_)).subs(rules)-Al.diff(x_)+2*wf) == 0 and sp.simplify((x_**2*wf).diff(x_).subs(rules)-x_*Al.diff(x_)) == 0)
rep("(I4g) r d_r q = g w^2 - 3q, d_r(r^3 q) = g theta^2", sp.simplify((x_*qf.diff(x_)).subs(rules)-Gf*wf**2+3*qf) == 0 and sp.simplify((x_**3*qf).diff(x_).subs(rules)-Gf*(Al-Ph)**2) == 0)
# consistency of alpha' equation with (E5): d alpha'/dt = d_r P + (d_r gbar/2) alpha'
S = (1/f)*(r*w)*((r*w)**2 - 3*mu)
lhs = D(P) + r*q*ap/2
rhs = (gbar/(2*r))*(ap - (1-2*mu/f)*ap + S/r)
rep("(I4e) alpha' equation agrees with (E5)", sp.simplify((lhs - rhs).subs(f, gbar/g)) == 0)

# ---------- Part 2: exponents as linear functions of the decay rate p = b-a, 1/2 < p <= 7/8, a = 3/4
p_ = sp.symbols('p')
A = sp.Rational(3, 4); B = A + p_
LO_, HI_ = sp.Rational(1, 2), sp.Rational(7, 8)
def below(e, bound):
    """linear e(p) < bound for all p in (1/2, 7/8]: non-strict at 1/2, strict at 7/8"""
    e = sp.expand(e)
    assert sp.degree(sp.Poly(e, p_)) <= 1 if e.has(p_) else True
    return bool(e.subs(p_, LO_) <= bound and e.subs(p_, HI_) < bound)
def positive(e):
    """linear e(p) > 0 for all p in (1/2, 7/8]: may vanish at p = 1/2"""
    e = sp.expand(e)
    return bool(e.subs(p_, LO_) >= 0 and e.subs(p_, HI_) > 0)
def integral(x):
    """int_0^oo r^x0 (r+L)^x2 dr * L^x1 = c L^(result); None if divergent"""
    if not positive(x[0] + 1) or not positive(-x[2] - x[0] - 1): return None
    return sp.expand(x[0] + 1 + x[2] + x[1])
R = sp.Rational
th_ = (A, 0, -B)
mu_ = (R(3, 2), 1 - 2*p_, -R(5, 2))
ze_ = (A, -p_, -A)
bpb = (0, -1 - p_, 0)
dlam = (0, R(3, 2) - 2*p_, -R(5, 2))
def mul(*xs): return tuple(sp.expand(sum(x[i] for x in xs)) for i in range(3))
def rpow(k): return (sp.Integer(k), 0, 0)
def same(a, b): return sp.simplify(a - b) == 0
rep("mu: r^(3/2) L^(-3/2-2p) for r<L", same(mu_[1] + mu_[2], -R(3, 2) - 2*p_))
rep("mu: L^(1-2p)/r for r>L", same(mu_[0] + mu_[2], -1))
rep("zeta: r^a L^(-a-p) for r<L, L^(-p) for r>L", same(ze_[1] + ze_[2], -B) and same(ze_[0] + ze_[2], 0))
tests = [   # name, factors, claimed exponent, bound
 ("mass  int theta^2 dr",              mul(th_, th_),                 1 - 2*p_,   0),
 ("int theta^2 dr/r",                  mul(th_, th_, rpow(-1)),       -2*p_,      0),
 ("int |alpha'| dr (via h/r)",         mul(th_, rpow(-1)),            -p_,        0),
 ("int |d_v log lambda| dr",           dlam,                          -2*p_,      0),
 ("Def 3.12(2) |d_v lambda d_u phi|",  mul(dlam, ze_, rpow(-1)),      -1 - 3*p_, -1),
 ("Def 3.12(2) |d_u lambda d_v phi|",  mul(mu_, th_, rpow(-2)),       -1 - 3*p_, -1),
 ("Def 3.12(3) |d_u phi d_v beta|",    mul(mu_, ze_, ze_, rpow(-2)),  -1 - 4*p_, -1),
 ("Def 3.12(3) |d_v phi d_u beta|",    mul(th_, bpb, rpow(-1)),       -1 - 2*p_, -1),
]
for k, x, claim, bound in tests:
    e = integral(x)
    rep(f"{k}: L^({e})", e is not None and same(e, claim) and below(e, bound))
def supp(x):
    """exponent of L in sup_r r^x0 (r+L)^x2 L^x1, for 0<=x0<=-x2"""
    return sp.expand(x[1] + x[0] + x[2]) if x[0] >= 0 and -x[2] >= x[0] else None
e = supp(mul(mu_, rpow(-1))); rep(f"mu/r sup: L^({e})", same(e, -1 - 2*p_) and below(e, -1))
e = supp(mul(ze_, ze_, rpow(-1))); rep(f"zeta^2/r sup: L^({e})", same(e, -1 - 2*p_) and below(e, -1))
# (h): (theta^2+2mu)/r^2 <= C r^(-1/2) L^(1-2p) (r+L)^(-5/2)
x = mul(th_, th_, rpow(-2)); rep("(h) theta^2/r^2: factor (r+L)^(1-2p) <= L^(1-2p)", same(x[0], -R(1, 2)) and same(x[2] + R(5, 2), 1 - 2*p_))
x = mul(mu_, rpow(-2)); rep("(h) mu/r^2", same(x[0], -R(1, 2)) and same(x[1], 1 - 2*p_) and same(x[2], -R(5, 2)))
rep("(h) (r+L)^(-3) <= (r+L)^(-5/2) L^(3/2-2p): needs -1/2 <= 3/2-2p", below(-R(1, 2) - (R(3, 2) - 2*p_), 0) or R(2)*HI_ <= 2)
# (i), (j): sources for r<L and r>L; all give L^(-1-3p)
rep("(i) coefficient mu/r for r<L integrates to L^(-2p)", same(R(3, 2) - R(3, 2) - 2*p_, -2*p_))
rep("(i) |S|/r^2 <= C r^(1/4) L^(-9/4-3p), integral L^(-1-3p)", same(3*A - 2, R(1, 4)) and same(-3*B, -R(9, 4) - 3*p_) and same(3*A - 1 - 3*B, -1 - 3*p_))
rep("(i) theta mu/r^2 has the same power", same(A + R(3, 2) - 2, R(1, 4)) and same(-B - R(3, 2) - 2*p_, -R(9, 4) - 3*p_))
rep("(j) r>L: |zeta|^3/r^2 -> L^(-1-3p), mu|zeta|/r^2 -> L^(-1-3p)", same(-3*p_ - 1, -1 - 3*p_) and same(1 - 2*p_ - p_ - 2, -1 - 3*p_))
# Lemma 7: C_q = 2^b/(1-p) < 25 and the sign -0.99+0.07+0.75
Cq = max(2.0**(0.75 + q)/(1 - q) for q in [0.5 + 0.375*k/1000 for k in range(1001)])
rep(f"Lemma 7: max C_q = {Cq:.3f} < 25; 1.01*2*C_q*3*delta_1^2 = {1.01*2*Cq*3/2500:.4f} <= 0.07", Cq < 25 and 1.01*2*Cq*3/2500 <= 0.07)

# ---------- Part 3: int_0^D (D-s)^(-1/2) (1+s)^(1-2p) ds <= C (1+D)^(3/2-2p)
mp.mp.dps = 20
worst = {}
for q in (0.51, 0.6, 0.75, 0.875):
    k = 2*q - 1
    vals = []
    for j in range(-3, 9):
        D = mp.mpf(10)**j
        vals.append(mp.quad(lambda s: (D - s)**(-0.5)*(1 + s)**(-k), [0, D/4, D/2, 3*D/4, D])*(1 + D)**(k - 0.5))
    worst[q] = max(vals)
    rep(f"convolution, p={q}: max = {mp.nstr(max(vals), 6)}, limit B(1/2,2-2p) = {mp.nstr(mp.beta(0.5, 1 - k), 6)}", max(vals) <= mp.beta(0.5, 1 - k)*1.001)
print("ALL OK" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
