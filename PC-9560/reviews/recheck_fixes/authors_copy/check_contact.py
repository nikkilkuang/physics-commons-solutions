"""Checks for Section 4 (contact theorem).
Part 1: second variation of  |W| - cos(gT) t - cos(gS) s  for unit normal speed equals
        2 pi chi - 1/2 int (R+|A|^2) + (1/sin gS) oint H_S - (1/sin gT) oint H_T ,   (H_S: normal into Y, H_T: normal out of Y)
        tested on catenoid annuli between surfaces of revolution (flat space, chi = 0) and on discs with boundary on one surface (chi = 1).
        (The curvature term is tested in curved metrics by the reviewer's scripts reviews/lower_b_checks_i/t1_..., t9_...)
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
from mpmath import iv
iv.dps=30
pi=iv.pi; sq=iv.sqrt
def req(name,lhs,rel,rhs):
    """certified comparison of two intervals"""
    global ok
    lhs,rhs=iv.mpf(lhs),iv.mpf(rhs)
    good={'<=':lhs.b<=rhs.a,'<':lhs.b<rhs.a,'>=':lhs.a>=rhs.b,'>':lhs.a>rhs.b}[rel]; ok&=bool(good)
    print(f'{name:92s} {float(lhs.mid):12.6g} {rel:2s} {float(rhs.mid):12.6g}  {"ok" if good else "FAIL"}')
q=lambda a,b=1: iv.mpf(a)/iv.mpf(b)
A0=q(1,10**9)                      # upper bound (h5) for A_0; all quantities below are monotone in A_0
eta1=q(1,800)
print('--- Step 3')
req('eta_1 = 24 sqrt(A_0) <= 1/800 for A_0 <= 1e-9',24*sq(A0),'<=',eta1)
req('(3a) s <= |T\'|/(1-2 eta_1) <= 2 A_0  (reserve: |T\'| <= 1.9 A_0)',q(19,10)/(1-2*eta1),'<=',2)
req('(3a) sin(gamma) >= sqrt3/2 if |cos(gamma)| <= 1/2: 1-1/4 = 3/4',1-q(1,4),'>=',q(3,4))
req('(3e) l_J < sqrt(s)/2 <= sqrt(2 A_0)/2 < 1/2, so (h2) on S_sigma applies',sq(2*A0)/2,'<',q(1,2))
req('(3e) 1/(12 pi) < 1/37',1/(12*pi),'<',q(1,37))
req('(3e) 1/(1+1/37+4 eta_1) >= 0.96',1/(1+q(1,37)+4*eta1),'>=',q(96,100))
req('(3e) 0.96 A_0 - o(1) >= 0.95 A_0 (reserve 0.01)',q(96,100)-q(1,100),'>=',q(95,100)-q(1,10**25))
req('(3f) 48 sqrt2 kappa^2 A_0 <= 0.85 with kappa^2 A_0 <= 1/80',48*sq(iv.mpf(2))/80,'<=',q(85,100))
req('(3f) Q/x <= 3 + 0.85 + 0.1 <= 4',3+q(85,100)+q(1,10),'<=',4)
req('(3f) tau = h/4: h tau x - 2 x tau^2 = (x/8) h^2, i.e. 1/4 - 2/16 >= 1/8',q(1,4)-q(2,16),'>=',q(1,8))
req('(3f) x >= sqrt(s)/2: x/4 >= sqrt(s)/8',q(1,2)/4,'>=',q(1,8))
req('(3g) (sqrt G\')\' = G\'\'/(2 sqrt G\') >= 1/16',q(1,8)/2,'>=',q(1,16))
req('(3g) (24-1)/16 > sqrt(0.95)',q(23,16),'>',sq(q(95,100)))
print('--- Step 4')
g07=1-(q(3,10)-4*eta1)*q(95,100)
req('(4a) g(0.7)/A_0 <= 1-(0.3-4 eta_1)*0.95 + 0.005 <= 0.725',g07+q(5,1000),'<=',q(725,1000))
req('(4a) 0.725/0.7 <= 1.036',q(725,1000)/q(7,10),'<=',q(1036,1000))
req('(4.10) 1 - 0.001 - 0.725 >= 0.274',1-q(1,1000)-q(725,1000),'>=',q(274,1000)-q(1,10**25))
req('(4b) sin(gamma) = sqrt(1-lambda^2) >= 0.044 for lambda <= 0.999',sq(1-q(999,1000)**2),'>=',q(44,1000))
req('(4b) 3 pi s <= 3 pi*1.036e-9 < 1/4 (some L_j > 1/2)',3*pi*q(1036,1000)*A0,'<',q(1,4))
req('(4b) sum |Delta_j| <= 1/(3 pi) < 1',1/(3*pi),'<',1)
req('(4b) |S_sigma| - 1 >= 10.9 > 10 > 1.036e-9 >= |D|',q(119,10)-1,'>',10)
qi=2*pi+15*sq(A0)/q(44,1000)+q(1,160)
req('(4c) q_i <= 2 pi + 15 sqrt(A_0)/0.044 + 1/160 + 0.05 <= 2 pi + 0.11',qi+q(5,100),'<=',2*pi+q(11,100))
req('(4c) 25 >= 6 pi',25,'>=',6*pi)
req('(4c) 6 pi A_0 >= 3 pi s with s <= 1.036 A_0',6*pi,'>=',3*pi*q(1036,1000))
req('(4.12) 3 pi/(2 pi+0.11) >= 1.47',3*pi/(2*pi+q(11,100)),'>=',q(147,100))
req('(4d) exponent 1.47/2 = 0.735',q(147,200),'>=',q(735,1000)-q(1,10**25))
req('(4d) 1.7/(1+lambda) <= 1 for lambda >= 0.7',q(17,10)/(1+q(7,10)),'<=',1+q(1,10**25))
up=q(1036,1000)*(q(3,10)/q(1735,1000)+q(1,1000))
req('(4d) 1.036 (0.3/1.735+0.001) <= 0.181',up,'<=',q(181,1000))
req('(4d) contradiction with (4.10): 0.181 < 0.274',q(181,1000),'<',q(274,1000))
print('--- Section 4.4')
req('c_eps^2 C_eps = 1/80 = bound for kappa^2 A_0',q(1,80),'<=',q(1,80)+q(1,10**25))
Amax=2*pi-sq(4*pi**2-1)            # smaller root of A(4 pi - A) = 1
req('smaller area A for l <= 1 on the unit sphere: A <= 2 pi - sqrt(4 pi^2-1) <= 0.1',Amax,'<=',q(1,10))
req('l^2/(4 pi-0.2) < l^2/(3.5 pi): 4 pi - 0.2 > 3.5 pi (reserve O(r^2))',4*pi-q(2,10),'>',q(35,10)*pi)
req('|S| = 4 pi + O(r^2) >= 12',4*pi,'>',12)
from scipy.integrate import quad as q2
print('   numerical value of int_0.7^1 w^0.735:',q2(lambda l:((1-l)*1.7/((1+l)*0.3))**0.735,0.7,1)[0],' bound used:',0.3/1.735+0.001)
print('ALL PASS' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)
