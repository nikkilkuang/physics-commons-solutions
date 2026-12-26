# Independent checks for Sec. 148/150 (toric small-slope certificate; axial barrier and (544)-(545) identities)
import mpmath as mp, sympy as sp
mp.mp.dps = 40
def F(z): return mp.quad(lambda r: mp.sqrt(r*(1-r)), [0, z])
def M(z):
    Fz = F(z)
    return mp.quad(lambda t: (1 - F(t)/Fz)**2, [0, z])
z0 = mp.mpf(11)/18
print('M(11/18) =', M(z0), ' > 1/4:', M(z0) > mp.mpf(1)/4)
print('M(1) =', M(1))
# threshold p*: M(1/(4p)) = 1/4
ps = mp.findroot(lambda p: M(1/(4*p)) - mp.mpf(1)/4, 0.4155)
print('p* =', ps, ' claimed in (0.41549373045,0.41549373059)')
# rigorous-ish: interval check of M(11/18) with mpmath.iv is expensive; instead bound with two quadrature precisions
mp.mp.dps = 60
print('M(11/18) at 60 dps =', M(z0))
# Large-slope arithmetic (p >= 9/22)
R = sp.Rational
p = R(9, 22); m = 1/(2*p) - 1; dl = (3*m/2)/(1 + 3*m/2)
print('m =', m, ' delta =', dl, ' bound(538) =', 3*dl + m/(2 + 3*m))
lam = 3*m/2; v = (1 - lam)*(1 - (3*dl + m/(2 + 3*m))**2)
print("x' >=", v, '; length <=', 2*dl/v, '; int q+ <=', (1 + 3*m/2)*2*2*dl, '; product =', 2*dl/v*(1 + 3*m/2)*4*dl)
# Sec. 150: verify (544) and (545) from (169) with U=-8e^{-3u}+6e^{-4u}+12 s e^{-2u}
l, s = sp.symbols('ell s', positive=True)
h = sp.Function('h')(l); u = sp.Function('u')(l)
U = -8*sp.exp(-3*u) + 6*sp.exp(-4*u) + 12*s*sp.exp(-2*u)
Uu = sp.diff(U.subs(u, sp.Symbol('uu')), sp.Symbol('uu')).subs(sp.Symbol('uu'), u)
hpp = h*(U/2 - sp.Rational(3, 4)*sp.diff(u, l)**2)
upp = -2*sp.diff(h, l)/h*sp.diff(u, l) - Uu/3
cons = sp.diff(h, l)**2 - 1 - h**2*(U/2 + sp.Rational(3, 4)*sp.diff(u, l)**2)
def red(e):
    e = e.subs(sp.Derivative(h, (l, 2)), hpp).subs(sp.Derivative(u, (l, 2)), upp)
    return e
x = sp.diff(h, l); t = h*sp.diff(u, l)/2; vv = h**2*sp.exp(-3*u); w = s*h**2*sp.exp(-2*u)
q = vv - h**2*sp.exp(-4*u) - w; R0 = 1 - x**2 + 3*t**2
dot = lambda e: sp.simplify(red(h*sp.diff(e, l)))
# use constraint to eliminate h'^2 : substitute exp(-3u) via v = R0 - 3q + 3w  -> check residual is multiple of constraint
hp = sp.Symbol('hp'); up = sp.Symbol('up'); H_ = sp.Symbol('H_', positive=True); uu = sp.Symbol('uu')
def num(e):
    e = red(e)
    e = e.subs(sp.Derivative(h, l), hp).subs(sp.Derivative(u, l), up).subs(h, H_).subs(u, uu)
    return sp.simplify(e)
c_num = num(cons)
hp_sol = sp.sqrt(1 + H_**2*(U.subs(u, uu)/2 + sp.Rational(3, 4)*up**2))
def onshell(e):
    return sp.simplify(sp.expand(num(e).subs(hp, hp_sol)))
checks = {
 'constraint v=R0-3q+3w': vv - (R0 - 3*q + 3*w),
 'xdot': h*sp.diff(x, l) - (x**2 - 1 - 6*t**2),
 'tdot': h*sp.diff(t, l) - (-x*t - 4*q),
 'qdot': h*sp.diff(q, l) - (2*x*q + 2*t*R0 - 14*t*q + 2*t*w),
 'wdot': h*sp.diff(w, l) - 2*(x - 2*t)*w,
}
J = (4*x**2 - 1)*t + 4*x*q - 2*t**3 - 7*x*t**2
checks['(hJ)\''] = sp.diff(h*J, l) - (t**2*(7 + 42*t**2 - 20*x*t) + 8*w*x*t)
for k, e in checks.items():
    print(k, 'residual on-shell:', onshell(e))
# barrier: Zdot formula and contact inequality
Z = x - 9*t/8; B = sp.sqrt(1 + 4*w)
print('Zdot formula residual:', onshell(h*sp.diff(Z, l) - ((1 - Z**2)/2 - sp.Rational(111, 128)*t**2 - sp.Rational(3, 2)*vv + sp.Rational(9, 2)*w)))
Bdot = sp.simplify(red(h*sp.diff(B, l)))
# On Z=B: Zdot - Bdot = (1-B^2)/2 -111t^2/128 -3v/2 + 9w/2 - Bdot
tt, ww, dd = sp.symbols('t w d', real=True)
Bs = sp.sqrt(1 + 4*ww)
# Bdot = h*(1/(2B))*4*wdot/h... = 2*wdot/B ; wdot = 2(x-2t)w with x = B + 9t/8 on contact
xc = Bs + 9*tt/8
contact = (1 - Bs**2)/2 - sp.Rational(111, 128)*tt**2 + sp.Rational(9, 2)*ww - 2*(2*(xc - 2*tt)*ww)/Bs   # Bdot = 2*wdot/B, wdot = 2(x-2t)w
print('contact expression (without -3v/2):', sp.simplify(contact), '; claimed: -111t^2/128 - 3w/2 + 7wt/(2B)  diff =', sp.simplify(contact - (-sp.Rational(111, 128)*tt**2 - sp.Rational(3, 2)*ww + 7*ww*tt/(2*Bs))))
# polynomial positivity claims for d in [0,5/2]
A_ = sp.Rational(39, 2) + 9*dd; C_ = 20 - 8*dd
lead = sp.expand(A_**2 - 4*dd*C_**2); mid = sp.expand(14*A_ - C_**2)
disc = sp.factor(mid**2 - 4*49*lead)
print('lead =', lead, '; mid =', mid, '; disc =', disc)
print('lead roots:', sp.Poly(lead, dd).nroots(), '; mid roots:', sp.Poly(mid, dd).nroots(), '; -146+212d+64d^2 roots:', sp.Poly(-146 + 212*dd + 64*dd**2, dd).nroots())
