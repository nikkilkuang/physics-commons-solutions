"""Computer-algebra checks of the analytic steps (sympy).  Every line prints PASS/FAIL."""
import sympy as sp
ok = lambda name, e: print(('PASS ' if e else 'FAIL ')+name, flush=True)
Z = lambda e: sp.simplify(sp.expand(e)) == 0
# 1. kernel J[g] = d/dt int g(t-u)g(u)du - g^2 on g = exp(a l), exp(b l): symbol Gam(1+a)Gam(1+b)/Gam(1+a+b) - 1
a, b, e = sp.symbols('a b e')
lg = lambda x: -sp.EulerGamma*x+sum(sp.zeta(k)*(-x)**k/k for k in range(2, 6))         # ln Gam(1+x), DLMF 5.7.3
E = sp.expand(lg(e*a)+lg(e*b)-lg(e*(a+b))); ser = sp.expand(sp.series(sp.exp(sp.expand(E)), e, 0, 4).removeO()-1)
ok('J symbol = -zeta(2) ab + zeta(3) ab(a+b) + O(4)', Z(ser-(-sp.zeta(2)*a*b*e**2+sp.zeta(3)*a*b*(a+b)*e**3)))
import mpmath as mp
ok('   same, numerically at a=0.01, b=0.02', abs(mp.gamma(1.01)*mp.gamma(1.02)/mp.gamma(1.03)-1+mp.zeta(2)*2e-4-mp.zeta(3)*2e-4*0.03) < 1e-6)
t, u, B, g1 = sp.symbols('t u B g1', positive=True)
conv = 2-sp.pi**2/6 if abs(mp.quad(lambda v: mp.log(v)*mp.log(1-v), [0, 0.5, 1])-(2-mp.pi**2/6)) < 1e-12 else sp.nan   # int_0^1 ln(1-u) ln u du
# g = -B ln t : int_0^t g(t-w)g(w)dw = B^2 t [L^2 + 2L*(-1) + (2 - zeta2)], d/dt -> B^2[L^2 - zeta2]
L = sp.log(t); I = B**2*t*(L**2-2*L+2-sp.zeta(2)); ok('J[-B ln t] = -zeta(2) B^2 exactly (int ln u ln(1-u) = 2 - zeta(2): %s)' % sp.simplify(conv-(2-sp.pi**2/6)), Z(sp.diff(I, t)-B**2*L**2+sp.zeta(2)*B**2))
# 2. density-shift identity (fixed c): (S-F)^-1 = S^-1 + M,  S = 1/(1-n c)
n, c, M, r = sp.symbols('n c M rho'); S = 1/(1-n*c); F = S-1/(1/S+M)
lhs = sp.diff(n*F, n)/n                                          # change of <n_k n_-k>/V per n when the density is shifted (M fixed)
f = F/S; absorb = c*F*(S-F); static = S*F/n                      # absorption vertex + static three-point weight (convolution approx.)
ok('absorption vertex + static three-point weight = (1/n) d(nF)/dn at fixed c, M', Z(sp.together(lhs-absorb-static)))
ok('d f/d n at fixed c and M = c S f (1-f)', Z(sp.together(sp.diff(f, n)-c*S*f*(1-f))))
# 3. one soft line = second derivative: most singular part for sigma = mu2 g^2 + mu3 g^3
g, m2, m3, s1 = sp.symbols('g mu2 mu3 sigma1'); P = m2*g**2+m3*g**3; g_n = s1/sp.diff(P, g); g_nn = sp.diff(g_n, g)*g_n
ok('(1/2) g_nn = -(mu2 + 3 mu3 g) sigma1^2/P\'^3', Z(sp.together(g_nn/2+(m2+3*m3*g)*s1**2/sp.diff(P, g)**3)))
# 4. mean-field solutions of  -zeta(2) g'^2 + mu3 g^3 = sigma
l = sp.symbols('l', positive=True); gc = 4*sp.zeta(2)/(m3*l**2); ok('critical decay 4 zeta(2)/(mu3 l^2)', Z(-sp.zeta(2)*sp.diff(gc, l)**2+m3*gc**3))
# 5. scaling: g0, xi0, l0 make all coefficients 1
d, G, D = sp.symbols('d Gamma D', positive=True); m3p = sp.symbols('mu3', positive=True); g0 = (D*m3p**((d-4)/2)*G**(-d/2))**(1/(6-d))
xi0 = sp.sqrt(G/m3p)/g0; l0 = sp.sqrt(sp.zeta(2)/(m3p*g0))
sm = lambda e: sp.simplify(sp.powsimp(sp.expand_log(sp.log(e), force=True)))
ok('gradient term', sm(G*g0/xi0**2/(m3p*g0**3)) == 0); ok('time term', sm(sp.zeta(2)*g0**2/l0**2/(m3p*g0**3)) == 0)
ok('noise term', all(abs(sp.N(sm(D*xi0**(-d)/(m3p*g0**3)**2).subs({d: dd, G: 0.37, D: 0.021, m3p: 0.13}))) < 1e-12 for dd in (3, 4, 5)))
# 6. one-loop integrals and flow in d = 6 - eps (T = 0 random field, one noise contraction)
q, m = sp.symbols('q m', positive=True)
mass = sp.symbols('r')+3*m3*g**2; I2 = -2*mass*sp.symbols('I3')     # log part of int (Gam q^2 + mass)^-2 ;  I3 = int (Gam q^2)^-3
eq = sp.expand(sp.symbols('r')*g+m3*g**3+3*m3*g*D*I2); rr = sp.symbols('r'); I3 = sp.symbols('I3')
ok('delta mu3 = -18 mu3^2 D I3', Z(eq.coeff(g, 3)-m3+18*m3**2*D*I3)); ok('delta r = -6 mu3 r D I3', Z(eq.coeff(g, 1)-rr+6*m3*rr*D*I3))
eps = sp.symbols('eps'); us = eps/18; nuinv = 2-6*us; bn = 1-eps/2; psi = sp.Rational(1, 2)+eps/4; yh = 3-eps/2
ok('1/nu = 2 - eps/3', Z(nuinv-2+eps/3)); th = sp.series(bn/psi, eps, 0, 2).removeO(); ok('theta = 2 - 2 eps', Z(th-2+2*eps))
ok('mean field at eps=0: psi/y_h = 1/6, (beta/nu)/y_h = 1/3', psi.subs(eps, 0)/yh.subs(eps, 0) == sp.Rational(1, 6) and bn.subs(eps, 0)/yh.subs(eps, 0) == sp.Rational(1, 3))
# 7. dynamic one-loop terms of order (g')^2 : quasi-static expansion of dg = K^-1 (s + 2 z2 g' d_l dg), K = Gam q^2 + m(l)
z2, x = sp.symbols('zeta2 x'); mu, gp = sp.symbols('mu3 gp'); gl = sp.Function('g')(l); K = x+3*mu*gl**2
G0 = 1/K; G1 = G0*2*z2*sp.diff(gl, l)*sp.diff(G0, l)                # first correction (order g'^2, g'' dropped at this order)
sub = {sp.diff(gl, l): gp, gl: g}
T1 = sp.simplify((3*mu*gl*2*G0*G1).subs(sub)*(x+3*mu*g**2)**4); T2 = sp.simplify((z2*sp.diff(G0, l)**2).subs(sub)*(x+3*mu*g**2)**4)
ok('3 mu3 g <dg^2> at order g\'^2: -72 zeta2 mu3^2 g^2 g\'^2 int K^-4', Z(T1+72*z2*mu**2*g**2*gp**2)); ok('zeta2 <(d_l dg)^2>: 36 zeta2 mu3^2 g^2 g\'^2 int K^-4 (UV finite in d=6)', Z(T2-36*z2*mu**2*g**2*gp**2))
# 8. explicit one-loop diagrams at A3.  Static Dyson equation y/(1-y) = sigma_k + A1 y + A2[y,y] (two wave numbers, general numbers), expanded to
#    second order in a perturbation around the state y0 = a g + X g^2.  Classes: -3 a^3 (three bubbles in series), -6 a X, +6 A2[a,X].
import random; random.seed(1); R_ = lambda: sp.Rational(random.randint(1, 40), 41)
def two_mode():
    """a random two-wave-number model at an A3 point: choose a, a*, and A2 such that sum a*a = sum a*a^2 = sum a* A2[a,a] = 1"""
    a1, a2 = R_(), R_(); b1, b2 = sp.symbols('b1 b2'); so = sp.solve([b1*a1+b2*a2-1, b1*a1**2+b2*a2**2-1], [b1, b2]); av = sp.Matrix([a1, a2]); bv = sp.Matrix([so[b1], so[b2]])
    w = sp.Matrix([-bv[1], bv[0]]); e_ = R_()/2; c = sp.Matrix([-av[1], av[0]]); w = w/(c.dot(w)); A1 = av*bv.T+e_*w*c.T    # c.a = 0, a*.w = 0: A1 a = a, a* A1 = a*, second eigenvalue e_
    T = [[[R_() for _ in range(2)] for _ in range(2)] for _ in range(2)]
    A2 = lambda u_, v_: sp.Matrix([sum((T[k][i][j]+T[k][j][i])/2*u_[i]*v_[j] for i in range(2) for j in range(2)) for k in range(2)])
    sh = (1-bv.dot(A2(av, av)))/bv.dot(bv); A2f = lambda u_, v_: A2(u_, v_)+sh*bv*(bv.dot(u_)*bv.dot(v_)); return av, bv, A1, A2f
