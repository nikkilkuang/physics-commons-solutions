"""Checks every analytic statement and every table of solution.md, Sections 1-5, 8 and 9, and the exact part of Theorem E (i) (Section 7), in the order of the text.
Units L = 1; eps = G E, j = G J, s = G S/pi = A/4 pi, q = eps - j.  Run time about 10 s.  Prints PASS/FAIL per statement."""
import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar

all_ok = True


def check(name, cond, info=''):
    global all_ok
    all_ok &= bool(cond)
    print(('PASS  ' if cond else 'FAIL  ')+name+('   ['+info+']' if info else ''))


def zero(expr):
    return sp.simplify(expr) == 0


def positive_coefficients(expr, *v):
    return all(c > 0 for c in sp.Poly(sp.expand(expr), *v).coeffs())


# numerical versions of the functions used in the text
f = lambda q: (np.sqrt(1+16*q*q)-1)/2                        # core value
g = lambda s: .5*s*np.sqrt((1+s)*(1+3*s))                    # Theorem B
e_K = lambda s, j: np.sqrt(s*(1+s)**2/4+(1+s)*j*j/s)         # (K1)
j_SR = lambda s: .5*s**1.5*np.sqrt(1+s)                      # w = 1 curve
e_SR = lambda s: .5*np.sqrt(s)*(1+s)**1.5
s_SR = lambda e: brentq(lambda s: e_SR(s)-e, 0, 2*np.sqrt(2*e)+4*e*e+1, xtol=1e-16, rtol=1e-14)
U = lambda q, j: min(q*(q+2*j)/(q+j), s_SR(q+j))             # upper bound of Theorem A

print('--- Section 1: Kerr-AdS4')
r, a = sp.symbols('r a', positive=True)                      # horizon radius, rotation parameter
Xi = 1-a**2
m = (r**2+a**2)*(1+r**2)/(2*r)
eps, J, s = m/Xi**2, a*m/Xi**2, (r**2+a**2)/Xi
beta = 4*sp.pi*(r**2+a**2)/(r*(1+a**2+3*r**2-a**2/r**2))
om = a*(1+r**2)/(r**2+a**2)
core = {r: sp.sqrt(a)}
check('(K1) eps^2 = s(1+s)^2/4 + (1+s)j^2/s', zero(eps**2-s*(1+s)**2/4-(1+s)*J**2/s))
check('(K2) q^2 - s(1+s)/4 = (j-sq)^2/(s(1+s))', zero((eps-J)**2-s*(1+s)/4-(J-s*(eps-J))**2/(s*(1+s))))
check('first law pi ds = beta (d eps - w dj)', all(zero(sp.pi*sp.diff(s, v)-beta*(sp.diff(eps, v)-om*sp.diff(J, v))) for v in (r, a)))
check('w = 1 at r+^2 = a; there s = a/(1-a), q = sqrt(s(1+s))/2, j = s^(3/2) sqrt(1+s)/2',
      zero(om.subs(core)-1) and zero(s.subs(core)-a/(1-a)) and zero(((eps-J)**2-s*(1+s)/4).subs(core)) and zero((J**2-s**3*(1+s)/4).subs(core)))
q_ = np.logspace(-3, 3, 200)
check('band: j > j_*(q) = q f(q) is the w = 1 curve', np.allclose(j_SR(f(q_)), q_*f(q_), rtol=1e-9))

print('--- Section 2: Theorem A')
action = beta*(eps-om*J)-sp.pi*s
check('action = beta (1-r^2)(r^2+a^2)/(4 Xi r): zero at r+ = 1', zero(action-beta*(1-r**2)*(r**2+a**2)/(4*Xi*r)))
Om = 2*a/(1+a**2)
check('Hawking-Page line: beta = pi(1+a^2) = 2pi/(1+sqrt(1-Omega^2)), Omega = 2a/(1+a^2)',
      zero(beta.subs(r, 1)-sp.pi*(1+a**2)) and zero(om.subs(r, 1)-Om) and zero(1-Om**2-((1-a**2)/(1+a**2))**2))
