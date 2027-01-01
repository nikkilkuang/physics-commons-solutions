"""Checks for Section 4 (contact theorem).
Part 1: second variation of  |W| - cos(gT) t - cos(gS) s  for unit normal speed equals
        2 pi chi - 1/2 int (R+|A|^2) + (1/sin gS) oint H_S - (1/sin gT) oint H_T ,   (H_S: normal into Y, H_T: normal out of Y)
        tested on catenoid annuli between surfaces of revolution (flat space, chi = 0) and on discs with boundary on one surface (chi = 1).
        (Curved metrics and non-constant test functions: check_second_variation.py; the cut-off lemma: check_cutoff.py.)
Part 2: the numerical constants of Steps 3 and 4 of Proposition 4.4 and of Section 4.4, in interval arithmetic (mpmath.iv).
"""
import numpy as np, sys
from scipy.integrate import quad
from scipy.optimize import brentq
ok=True
def rep(name,a,b,tol):
    global ok
    good=abs(a-b)<=tol*max(1,abs(b)); ok&=good
    print(f'{name:58s} {a:14.8f} {b:14.8f}  {"ok" if good else "FAIL"}')
# ---------- Part 1a: annulus = catenoid  rho = c cosh((z-z0)/c), S: rho-independent? use spheres and planes
def annulus(c,z0,S,T,label):
    """S,T: dicts with level function f(rho,z), gradient, mean curvature w.r.t. grad f/|grad f|, area-between function.
       Y = {fS > 0 > fT}; Omega = part of Y inside the catenoid (towards the axis)."""
    X=lambda u,e:( c*np.cosh((u-z0)/c)+e/np.cosh((u-z0)/c), u-e*np.tanh((u-z0)/c) )   # point + e*N, N = outward (away from the axis)
    def ends(e):
        g=lambda L:(lambda u:L['f'](*X(u,e)))
        return brentq(g(S),*S['br'],xtol=1e-14,rtol=8.9e-16),brentq(g(T),*T['br'],xtol=1e-14,rtol=8.9e-16)
    def area(e,a,b):
        def dA(u):
            h=1e-6
            r,_=X(u,e); C=np.cosh((u-z0)/c); t=np.tanh((u-z0)/c)
            dr=np.sinh((u-z0)/c)-e*t/(c*C); dz=1-e/(c*C*C)
            return 2*np.pi*r*np.hypot(dr,dz)
        return quad(dA,a,b,epsabs=1e-13,epsrel=1e-13,limit=200)[0]
    a0,b0=ends(0)
    def angle(L,u,sgn):   # contact angle between W and the boundary: cos g = <conormal of W, outward (from Omega) conormal of D>
        C=np.cosh((u-z0)/c); tang=np.array([np.tanh((u-z0)/c),1/C]); m=sgn*tang     # outward conormal of W (rho,z comps)
        r,z=X(u,0); n=np.array(L['g'](r,z)); n/=np.hypot(*n)
        nb=np.array([n[1],-n[0]]);  nb=nb if nb@np.array([1/C,-np.tanh((u-z0)/c)])>0 else -nb   # tangent to boundary, pointing out of Omega
        return m@nb, abs(m@n)
    cS,sS=angle(S,a0,-1); cT,sT=angle(T,b0,+1)
    def F(e):
        a,b=ends(e)
        return area(e,a,b)-cS*S['area'](*X(a,e))-cT*T['area'](*X(b,e))
    h=2e-3
    F0,Fp,Fm,Fp2,Fm2=F(0),F(h),F(-h),F(2*h),F(-2*h)
    d1=(8*(Fp-Fm)-(Fp2-Fm2))/(12*h); d2=(-Fp2+16*Fp-30*F0+16*Fm-Fm2)/(12*h*h)
    A2=quad(lambda u:2*np.pi*c*np.cosh((u-z0)/c)**2*2/(c**2*np.cosh((u-z0)/c)**4),a0,b0)[0]
    rS,zS=X(a0,0); rT,zT=X(b0,0)
    Q=-0.5*A2+2*np.pi*rS*S['H'](rS,zS)/sS-2*np.pi*rT*T['H'](rT,zT)/sT
    rep(label+': first variation',d1,0,1e-6); rep(label+': second variation, formula',d2,Q,1e-5)