av, bv, A1m, A2f = two_mode(); ok('random two-mode A3 model: A1 a = a, a* A1 = a*, sum a* A2[a,a] = 1', (A1m*av-av).is_zero_matrix and (bv.T*A1m-bv.T).is_zero_matrix and bv.dot(A2f(av, av)) == 1); sq = lambda u_, v_: sp.Matrix([u_[i]*v_[i] for i in range(2)])
rhsX = A2f(av, av)-sq(av, av); Xs = (sp.eye(2)-A1m+av*bv.T).LUsolve(rhsX-av*bv.dot(rhsX)); Xs = Xs-av*bv.dot(Xs)
mu3v = bv.dot(sq(av, sq(av, av)))+2*bv.dot(sq(av, Xs))-2*bv.dot(A2f(av, Xs))
gg = sp.symbols('gg'); y0 = av*gg+Xs*gg**2; ph = av+2*Xs*gg                                  # ladder with its first correction, per unit chi_q s_q
src = A2f(ph, ph)-sp.Matrix([ph[i]**2/(1-y0[i])**3 for i in range(2)])                         # second-order source
W = Xs                                                                                        # slaved part of the second-order response at g = 0
lin = sp.Matrix([1/(1-y0[i])**2-1 for i in range(2)]); extra = sp.Matrix([lin[i]*W[i] for i in range(2)])-2*A2f(y0, W)
tot_ = sp.series(sp.together(bv.dot(src)-bv.dot(extra)), gg, 0, 2).removeO(); ok('one-loop diagrams at A3: order g^0 cancels, order g coefficient = -3 mu3', Z(tot_.coeff(gg, 0)) and Z(tot_.coeff(gg, 1)+3*mu3v))
sg_ = sp.symbols('sg_1:3'); g3 = sp.Matrix(sg_)                                                # independent route: solve y order by order for uniform sigma*a source
yy = av*gg+Xs*gg**2+g3*gg**3; eq_ = [sp.series(yy[i]/(1-yy[i]), gg, 0, 4).removeO()-(A1m*yy)[i]-sp.expand(A2f(yy, yy)[i]) for i in range(2)]
ok('projected cubic coefficient of the static equation = mu3', Z(sp.expand(sum(bv[i]*sp.expand(eq_[i]).coeff(gg, 3) for i in range(2)))-mu3v) and all(Z(sp.expand(eq_[i]).coeff(gg, k)) for i in range(2) for k in (1, 2)))
# two parallel lines in a strictly frozen density u at fixed memory kernels: w = c S F (static weight), x = w (1-f) (absorption = emission amplitude), dF/du = x+w
f1, f2, w1, w2 = sp.symbols('f1 f2 w1 w2'); x1, x2 = w1*(1-f1), w2*(1-f2)
ok('frozen density, two parallel lines: (x1+w1)(x2+w2) = 2 x1 x2 + w1 w2 (1-f1 f2) + w1 w2', Z((x1+w1)*(x2+w2)-(2*x1*x2+w1*w2*(1-f1*f2)+w1*w2)))