E, j = sp.symbols('E j', positive=True)
line = (1+a**2)*E-2*a*j
check('min over a of (1+a^2) eps - 2 a j = (eps^2-j^2)/eps at a = j/eps', sp.solve(sp.diff(line, a), a) == [j/E] and zero(line.subs(a, j/E)-(E**2-j**2)/E))
grid = [(q, j_SR(f(q))*(1+t)) for q in np.logspace(-3, 3, 60) for t in np.logspace(-6, 6, 60)]
gap = np.array([U(q, jj)-f(q) for q, jj in grid])
check('0 <= U - f < 1/2 in the band', gap.min() > -1e-9 and gap.max() < .5, 'largest on the grid %.4f' % gap.max())
check('U increases with q and with j', all(U(q*1.01, jj) >= U(q, jj)*(1-1e-12) and U(q, jj*1.01) >= U(q, jj)*(1-1e-12) for q, jj in grid[::7]))
print('      j = c eps^2 (below the extremal Kerr curve for c > 1): s_SR(eps)/f(q) =',
      ', '.join('c=%g eps=%g: %.4f' % (c, e, s_SR(e)/f(e-c*e*e)) for c in (1, 2, 5) for e in (1e-2, 1e-3)))
S = sp.symbols('S', positive=True)                           # an independent area variable
E2 = S*(1+S)**2/4+(1+S)*j**2/S
check('Kerr-AdS4 obeys s <= (eps^2-j^2)/eps: (eps^2-j^2)^2 - s^2 eps^2 = (s(1-s^2)/4 + j^2/s)^2', zero((E2-j**2)**2-S**2*E2-(S*(1-S**2)/4+j**2/S)**2))
e1, j1, s1 = (sp.simplify(v.subs(r, 1)) for v in (eps, J, s))
check('hole with r+ = 1: s1 = (e1^2-j1^2)/e1 and zero action', zero(s1-(e1**2-j1**2)/e1) and zero(action.subs(r, 1)))
tau = lambda e, a_: e*(1-a_**2)**2/(1+a_**2)
check('tau (e1,j1) = (eps, a eps)', zero(tau(E, a)*e1-E) and zero(tau(E, a)*j1-a*E))
t2 = sp.factor(1-tau(sp.sqrt(S)*(1+S)**sp.Rational(3, 2)/2, S/(1+S))**2)
check('tau < 1 on the w = 1 curve (there j/eps = s/(1+s)), and tau falls with a',
      zero(t2-(16*S**4+40*S**3+40*S**2+19*S+4)/(4*(1+S)*(2*S**2+2*S+1)**2)) and zero(sp.diff(tau(1, a), a)+2*a*(1-a**2)*(3+a**2)/(1+a**2)**2))

gS = S*sp.sqrt((1+S)*(1+3*S))/2                              # spin of the extremal hole of area S
r1, r2, N12 = sp.sqrt(S*(2+3*S)), sp.sqrt((1+S)*(1+3*S)), 6*S**2+6*S+1
check('extremal holes: eps = (1+s) sqrt(s(2+3s))/2', zero(E2.subs(j, gS)-(1+S)**2*S*(2+3*S)/4))
check('q_ext(s) = eps - g increases: dq_ext/ds = (6s^2+6s+1)(1/r1 - 1/r2)/2 with r2^2 - r1^2 = 1+2s > 0',
      zero(sp.expand(sp.diff((1+S)*r1/2, S)*r1-N12/2)) and zero(sp.expand(sp.diff(gS, S)*r2-N12/2)) and zero(sp.expand(r2**2-r1**2)-1-2*S))
check('q_ext(0) = 0 and q_ext(s)/s -> 1/sqrt(3)', sp.limit((1+S)*r1/2-gS, S, 0) == 0 and zero(sp.limit(((1+S)*r1/2-gS)/S, S, sp.oo)-1/sp.sqrt(3)))

