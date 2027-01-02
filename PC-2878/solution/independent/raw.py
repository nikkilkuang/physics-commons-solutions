# Reference values straight from the Hamiltonian (1.1): numerical differentiation with 40 digits, no formula of sections 3,5,6 is used.
import random, sys
from mpmath import mp, mpf, mpc, sqrt, exp, cos, sin, pi, arg, findroot, im, re, conj, cbrt
mp.dps=40
H=mpf(10)**(-13)
class Par:
    def __init__(s,kap,p):
        s.kap=mpf(kap); s.p=mpf(p); s.k=1/s.p; s.c=1-s.kap**3; s.G=s.k**2/4-4/s.k; s.beta=2/s.k**2; s.delta=24/s.k**6; s.om=s.k/4*(1-s.delta)
def h(P,Z):
    R=abs(Z)**2; ph=2*arg(Z); r=P.kap*R
    if P.kap<mpf(10)**(-8): return -(P.c*0+1)*R**2*(3*cos(ph)**2-1)/2 + P.kap*R**3*(5*cos(ph)**3-3*cos(ph))/2
    return (1-r*cos(ph)-1/sqrt(1+2*r*cos(ph)+r*r))/P.kap**2
def K(P,Z,w):
    R=abs(Z)**2
    return abs(w)**2/2+2*P.G*R-4-2*R*im(conj(Z)*w)+4*P.c*R*h(P,Z)
def field(P,Z,w):    # X Z=1/4 d_w K, X w=-1/4 d_Z K
    d=lambda f: (f(H)-f(-H))/(2*H)
    Kw=mpc(d(lambda e:K(P,Z,w+e)),d(lambda e:K(P,Z,w+1j*e))); Kz=mpc(d(lambda e:K(P,Z+e,w)),d(lambda e:K(P,Z+1j*e,w)))
    return Kw/4,-Kz/4
def along(f,Z,w,XZ,Xw): return (f(Z+H*XZ,w+H*Xw)-f(Z-H*XZ,w-H*Xw))/(2*H)
def lam(Z,w,XZ,Xw): return (re(w*conj(XZ))-re(Z*conj(Xw)))/2
def point(P,th,u,rho0=None):   # point of the level with arg Z=th, w/Z+ik=u
    uh=u/P.k; r0=rho0 or 4/(1-uh.imag+abs(uh)**2/2)
    f=lambda rho: K(P,sqrt(rho)/P.k*exp(1j*th),sqrt(rho)/P.k*exp(1j*th)*(u-1j*P.k))
    rho=findroot(f,(r0,r0*mpf('1.001')),tol=1e-60,maxsteps=100); Z=sqrt(rho)/P.k*exp(1j*th); return Z,Z*(u-1j*P.k),rho
def ufun(P): return lambda Z,w: w/Z+1j*P.k
def outerF(P,Z,w):
    XZ,Xw=field(P,Z,w); L=lam(Z,w,XZ,Xw); XS=along(lambda a,b: re(conj(a)*b),Z,w,XZ,Xw)
    W=w+1j*P.k*Z; XA=im((Xw+1j*P.k*XZ)/W); G=XA-P.beta*XS; F=P.om*L-G
    u=ufun(P)(Z,w); Xu=along(ufun(P),Z,w,XZ,Xw)
    return F/(8*P.p**2),4*G/P.k,re(Xu/u)/P.k,L,XS,XA
def innerF(P,s,b,t,chi):
    th=-s; uB=P.k*P.p**3*b; ZB,wB,rB=point(P,th,uB); XZ,Xw=field(P,ZB,wB); Xu=along(ufun(P),ZB,wB,XZ,Xw); Xs=-along(lambda a,q: arg(a/ZB),ZB,wB,XZ,Xw); duB=Xu/Xs
    u=uB+P.k*t*exp(1j*chi); Z,w,rho=point(P,th,u); XZ,Xw=field(P,Z,w); L=lam(Z,w,XZ,Xw); XS=along(lambda a,q: re(conj(a)*q),Z,w,XZ,Xw)
    Wg=lambda a,q: a*(q/a+1j*P.k-(uB+duB*(-arg(a/Z))))
    XA=im(along(Wg,Z,w,XZ,Xw)/Wg(Z,w)); G=XA-P.beta*XS; F=P.om*L-G
    fw,gw,rx,_,_,_=outerF(P,Z,w); return fw,gw,F/(8*P.p**2),4*G/P.k,rx,duB/(P.k*P.p**3),rho
if __name__=='__main__':
    # (1.1) from the physical Hamiltonian: mass mu at 0, mass c at -1, rotating frame about the centre of mass, momentum shifted by i c
    random.seed(3); m=0
    for _ in range(200):
        mu=mpf(random.uniform(.001,.999)); c=1-mu; C=mpf(random.uniform(2,9)); z=mpc(random.uniform(-.8,.8),random.uniform(-.8,.8)); w=mpc(random.uniform(-2,2),random.uniform(-2,2))
        q=z*z; PP=w/(2*conj(z)); pp=PP+1j*c; x=q+c       # x: position relative to the centre of mass
        Hph=abs(pp)**2/2-im(conj(x)*pp)-mu/abs(q)-c/abs(1+q)
        kap=cbrt(mu); P=Par.__new__(Par); P.kap=kap;P.c=c;P.G=(C-c*c-2*c)/kap**2
        m=max(m,abs(4*abs(z)**2*(Hph+C/2)/kap**3-K(P,z/sqrt(kap),w/kap**mpf(1.5)))/(1+abs(Hph)*4*abs(z)**2/kap**3))
    print('max rel. difference of (1.1) and 4|z|^2(H+C/2)/kappa^3 at 200 random points:',mp.nstr(m,3))
