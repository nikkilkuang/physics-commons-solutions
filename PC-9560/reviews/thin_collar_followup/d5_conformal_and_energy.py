"""d5: the inputs of the construction of X^# in Remark 5 that are not modules: (3.6) and (3.7).
(1) (3.6) by computer algebra at a point, for a general metric g, general K and a general factor u (value, gradient, Hessian free):
        16 pi mu~ = 16 pi mu/u^4 - 8 Delta_g u/u^5,      8 pi J~ = 8 pi J/u^2 + 4 K(grad u,.)/u^3     for g~ = u^4 g, K~ = u^2 K;
        on a surface where u = 1:  H~ = H + 4 d_nu u (checked for the coordinate surface s = 0), gamma, P, omega unchanged.
(2) (3.7), energy: rotationally symmetric example (Schwarzschild end of mass m0, w = potential with -Delta w >= 0): Hawking mass of large spheres of (1+eta w)^4/(1+eta w_0)^4 g against (m0 + eta c_w/2 pi)/(1+eta w_0)^2;
    and E_eta -> E as eta -> 0, so m(X^#) < (1-3 eps/4) M once m(X) < (1-eps) M."""
import numpy as np, sympy as sp, sys
ok = True
def rep(name, good, extra=''):
    global ok; ok &= bool(good); print(('ok   ' if good else 'FAIL ')+name+('   '+extra if extra else ''))
s, x, y = X = sp.symbols('s x y'); q = sp.Rational; pt = {s: 0, x: 0, y: 0}
g = sp.Matrix([[1+q(1,5)*x-q(1,3)*s+q(1,4)*x*y+q(1,6)*s*s, q(1,10)+q(1,7)*y, q(1,9)*s-q(1,8)*x], [q(1,10)+q(1,7)*y, 2+q(1,3)*s-q(1,5)*y+q(1,2)*s*x, q(1,6)*x+q(1,11)], [q(1,9)*s-q(1,8)*x, q(1,6)*x+q(1,11), 1-q(1,4)*x+q(1,5)*s+q(1,3)*y*y-q(1,7)*s*s]])
K = sp.Matrix([[q(1,2)+x-s, q(1,3)*y+q(1,5), q(1,4)*s-q(1,3)], [q(1,3)*y+q(1,5), -q(1,4)+q(1,2)*s, q(1,6)+x], [q(1,4)*s-q(1,3), q(1,6)+x, q(2,3)-y]])
u0 = sp.Symbol('u0', positive=True); c = sp.symbols('c1:4'); d = sp.symbols('d1:7')
u = u0+c[0]*s+c[1]*x+c[2]*y+d[0]*s*s/2+d[1]*x*x/2+d[2]*y*y/2+d[3]*s*x+d[4]*s*y+d[5]*x*y
def at(e): return sp.together(e.subs(pt))
def geo(g, K):
    n = 3; g0 = g.subs(pt); gi0 = g0.inv(); D = [g.diff(X[l]).subs(pt) for l in range(n)]; DD = [[g.diff(X[l], X[m]).subs(pt) for m in range(n)] for l in range(n)]
    low = lambda l, j, m: (D[m][l, j]+D[j][l, m]-D[l][j, m])/2; G = [[[sum(gi0[i, l]*low(l, j, m) for l in range(n)) for m in range(n)] for j in range(n)] for i in range(n)]
    # R_ljmk = (g_lk,jm + g_jm,lk - g_lm,jk - g_jk,lm)/2 + g_pq (G^p_jm G^q_lk - G^p_jk G^q_lm);  R = g^lm g^jk R_ljmk
    R = 0
    for l in range(n):
        for j in range(n):
            for m in range(n):
                for k in range(n):
                    r = (DD[j][m][l, k]+DD[l][k][j, m]-DD[j][k][l, m]-DD[l][m][j, k])/2+sum(g0[p, r_]*(G[p][j][m]*G[r_][l][k]-G[p][j][k]*G[r_][l][m]) for p in range(n) for r_ in range(n)); R += gi0[l, m]*gi0[j, k]*r
    dgi = [-gi0*D[l]*gi0 for l in range(n)]; K0 = K.subs(pt); dK = [K.diff(X[l]).subs(pt) for l in range(n)]; tr = (gi0*K0).trace(); dtr = [(dgi[l]*K0+gi0*dK[l]).trace() for l in range(n)]
    div = [sum(gi0[j, l]*(dK[l][i, j]-sum(G[m][l][i]*K0[m, j]+G[m][l][j]*K0[i, m] for m in range(n))) for j in range(n) for l in range(n))-dtr[i] for i in range(n)]
    mu = R+tr**2-(gi0*K0*gi0*K0).trace(); return sp.together(mu), div, G, gi0, K0