print('--- Section 3: Theorem B')
x, t, l = sp.symbols('x t lambda', positive=True)
al = sp.sqrt(1+t*x**2)
B = sp.Function('B')(x)
check("alpha^2 = 1+t x^2 gives alpha^3 alpha'' = t", zero(al**3*sp.diff(al, x, 2)-t))
check('integration by parts', zero(B*sp.diff(al, x)**2-sp.diff(B, x, 2)*al**2/2+B*al*sp.diff(al, x, 2)-sp.diff(B*al*sp.diff(al, x)-sp.diff(B, x)*al**2/2, x)))
P, R = 1+l, 1+l/3
K = 2*(1+t)+2*l*(1+t/3)
check('K = 2(P+tR); (P+tR)^2/t has its minimum 4PR at t = P/R', zero(K-2*(P+t*R)) and zero(((P+t*R)**2/t).subs(t, P/R)-4*P*R) and zero(sp.diff((P+t*R)**2/t, t).subs(t, P/R)))
u = sp.symbols('u', positive=True)
gs = u*sp.sqrt((1+u)*(1+3*u))/2
check("g'' > 0 and g(0) = 0", positive_coefficients(sp.simplify(sp.diff(gs, u, 2)*sp.sqrt((1+u)*(1+3*u))**3), u) and gs.subs(u, 0) == 0)
# extremal Kerr-AdS4 horizon: a^2 = r^2(1+3r^2)/(1-r^2)
A2 = r**2*(1+3*r**2)/(1-r**2)
c = (r**2+A2)/(1-A2)                                         # = A/4 pi
Be = (1-x**2)*(r**2+A2)*(1-A2*x**2)/((1-A2)*(r**2+A2*x**2))
W = r**2+A2*x**2                                             # alpha^2
lam = 3*c
stab = lambda k2: sp.simplify(-(Be*(sp.diff(W, x, 2)/2-sp.diff(W, x)**2/(4*W))+sp.diff(Be, x)*sp.diff(W, x)/2)-sp.diff(Be, x, 2)*W/2-k2*Be/W+lam*W)
k2 = sp.simplify(stab(0).subs(x, 0)/(Be/W).subs(x, 0))       # Omega_phi = sqrt(k2) B/alpha^2
jE = (r**2+A2)*(1+r**2)/(2*r)*sp.sqrt(A2)/(1-A2)**2
res = [abs(sp.N((4*jE/c).subs(r, v)-sp.sqrt(k2.subs(r, v))*sp.Integral((Be/W).subs(r, v), (x, -1, 1)).evalf(25), 20)) for v in (sp.Rational(1, 5), sp.Rational(2, 5), sp.Rational(11, 20))]
check('extremal horizon: T = 0 at this a; a^2/r^2 = P/R', zero(1+A2+3*r**2-A2/r**2) and zero(A2/r**2-(1+lam)/(1+lam/3)))
check('extremal horizon: alpha^2 = r^2+a^2x^2 is an exact zero mode with Omega = kappa B/alpha^2; spin equals (c/4) int Omega', stab(k2) == 0 and max(res) < 1e-15)
check('extremal horizon: j = g(s) exactly', zero(jE**2-c**2*(1+c)*(1+3*c)/4))

print('--- Section 4: Theorem C')
h = lambda s_: e_SR(s_)-g(s_)                                # s <= s_SR(q+g(s))  <=>  h(s) <= q
s_top = minimize_scalar(lambda v: -h(v), bounds=(.1, 1), method='bounded', options={'xatol': 1e-12}).x


def Ustar(q):
    """sup{s : s <= U(q,g(s))}"""
    s_can = brentq(lambda v: g(v)*(2*q-v)-q*(v-q), q, 2*q, xtol=1e-15, rtol=1e-14)      # first entry of U
    if q >= h(s_top):
        return s_can
    s_lo, s_hi = brentq(lambda v: h(v)-q, 1e-14, s_top, xtol=1e-15), brentq(lambda v: h(v)-q, s_top, 1e3)
    assert s_hi > s_can                                      # no second admissible interval
    return min(s_can, s_lo)


check('U* against a brute-force supremum', all(abs(Ustar(q)-max(y for y in np.linspace(1e-9, 2*q, 4001) if y <= U(q, g(y)))) <= 2.02*q/4000 for q in (.01, .1, .164, .166, .172, .3, 2.)))
print('      U*/f:', ', '.join('%g: %.4f' % (q, Ustar(q)/f(q)) for q in (.001, .01, .05, .1, .16488, .2, .5, 1, 2, 5, 10, 100)))
Q = np.unique(np.r_[np.logspace(-3, 3, 2001), np.linspace(.1648, .1650, 2001)])
ratio, diff = np.array([Ustar(q)/f(q) for q in Q]), np.array([Ustar(q)-f(q) for q in Q])
check('U*/f <= 2.553, U*-f <= 0.2292', ratio.max() < 2.553 and diff.max() < .22925 and ratio.min() > 1-1e-9,
      'max ratio %.4f at q=%.5f; max difference %.4f at q=%.3f; q->inf limit %.4f' % (ratio.max(), Q[ratio.argmax()], diff.max(), Q[diff.argmax()], .5-.5/3**.5))