def sphere(R,z1,br,part):    # f = |x - z1|^2/(2R) - R/2, gradient outward; H w.r.t. outward normal = 2/R ; area of the cap containing the axis point z1+part*R
    return dict(f=lambda r,z:(r*r+(z-z1)**2)/(2*R)-R/2,g=lambda r,z:(r/R,(z-z1)/R),H=lambda r,z:2/R,br=br,area=lambda r,z:2*np.pi*R*(R-part*(z-z1)))
def plane(h,sg,br):          # f = sg*(z-h)
    return dict(f=lambda r,z:sg*(z-h),g=lambda r,z:(0.0,sg),H=lambda r,z:0.0,br=br,area=lambda r,z:np.pi*r*r)
annulus(0.7,0.4,plane(0.0,1,(-0.3,0.3)),plane(1.0,1,(0.6,1.4)),'planes z=0,1')
annulus(0.4,0.9,sphere(1.0,0.0,(0.8,1.0),+1),sphere(4.0,-2.0,(1.3,1.9),+1),'S unit sphere (outside), T sphere radius 4')
annulus(0.5,1.1,sphere(2.0,-1.0,(0.4,0.99),+1),plane(1.6,1,(1.3,1.9)),'S sphere radius 2, T plane')
# T concave seen from Y: T = part of a sphere centred above; grad must point out of Y (towards the centre), H_T w.r.t. that normal = -2/R
def sphere_in(R,z1,br):
    return dict(f=lambda r,z:R/2-(r*r+(z-z1)**2)/(2*R),g=lambda r,z:(-r/R,-(z-z1)/R),H=lambda r,z:-2/R,br=br,area=lambda r,z:2*np.pi*R*(R+(z-z1)))
annulus(0.6,1.2,sphere(2.0,-1.0,(0.3,0.99),+1),sphere_in(3.0,4.6,(1.4,2.1)),'S sphere radius 2, T concave sphere radius 3')
# ---------- Part 1b: chi = 1: flat disc z = h cutting the exterior region of a surface: E = below; use disc outside a paraboloid-like bowl: unit sphere from inside
for hh in (0.3,-0.55):
    F=lambda e:np.pi*(1-(hh+e)**2)+hh*(-1)*2*np.pi*(1-(hh+e))          # |disc| + beta*(cap above), beta = -h
    e=1e-3; d2=(F(e)-2*F(0)+F(-e))/e**2
    rep(f'disc in the unit ball, h={hh}: 2 pi + oint H_S/sin, H_S=-2',d2,2*np.pi-2*2*np.pi*np.sqrt(1-hh*hh)/np.sqrt(1-hh*hh),1e-5)
# ---------- Part 2: all numerical constants of Steps 3 and 4 of Proposition 4.4 and of Section 4.4, in interval arithmetic (mpmath.iv)
# "o(1)" terms of the text (sigma -> 0) are given an explicit reserve, stated in each line.
# th = theta >= 1 is the constant of (h4):  kappa_*^2 A_0 <= th,  A_0 <= 1e-7 exp(-80 th^2).  How the dependence on th is treated:
#   * most lines are homogeneous (both sides are multiples of the same power of th) or monotone in th, so th = 1 is the worst case (stated in the line);
#   * the lines marked [all th] are certified on a subdivision of v = 1/th in (0,1], or by convexity in v (end points v = 0, 1).
from mpmath import iv
iv.dps=30
pi=iv.pi; sq=iv.sqrt; ex=iv.exp
def req(name,lhs,rel,rhs):
    """certified comparison of two intervals"""
    global ok
    lhs,rhs=iv.mpf(lhs),iv.mpf(rhs)
    good={'<=':lhs.b<=rhs.a,'<':lhs.b<rhs.a,'>=':lhs.a>=rhs.b,'>':lhs.a>rhs.b}[rel]; ok&=bool(good)
    print(f'{name:112s} {float(lhs.mid):12.6g} {rel:2s} {float(rhs.mid):12.6g}  {"ok" if good else "FAIL"}')
