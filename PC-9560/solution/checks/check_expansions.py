#!/usr/bin/env python3
"""CAS check of the small-geodesic-sphere expansions of the four spacetime Bartnik data
(gamma, H, P=tr_S K, omega=K(nu,.)) and of the energy/momentum flux identities.

Everything is symbolic: Ric(p), nabla Ric(p), K(p), nabla K(p) are free symbols (nabla Ric is
constrained by the contracted Bianchi identity).  Riemann normal coordinates at p.
Run:  python3 check_expansions.py        (about 20-40 s)
"""
import sympy as sp, itertools, sys
x = sp.symbols('x1:4'); r = sp.symbols('r', positive=True)
I3 = range(3); d = lambda i,j: 1 if i==j else 0
ok = True
def check(name, expr):
    global ok
    z = sp.expand(expr)
    good = (z == 0)
    ok = ok and good
    print(('PASS ' if good else 'FAIL ')+name)
    return good
def sym(name):
    return {(i,j): sp.Symbol(f'{name}{min(i,j)+1}{max(i,j)+1}') for i in I3 for j in I3}
Ric = sym('Q'); K0 = sym('k')
DRic = {(m,i,j): sp.Symbol(f'D{m+1}Q{min(i,j)+1}{max(i,j)+1}') for m in I3 for i in I3 for j in I3}
DK   = {(m,i,j): sp.Symbol(f'D{m+1}k{min(i,j)+1}{max(i,j)+1}') for m in I3 for i in I3 for j in I3}
# contracted Bianchi: sum_i D_i Ric_ij = 1/2 D_j R ; solve for D_a Q_ab with a != b fixed
eqs = [sum(DRic[i,i,j] for i in I3) - sp.Rational(1,2)*sum(DRic[j,i,i] for i in I3) for j in I3]
sol = sp.solve(eqs, [DRic[1,1,0], DRic[2,2,1], DRic[0,0,2]], dict=True)[0]
DRic = {k: v.subs(sol) for k,v in DRic.items()}
def riem3(Rc):
    R = sum(Rc[i,i] for i in I3)
    # R_ijkl = g_ik P_jl + g_jl P_ik - g_il P_jk - g_jk P_il,  P = Ric - R/4 g ; R_ikik>0 on spheres
    P = {(i,j): Rc[i,j]-sp.Rational(1,4)*R*d(i,j) for i in I3 for j in I3}
    return {(i,j,k,l): d(i,k)*P[j,l]+d(j,l)*P[i,k]-d(i,l)*P[j,k]-d(j,k)*P[i,l]
            for i in I3 for j in I3 for k in I3 for l in I3}
Rm = riem3(Ric)
DRm = [riem3({(i,j): DRic[m,i,j] for i in I3 for j in I3}) for m in I3]
# contraction sanity
for i,j in [(0,0),(0,1),(1,2),(2,2)]:
    check(f'Ricci contraction {i+1}{j+1}', sum(Rm[k,i,k,j] for k in I3)-Ric[i,j])
# metric in normal coordinates up to O(|x|^4)
g2 = sp.Matrix(3,3,lambda i,j: -sp.Rational(1,3)*sum(Rm[i,k,j,l]*x[k]*x[l] for k in I3 for l in I3))
g3 = sp.Matrix(3,3,lambda i,j: -sp.Rational(1,6)*sum(DRm[m][i,k,j,l]*x[k]*x[l]*x[m] for k in I3 for l in I3 for m in I3))
g2 = g2.applyfunc(sp.expand); g3 = g3.applyfunc(sp.expand)
X = sp.Matrix(x)
# Gauss lemma: g(x,.) = delta(x,.)
for i in I3:
    check(f'Gauss lemma row {i+1}', (g2*X)[i]); check(f'Gauss lemma (3rd order) row {i+1}', (g3*X)[i])