check('j_SR(s) < g(s)', all(j_SR(v) < g(v) for v in np.logspace(-4, 4, 100)))
d = sp.symbols('d', positive=True)
jc = S**sp.Rational(3, 2)*sp.sqrt(1+S)/2
ec = sp.sqrt(S)*(1+S)**sp.Rational(3, 2)/2
check('core plus distant matter (d,d): eps^2 - eps_K(s,j)^2 = -d^2/s', zero((ec+d)**2-S*(1+S)**2/4-(1+S)*(jc+d)**2/S+d**2/S))
X_, A_ = 8*sp.pi*(eps-J).subs(core), 4*sp.pi*s.subs(core)     # units G = 1
rh = sp.sqrt(a)                                              # r_+ on the core
rho = sp.symbols('rho', positive=True)                       # Poincare disc: metric 4 dx^2/(1-|x|^2)^2, disc |x| < r_+
circ, disc = 4*sp.pi*rh/(1-a), sp.integrate(8*sp.pi*rho/(1-rho**2)**2, (rho, 0, rh))
check('core = disc of radius r_+ in the Poincare disc: circumference 8 pi G(E-J), area A, X^2 = A^2 + 4 pi A, geodesic curvature = kappa = 2 pi/beta, kappa X = A + 2 pi',
      zero(X_-circ) and zero(A_-disc) and zero(X_**2-A_**2-4*sp.pi*A_) and zero((1+a)/(2*rh)-(2*sp.pi/beta).subs(core)) and zero((2*sp.pi/beta).subs(core)*X_-A_-2*sp.pi) and zero((sp.diff(circ, a)/sp.diff(disc, a)-(1+a)/(2*rh)).subs(a, rho**2))
      and all(zero(e.rewrite(sp.exp)) for e in ((1+A_/(2*sp.pi)).subs(a, sp.tanh(rho/2)**2)-sp.cosh(rho), (X_/(2*sp.pi)).subs(a, sp.tanh(rho/2)**2)-sp.sinh(rho), (2*sp.pi/beta).subs(core).subs(a, sp.tanh(rho/2)**2)-sp.coth(rho))))
mu, M0, rs = sp.symbols('mu M0 r_s', positive=True); Ns = sp.sqrt(1-2*M0/rs)      # light static shell (local mass mu) at r_s around a Schwarzschild hole
M1, k1 = M0+Ns*mu, 1/(4*M0)*sp.sqrt((1-2*(M0+Ns*mu)/rs)/(1-2*M0/rs))              # total mass; surface gravity with the time normalised at infinity
check('light shell at r_s: d(4 M kappa)/d mu = (1-3M/r_s)/(M N); equilibrium pressure p/sigma = (M/r_s)/(2 N^2) is 1 at r_s = 5M/2',
      zero(sp.diff(4*M1*k1, mu).subs(mu, 0)-(1-3*M0/rs)/(M0*Ns)) and zero((sp.diff(Ns, rs)*rs/(2*Ns)-(M0/rs)/(2*Ns**2))) and zero(((M0/rs)/(2*Ns**2)).subs(rs, 5*M0/2)-1))
print('      D needed to violate (*), D = (j+sqrt(s(1+s))/2)/eps_K(s,j) - 1:')
for sv in (.01, .1, 1., 10., 30.):
    print('        s=%-5g j_SR/g=%.3f ' % (sv, j_SR(sv)/g(sv)), '  '.join('j/g=%g: %.4f' % (X, (X*g(sv)+.5*np.sqrt(sv*(1+sv)))/e_K(sv, X*g(sv))-1) for X in (.6, .8, .9, 1.)))