mu, J, G, gi, K0 = geo(g, K); mut, Jt, Gt, _, _ = geo(u**4*g, u**2*K)
sph = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]]); gu = [c[0], c[1], c[2]]; Hu = [[at(u.diff(X[i], X[j])) for j in range(3)] for i in range(3)]
Lap = sum(gi[i, j]*(Hu[i][j]-sum(G[m][i][j]*gu[m] for m in range(3))) for i in range(3) for j in range(3))
val = {u0: q(6,5), c[0]: q(1,3), c[1]: -q(2,7), c[2]: q(1,4), d[0]: q(1,2), d[1]: -q(3,5), d[2]: q(2,3), d[3]: q(1,7), d[4]: -q(1,9), d[5]: q(3,8)}
v = lambda e: sp.nsimplify(sp.sympify(e).subs(val))
rep('(1) orientation of the curvature formula: R = +6 for the unit 3-sphere', abs(geo(sp.diag(1, sp.sin(1+s)**2, sp.sin(1+s)**2*sp.sin(1+x)**2), sp.zeros(3, 3))[0].evalf() - 6) < 1e-12)
rep("(1) 16 pi mu~ = 16 pi mu/u^4 - 8 Delta u/u^5", sp.simplify(v(mut)-v(mu/u0**4-8*Lap/u0**5)) == 0)
rep("(1) 8 pi J~ = 8 pi J/u^2 + 4 K(grad u,.)/u^3", all(sp.simplify(v(Jt[i])-v(J[i]/u0**2+4*sum(gi[a, b]*gu[a]*K0[b, i] for a in range(3) for b in range(3))/u0**3)) == 0 for i in range(3)))
# H of {s = 0} for a metric with g_ss = 1, g_sA = 0 there: H = d_s log sqrt det gamma
gam = sp.Matrix([[2+s/3, q(1,11)], [q(1,11), 1+s/5]]); us = 1+c[0]*s; Ht = (sp.log((us**4*gam).det()).diff(s)/2/us**2).subs(s, 0); H = (sp.log(gam.det()).diff(s)/2).subs(s, 0)
rep('(1) H~ = H + 4 d_nu u where u = 1', sp.simplify(Ht-H-4*c[0]) == 0)
# (2)
m0 = .3; rho = np.geomspace(1, 1e7, 2000001); ds = np.sqrt(1-2*m0/rho); Q = 2-1/rho; f = Q/rho**2/ds; w = np.concatenate([np.cumsum(((f[1:]+f[:-1])/2*np.diff(rho))[::-1])[::-1], [0]])+Q[-1]/rho[-1]
g_ = True; last = None
for eta in (1., .1, .01, .001):
    U = (1+eta*w)/(1+eta*w[0]); F = U**2*rho; slope = ds+2*rho*(-eta*Q/rho**2)/(1+eta*w); i = np.searchsorted(rho, 1e5); mh = F[i]/2*(1-slope[i]**2); E = (m0+eta*8*np.pi/(2*np.pi))/(1+eta*w[0])**2; g_ &= abs(mh/E-1) < 2e-3; last = E
    print(f'       eta = {eta:g}: Hawking mass of X_eta at area radius 1e5: {mh:.6f}, formula (3.7): {E:.6f}')
rep('(2) E_eta = (E + eta c_w/2 pi)/(1+eta w)^2, and E_eta -> E', g_ and abs(last-m0) < 5e-3)
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