R0 = sum(Ric[i,i] for i in I3)
Rlin = lambda h: sum(sp.diff(h[i,j],x[i],x[j]) for i in I3 for j in I3) - sum(sp.diff(h[j,j],x[i],2) for i in I3 for j in I3)
check('scalar curvature at p from normal-coordinate metric', Rlin(g2)-R0)
# nabla_m R at p: linear term of the scalar curvature
gradR = [sum(DRic[m,i,i] for i in I3) for m in I3]
check('gradient of scalar curvature at p', Rlin(g3) - sum(gradR[m]*x[m] for m in I3))
# mean curvature H = 2/r + n^i d_i log sqrt(det g);   log sqrt det g = tr(g2)/2 + tr(g3)/2 + O(4)
Ricxx = sum(Ric[i,j]*x[i]*x[j] for i in I3 for j in I3)
DRicxxx = sum(DRic[m,i,j]*x[m]*x[i]*x[j] for m in I3 for i in I3 for j in I3)
check('log sqrt det g, order 2', sp.trace(g2)/2 + Ricxx/6)
check('log sqrt det g, order 3', sp.trace(g3)/2 + DRicxxx/12)
rad = lambda f: sp.expand(sum(x[i]*sp.diff(f,x[i]) for i in I3))   # r d_r
# r*(H-2/r) = r d_r log sqrt det g : order 2 -> -Ric(x,x)/3, order 3 -> -(1/4) D_x Ric(x,x)
check('H: order r coefficient -1/3 Ric(n,n)', rad(sp.trace(g2)/2) + Ricxx/3)
check('H: order r^2 coefficient -1/4 (nabla_n Ric)(n,n)', rad(sp.trace(g3)/2) + DRicxxx/4)
# --- spherical integrals of homogeneous polynomials: int_{S^2} x^a = 0 or 2 prod Gamma((a_i+1)/2)/Gamma(sum(a_i+1)/2)
def sphint(p):
    p = sp.Poly(sp.expand(p), *x); s = 0
    for mon, c in p.terms():
        if all(m%2==0 for m in mon):
            s += c*2*sp.gamma(sp.Rational(mon[0]+1,2))*sp.gamma(sp.Rational(mon[1]+1,2))*sp.gamma(sp.Rational(mon[2]+1,2))/sp.gamma(sp.Rational(sum(mon)+3,2))
    return sp.simplify(s)
trK0 = sum(K0[i,i] for i in I3)
K1 = sp.Matrix(3,3,lambda i,j: sum(DK[m,i,j]*x[m] for m in I3))       # linear part of K (covariant derivative at p)
K0m = sp.Matrix(3,3,lambda i,j: K0[i,j])
# momentum flux: pi(nu,e_i) = -P n_i + omega_i, with pi = K - tr K g
pi1 = K1 - sp.trace(K1)*sp.eye(3); pi0 = K0m - trK0*sp.eye(3)
J8 = [sum(DK[j,i,j] for j in I3) - sum(DK[i,j,j] for j in I3) for i in I3]   # 8 pi J_i
for i in I3:
    # P, omega at leading orders (projected): P = tr K - K(n,n), omega_i = K(n,e_i) - K(n,n) n_i
    for nm, KK in (('K0',K0m),('K1',K1)):
        # homogeneous version (multiply by |x|^2=1)
        n2 = sum(t**2 for t in x)
        P = sp.trace(KK)*n2 - (X.T*KK*X)[0]
        om = (KK*X)[i]*n2 - (X.T*KK*X)[0]*x[i]
        check(f'pi(nu,e_{i+1}) = -P n + omega ({nm})', (-P*x[i] + om) - n2*((KK - sp.trace(KK)*sp.eye(3))*X)[i])
    check(f'momentum flux: order r^2 term vanishes, e_{i+1}', sphint((pi0*X)[i]))
    check(f'momentum flux: order r^3 term = (4 pi/3) 8 pi J_{i+1}', sphint((pi1*X)[i]) - sp.Rational(4,3)*sp.pi*J8[i])
# energy flux after gauge removal: reference slice t = K0(x,x)/2 of Minkowski
dt = K0m*X
gref2 = -(dt*dt.T)
check('Minkowski graph: R(g_ref)(p) = |K0|^2 - (tr K0)^2', Rlin(gref2) - (sum(K0[i,j]**2 for i in I3 for j in I3) - trK0**2))
mu16 = R0 + trK0**2 - sum(K0[i,j]**2 for i in I3 for j in I3)
h = g2 - gref2
flux = sum((sp.diff(h[i,j],x[j]) - sp.diff(h[j,j],x[i]))*x[i] for i in I3 for j in I3)
check('energy flux of g - g_ref = (4 pi/3) 16 pi mu(p)', sphint(flux) - sp.Rational(4,3)*sp.pi*mu16)
# time-symmetric calibration: Wiygul: m_B = R r^3/12 = (4 pi/3) r^3 mu, mu=R/(16 pi)
check('time-symmetric calibration R/12 = (4 pi/3) R/(16 pi)', R0/12 - sp.Rational(4,3)*sp.pi*R0/(16*sp.pi))
# volume and Hawking-type check: area of S_r
check('area: int tr(gamma-correction)/2 = -(4 pi/18) R', sphint(sp.trace(g2)/2) + sp.Rational(4,18)*sp.pi*R0)
print('ALL PASS' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