print('--- Section 5: around the core')
y = sp.symbols('y', nonnegative=True)
rp = sp.symbols('r_p', positive=True)
Dr = (r**2+a**2)*(1+r**2)-(rp**2+a**2)*(1+rp**2)/rp*r
Dth, Sig, w_BL = 1-a**2*x**2, r**2+a**2*x**2, a*(1-a**2)/(rp**2+a**2)     # Boyer-Lindquist frame rotates with -a at infinity
gKK = (-Dr*(1-a*(1-x**2)*w_BL/Xi)**2+Dth*(1-x**2)*(a-(r**2+a**2)*w_BL/Xi)**2)/Sig
check('Boyer-Lindquist angular velocity + a = w', zero(w_BL+a-a*(1+rp**2)/(rp**2+a**2)))
formula = y*(rp+y+(2*rp**3+6*rp**2*y+4*rp*y**2+y**3)*x**2+(rp**5+rp**4*y)*x**4)/(r**2+a**2*x**2)
check('-g(K,K) on the core equals the formula of Proposition D (all terms positive)', zero((gKK+formula).subs(a, rp**2).subs(r, rp+y)))
dq = sp.diff(sp.sqrt(S*(1+S))/2, S)
check('along the cores d(eps-j) = (pi/beta) ds', zero((dq-(sp.pi/beta).subs(core)).subs(S, a/(1-a))))
e_x = lambda s: g(s)+.5*np.sqrt(s*(1+s))                     # least energy that (*) allows an extremal hole of area s
x_e = lambda s: np.sqrt((e_x(s)**2-s*(1+s)**2/4)*s/(1+s))/g(s)
grid = np.geomspace(1e-3, 1e3, 400)
check('eps_K(s, x_e g(s)) = g(s) + sqrt(s(1+s))/2, x_e < 1, and eps_K grows with j', all(abs(e_K(s_, x_e(s_)*g(s_))/e_x(s_)-1) < 1e-12 and x_e(s_) < 1 for s_ in grid))
print('      x_e(s):', ', '.join('%g: %.4f' % (s_, x_e(s_)) for s_ in (.01, .1, .3, 1, 3, 10, 30)))

print('--- Section 7: null shells, 8 pi G (E-J) >= (4/3) A')
z, p, n1, n2, Vc, Vs = sp.symbols('z p n1 n2 V_c V_s', real=True)       # p = P_z in [0,1]; c = sqrt(m) e1, *c = sqrt(m) e2, m = 1-p^2; V_c = V.c, V_s = V.*c
C, a_, b_ = sp.Rational(4, 3), sp.Rational(5, 7), sp.Rational(8, 15)
m = 1-p**2
ph1, ph2, psi = (C+b_*p)/(1+p), p*(b_*p*z-a_)/(1+p)**2, -b_*p**2/(1+p)
D = sp.diff
# terms of div(ph1 c + ph2 *c + psi *V) without chi_P: Dz = p V - z c + *c, DP_z -> p c, div c -> -(1+p^2), div *c -> 0, div *V -> 2(V.*c - p), V.*V = 0, c.*V = -V.*c
Dz = dict(c=p*Vc-z*m, sc=p*Vs+m, sV=z*Vs+Vc)
Dp = dict(c=p*m, sc=0, sV=-p*Vs)
free = D(ph1, z)*Dz['c']+D(ph1, p)*Dp['c']-ph1*(1+p**2) + D(ph2, z)*Dz['sc']+D(ph2, p)*Dp['sc'] + D(psi, z)*Dz['sV']+D(psi, p)*Dp['sV']+2*psi*(Vs-p)
check('terms without chi_P add up to exactly 4/3, for all V', zero(-free-C))
F = ((1+z**2)/2-p*(z*ph1-ph2))*(n1**2+n2**2) - m*(ph1*n2-ph2*n1+D(psi, p)*(n2-z*n1))**2/2 - m*(n2-z*n1)*(D(ph1, p)*n1+D(ph2, p)*n2)
F = sp.Poly(sp.expand(sp.cancel(2*(1+p)**3*F)), n1, n2)
M = sp.Matrix([[F.coeff_monomial(n1**2), F.coeff_monomial(n1*n2)/2], [F.coeff_monomial(n1*n2)/2, F.coeff_monomial(n2**2)]])
k_ = C-b_
B = (1+z**2)*(1+p)**3-2*C*p*z*(1+p)**2-2*p**2*(1+p)*(a_+b_*z)
H = sp.Matrix([[B-2*k_*(1-p)*(1+p)**2*z-(1-p)*p**2*(a_+2*b_*z)**2, 0], [0, B+2*(1-p**2)*(a_*(1-p)-2*p*b_*z)-(1-p)*(C+k_*p)**2]])
H[0, 1] = H[1, 0] = (1-p)*(1+p)**2*k_-(1-p**2)*z*(a_*(1-p)-2*p*b_*z)-(1-p)*p*(C+k_*p)*(a_+2*b_*z)
check('matrix M(z,p) of the text', (M-H).applyfunc(sp.expand) == sp.zeros(2))
co = [M.applyfunc(lambda x: sp.Poly(x, z).coeff_monomial(z**e)) for e in range(3)]
Sk = sp.Matrix([[0, 1], [-1, 0]])*sp.Rational(3, 10)
Gr = sp.Matrix(sp.BlockMatrix([[co[0], co[1]/2+Sk], [co[1]/2-Sk, co[2]]]))
zz = sp.Matrix(sp.BlockMatrix([[sp.eye(2)], [z*sp.eye(2)]]))
check('M(z,p) = (1,z) Gram (1,z)^T', (zz.T*Gr*zz-M).applyfunc(sp.expand) == sp.zeros(2))
mins = [sp.Poly(sp.expand(Gr[:i, :i].det()), p) for i in range(1, 5)]
check('Gram matrix positive definite for 0 <= p <= 1 (exact: no root of the 4 leading minors in [0,1], positive at 0)', all(d_.count_roots(0, 1) == 0 and d_.eval(0) > 0 for d_ in mins), 'degrees %s, values at p=0: %s' % ([d_.degree() for d_ in mins], ', '.join(str(d_.eval(0)) for d_ in mins)))
x = sp.symbols('x', positive=True)
check('(4x/3)^2 >= x(1+x) iff x >= 9/7', sp.solve(sp.Rational(16, 9)*x**2-x*(1+x), x) == [sp.Rational(9, 7)])
qq = np.linspace(0, 5, 500001)
check('max over q of 3q/2 - f(q) = 1/2 - sqrt(7)/8', abs((1.5*qq-f(qq)).max()-(.5-7**.5/8)) < 1e-9, '%.4f' % (.5-7**.5/8))
e_, q_ = sp.symbols('eps q', positive=True)
h = 2*q_-q_**2/e_                                            # (eps^2-j^2)/eps; grows with eps and, for q <= eps, with q
check('q >= 2s/3 and eps >= s imply s <= (9/8)(eps^2-j^2)/eps', zero(D(h, e_)-(q_/e_)**2) and zero(D(h, q_)-2*(e_-q_)/e_) and zero(h.subs({q_: 2*x/3, e_: x})-8*x/9))