q=lambda a,b=1: iv.mpf(a)/iv.mpf(b)
A1=ex(-80)/10**7                   # upper bound (h4) for A_0 at th = 1 (the bound decreases in th)
eta1=q(1,800)                      # eta_1 = eta1/th
y1=sq(q(1003,1000))                # y_* = y1 sqrt(A_0)
print('--- Step 3')
req('eta_0 < eta_1:  0.7 sqrt(A_0) th^(-3/2) < 1/(800 th)  (worst case th = 1)',q(7,10)*sq(A1),'<',eta1)
req('(3a) s <= |T\'|/(1-2 eta_1) <= 1.003 A_0  (reserve: |T\'| <= 1.0004 A_0; th = 1)',q(10004,10000)/(1-2*eta1),'<=',q(1003,1000))
req('(3a) sin(gamma) >= sqrt3/2 if |cos(gamma)| <= 1/2: 1-1/4 = 3/4',1-q(1,4),'>=',q(3,4))
req('(L) 3 pi^2/4 < 7.41 < 8',3*pi**2/4,'<',q(741,100))
req('(3f) tau = h x/B:  h tau x - B tau^2/2 = h^2 x^2/(2 B): 1 - 1/2 >= 1/2',1-q(1,2),'>=',q(1,2))
req('(3g) 1.01*2 <= 2.02',2*q(101,100),'<=',q(202,100)+q(1,10**25))
req('(3f) <Z_0,n> >= sqrt3/2 - 1/5 >= 1/2',sq(3)/2-q(1,5),'>=',q(1,2))
# antiderivatives used in (3g) and (4g), with computer algebra:
#   d/deta [ (1/c) log(a + c eta) ] = 1/(a + c eta);   w(lam) = (1.7/0.3)(1-lam)/(1+lam):  -(p/th)' of log w^p  is  2p/(1-lam^2);
#   int_{0.7}^1 ((1-lam)/0.3)^p dlam = 0.3/(1+p)
import sympy as sp
_a,_c,_e,_p=sp.symbols('a c eta p',positive=True); _l=sp.symbols('lam',positive=True)
_w=sp.Rational(17,3)*(1-_l)/(1+_l)
_t=[sp.simplify(sp.diff(sp.log(_a+_c*_e)/_c,_e)-1/(_a+_c*_e)),sp.simplify(sp.diff(_p*sp.log(_w),_l)+2*_p/(1-_l**2)),sp.simplify(_w.subs(_l,sp.Rational(7,10))-1),
    sp.simplify(sp.integrate(sp.Symbol('x',positive=True)**_p,(sp.Symbol('x',positive=True),0,1))*sp.Rational(3,10)-sp.Rational(3,10)/(1+_p))]