print('--- Section 8: AdS4 x S7 (S7 radius 2)')
G11, om9 = 128*np.pi**4/3, np.pi**5/12                       # G11/G4 = volume of S7 with radius 2; om9 = area of the unit S9
r_h = lambda q: (16*np.pi*G11*q/(9*om9))**.125               # 11D Schwarzschild: M = 9 om9 r_h^8/(16 pi G11), S = om9 r_h^9/(4 G11)
s_11 = lambda q: om9*r_h(q)**9/(4*G11*np.pi)
check('r_h^8 = (24576/27) q and s_11 = r_h^9/2048', abs(r_h(1.)**8/(24576/27)-1) < 1e-12 and abs(s_11(1.)*2048/r_h(1.)**9-1) < 1e-12)
print('      ', ', '.join('q=%g: r_h=%.3f, s_11/f=%.3g' % (q, r_h(q), s_11(q)/f(q)) for q in (1e-7, 1e-6, 1e-5, 1e-4)))

print('--- Section 9: l = 1 moment of the energy density')
th, ph = X = sp.symbols('theta phi')
met = sp.diag(1, sp.sin(th)**2)
inv = met.inv()
Gam = lambda k, i, l_: sum(inv[k, n]*(sp.diff(met[n, i], X[l_])+sp.diff(met[n, l_], X[i])-sp.diff(met[i, l_], X[n])) for n in range(2))/2
hess = lambda Y: sp.Matrix(2, 2, lambda i, l_: sp.diff(Y, X[i], X[l_])-sum(Gam(k, i, l_)*sp.diff(Y, X[k]) for k in range(2)))
check('D_i D_j Y_1 = - g_ij Y_1', all(sp.simplify(hess(Y)+met*Y) == sp.zeros(2) for Y in (sp.cos(th), sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph))))

print('ALL PASS' if all_ok else 'SOME CHECK FAILED')