_g=all(x==0 for x in _t); ok&=_g; print('(3g), (4g) antiderivatives, w(0.7) = 1, int of ((1-lam)/0.3)^p over (0.7,1) = 0.3/(1+p):',_t,'ok' if _g else 'FAIL')
den=3*q(1,4)+y1*q(7,10)            # (3 eps_1 + (th/A_0) y_* eta_0) sqrt(th)
num=y1/800                         # (th/A_0) y_* eta_1 sqrt(A_0)
req('(3g) (th/A_0) y_* eta_1 / (3 eps_1 + (th/A_0) y_* eta_0) >= sqrt(th)/(1200 sqrt(A_0))',num/den,'>=',q(1,1200))
req('(3g) 1200 sqrt(1e-7) <= 1/2, so L >= log(2 sqrt(th) e^(40 th^2)) >= 40 th^2',1200*sq(q(1,10**7)),'<=',q(1,2))
req('(3g) (eps_1^2 A_0/(2.02 th y_*)) L >= (40/(16*2.02)) A_0/y_* > y_*:  40/32.32 > 1.003',q(40)/(16*q(202,100)),'>',q(1003,1000))
print('--- Step 4  (beta_1 = eps_1^2/(3 pi) = 1/(48 pi th))')
req('(4a) l_J < eps_1 sqrt(s) <= sqrt(1.003 A_0)/4 < 1/2, so (h2) on S_sigma applies (th = 1)',y1*sq(A1)/4,'<',q(1,2))
b1=1/(48*pi)                       # beta_1 th
req('(4a) beta_1 th = eps_1^2 th/(3 pi) with eps_1^2 th = 1/16 equals 1/(48 pi)',abs(q(1,16)/(3*pi)-b1),'<=',q(1,10**25))
req('(4a) beta_1 th = 1/(48 pi) <= 0.00664',b1,'<=',q(664,100000))
req('(4.11) g(lam,mu)/s <= 2 eta_1 + lam (1+beta_1) + (reserve 5e-5/th) <= lam + 0.0092/th',2*eta1+q(664,100000)+q(5,100000),'<=',q(92,10000))
req('(4.11) P_11/s >= 1 - 4 eta_1 - beta_1 - (reserve 5e-5/th) >= 1 - 0.0117/th',4*eta1+q(664,100000)+q(5,100000),'<=',q(117,10000))
req('(4d) 3 pi*1.5 A_0 < 1/4 (a curve longer than 1/2; th = 1)',3*pi*q(3,2)*A1,'<',q(1,4))
req('(4d) sum |Delta_j| <= 1/(3 pi) < 1',1/(3*pi),'<',1)
req('(4d) |S_sigma| - 1 >= 10.9 > 10 > |D_k|',q(119,10)-1,'>',10)
req('(4f) s^- <= g/mu <= 1.0092 s/0.98 <= 1.03 s (th = 1)',q(10092,10000)/q(98,100),'<=',q(103,100))
req('(4f) int int -g_mumu <= 0.3*1.03 s < (0.01/th)*(31 th s)',q(3,10)*q(103,100),'<',q(1,100)*31)
req('(4f) mu_1 = 1 - 0.02/th >= 0.98 (th = 1)',1-q(2,100),'>=',q(98,100)-q(1,10**25))
Mc=q(310000)
req('(4f) |I_0| <= 31 th/(3.1e5 th^3) <= 1e-4/th^2',31/Mc,'<=',q(1,10**4)+q(1,10**25))
req('(4f) y_i^2/q_i <= 9*3.1e5 th^3*1.003 A_0 <= 1e-30 (th^3 e^(-80 th^2) decreases for th >= 1: 3 < 160)',9*Mc*q(1003,1000)*A1,'<=',q(1,10**30))
req('(4f) monotonicity of th^3 e^(-80 th^2): 3 - 160 th^2 < 0 at th = 1',q(3)-160,'<',0)
req('(4f) (kappa_*^2+o(1))|Sigma_i|/2 <= 1.0092*1.003 th/2 + (reserve 5e-4 th) <= 0.507 th',q(10092,10000)*q(1003,1000)/2+q(5,10**4),'<=',q(507,1000))
req('(4f) q_i <= 6.8 th + 3.01 u_i:  (2 pi + 0.507 th + 3 u + 1e-15)/(1-1e-15), constant term, worst case th = 1',(2*pi+q(507,1000)+q(1,10**15))/(1-q(1,10**15)),'<=',q(6791,1000))
req('(4f)                                      coefficient of u',3/(1-q(1,10**15)),'<=',q(301,100))
req('(4f) 1-lam^2 >= (0.01/th)(2-0.01/th) >= 0.0199/th for lam <= 1-0.01/th',q(1,100)*(2-q(1,100)),'>=',q(199,10000)-q(1,10**25))
req('(4f) 3.01*5 sqrt(A_0) sqrt(th/0.0199) <= 0.009 th  (worst case th = 1)',q(301,100)*5*sq(A1)/sq(q(199,10000)),'<=',q(9,1000))
req('(4f) so q_i <= 6.8 th if all l_i^+ <= 5 sqrt(A_0): 6.791 + 0.009 <= 6.8',q(6791,1000)+q(9,1000),'<=',q(68,10)+q(1,10**25))
req('(4f) s^+ <= g/lam <= (1+0.0092/0.7)*1.003 A_0 <= 1.5 A_0 (th = 1)',(1+q(92,7000))*q(1003,1000),'<=',q(3,2))
req('(*) 3 pi/6.8 >= 1.385',3*pi/q(68,10),'>=',q(1385,1000))
req('(*) 25 >= 3 pi*1.5',25,'>=',3*pi*q(3,2))
req('(4g) s^+ <= (1+0.0092/(0.7 th)) s <= (1+0.0132/th) s',q(92,7000),'<=',q(132,10000))
req('(4g) cost of I_0: (1.385/th)(1e-4/th^2)(th/0.0199) <= 0.007/th^2 <= 0.007/th',q(1385,1000)/10**4/q(199,10000),'<=',q(7,1000))
req('(4g) 1.7/(1+lam) <= 1 for lam >= 0.7',q(17,10)/(1+q(7,10)),'<=',1+q(1,10**25))
p=q(1385,2000)                     # exponent p/th
req('(4g) [all th] (1+0.0132 v)e^(0.007 v) is convex in v = 1/th, = 1 at v = 0; at v = 1: <= 1.0204',(1+q(132,10000))*ex(q(7,1000)),'<=',q(10204,10000))
req('(4g) [all th] 0.3/(1+0.6925 v) is convex in v, = 0.3 at v = 0; at v = 1: <= 0.3 - 0.1227',q(3,10)/(1+p),'<=',q(3,10)-q(1227,10000))
req('(4g) (1+0.0204 v)(0.3-0.1127 v) <= 0.3 - 0.106 v:  0.3*0.0204 - 0.1127 <= -0.106',q(3,10)*q(204,10000)-q(1127,10000),'<=',-q(106,1000))
req('(4g) (1-lam)s^+ <= 1.02(1-lam)s:  1.0132 <= 1.02',q(10132,10000),'<=',q(102,100))
req('(4g) (1-mu)s^- <= (0.02/th)*1.03 s <= 0.0206 s/th',q(2,100)*q(103,100),'<=',q(206,10000)+q(1,10**25))
req('(4g) 0.0117 + 0.0206 + 0.0092 <= 0.0415',q(117,10000)+q(206,10000)+q(92,10000),'<=',q(415,10000)+q(1,10**25))
req('(4g) contradiction for every th >= 1: 0.3 - 0.106/th < 0.3 - 0.0415/th',q(415,10000),'<',q(106,1000))
# the same inequality without the linear bounds, on a subdivision of (0,1]: D(v)/v > 0, where D(v) = 0.3-0.0415 v - (1+0.0132 v)e^(0.007 v)[0.3/(1+p v)+0.01 v]
nb=400; good=True; mn=None
for k in range(nb):
    v=iv.mpf([iv.mpf(k)/nb,iv.mpf(k+1)/nb]); v=iv.mpf([v.a if k else 0,v.b])
    # exact splitting: (1+0.0132 v)e^(0.007 v) = 1 + v*E, E in [0.0202, 0.0204]  (E = difference quotient of a convex function; its value at 0 is 0.0202)
    E=iv.mpf([q(202,10000).a,q(204,10000).b])
    Dv=-q(415,10000)+q(3,10)*p/(1+p*v)-q(1,100)-E*(q(3,10)/(1+p*v)+q(1,100)*v)
    good&=bool(Dv.a>0); mn=float(Dv.a) if mn is None else min(mn,float(Dv.a))
ok&=good; print(f'(4g) [all th] direct check of the final inequality on {nb} intervals of v = 1/th: min of D(v)/v >= {mn:.4f}   {"ok" if good else "FAIL"}')
print('--- Section 4.4')
req('kappa_*^2 A_0 <= (1+16) c^2 C_eps (kappa = c r^-2, rho_0 = r^2/c)',q(1)+16,'<=',17)
Amax=2*pi-sq(4*pi**2-1)            # smaller root of A(4 pi - A) = 1
req('smaller area A for l <= 1 on the unit sphere: A <= 2 pi - sqrt(4 pi^2-1) <= 0.1',Amax,'<=',q(1,10))
req('l^2/(4 pi-0.2) < l^2/(3.5 pi): 4 pi - 0.2 > 3.5 pi (reserve O(r^2))',4*pi-q(2,10),'>',q(35,10)*pi)
req('|S| = 4 pi + O(r^2) >= 12',4*pi,'>',12)
# ---------- Part 3: the differential inequality of Step 3 integrated numerically (floating point): the extremal solution reaches y_* before eta_1
from scipy.integrate import quad as q2
for th in (1.0,1.5,2.0):
    lA=-7*np.log(10)-80*th**2; sA=np.exp(lA/2)                      # sqrt(A_0) at the upper bound of (h4)
    e1=1/(4*np.sqrt(th)); c1=1.003
    # variables: Y = y/sqrt(A_0), t = log(eta);  dY/dt = e1^2 eta/(2.02 (3 e1 sqrt(A_0) + th Y eta))   (worst case kappa_*^2 A_0 = th)
    from scipy.integrate import solve_ivp
    f=lambda t,Y:[e1**2*np.exp(t)/(2.02*(3*e1*sA+th*Y[0]*np.exp(t)))]
    t0=np.log(0.7*sA*th**-1.5); t1=np.log(1/(800*th))
    sol=solve_ivp(f,(t0,t1),[0.0],rtol=1e-10,atol=1e-12)
    good=sol.y[0,-1]**2>c1; ok&=bool(good)
    print(f'Step 3, extremal growth, theta={th}: s(eta_1)/A_0 = {sol.y[0,-1]**2:.4f} > 1.003   {"ok" if good else "FAIL"}')
print('ALL PASS' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)
