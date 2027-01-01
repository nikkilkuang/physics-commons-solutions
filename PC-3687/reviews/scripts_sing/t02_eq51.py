"""(5.1) against the defining series (2.1); and the size of eta in (5.2)/(5.3)"""
import mpmath as mp, time
from core import *
ctx.prec=800
mp.mp.dps=30
def toacb(z): return acb(arb(str(mp.re(z))),arb(str(mp.im(z)))) if not isinstance(z,(int,float)) else acb(z)
def rho(sig,a,b):
    """rho_sigma(a,b) of (3.2): first argument s=a, second t=b, Re b>0"""
    # arc v=(1-e^{sig i phi})/2 ; dv = -sig i/2 e^{sig i phi} dphi ; 1-v = cos(phi/2) e^{sig i phi/2}
    def g(ph):
        one_v=mp.cos(ph/2); lg=mp.log(one_v)+sig*1j*ph/2
        return mp.exp((b-1)*lg)*mp.exp((a-1)*sig*1j*ph)*(-sig*0.5j)*mp.exp(sig*1j*ph)
    I1=mp.quad(g,[0,0.2,0.5,1,1.5,2,2.5,3,mp.pi])
    I2=mp.quad(lambda v:(1-v)**(b-1)*(1-v/2)**(a-1),[0,0.1,0.3,0.6,0.9,1])
    return (I1+I2/2)/3
eps=mp.mpf(1)/4
def A(t): return mp.pi*eps/3*mp.power(2,-t)*mp.rgamma(1-t)
print("== (5.1): LHS from series (2.1) ; RHS from quadrature of rho_+(t,s)")
wm=0
for (s,t) in [(mp.mpc(7.3,0.4),mp.mpc(-0.6,0.9)),(mp.mpc(20.2,-0.7),mp.mpc(0.3,-0.2)),(mp.mpc(41.7,0.3),mp.mpc(-1.4,0.5)),(mp.mpc(3.3,0.9),mp.mpc(2.6,-1.1)),(mp.mpc(60.1,0.1),mp.mpc(0.05,3.0))]:
    w=s+t
    N=N1_series(toacb(s),toacb(t)); N=mp.mpc(str(N.real.mid().str(40,radius=False)),str(N.imag.mid().str(40,radius=False)))
    L=mp.pi*N*mp.rgamma(w)
    Ra=mp.sin(mp.pi*w)*(1+eps*rho(+1,t,s))-A(t)*mp.gamma(s)*mp.rgamma(w)*(1-mp.power(2,t-s)*mp.exp(1j*mp.pi*w))
    rel=abs(L-Ra)/abs(L); wm=max(wm,rel)
    print(mp.nstr(s,5),mp.nstr(t,5),"LHS",mp.nstr(L,12),"RHS",mp.nstr(Ra,12),"rel",mp.nstr(rel,3))
    # sigma=-1 version too
    Rm=mp.sin(mp.pi*w)*(1+eps*rho(-1,t,s))-A(t)*mp.gamma(s)*mp.rgamma(w)*(1-mp.power(2,t-s)*mp.exp(-1j*mp.pi*w))
    print("      sigma=-: rel",mp.nstr(abs(L-Rm)/abs(L),3))
    # (3.4) if Re t>0
    if mp.re(t)>0:
        B=mp.gamma(s)*mp.gamma(t)*mp.rgamma(w)
        R34=mp.sin(mp.pi*w)*(1+eps*rho(+1,s,t))-eps/3*B*mp.sin(mp.pi*s)*(mp.power(2,-s)-mp.power(2,-t)*mp.exp(1j*mp.pi*w))
        print("      (3.4) rel",mp.nstr(abs(L-R34)/abs(L),3))
print("worst rel (5.1):",mp.nstr(wm,3))
print("== eta in (5.2): eta := sin(pi w)w^t/A(t)-1 on the zero set is measured through the identity; here the coefficient functions")
for x in [20,80,320,1280]:
    m=0
    for (wi,t) in [(0.0,mp.mpc(-0.3,0.4)),(0.8,mp.mpc(0.2,-0.9)),(-0.9,mp.mpc(-1.0,0.1)),(0.5,mp.mpc(0.0,1.0))]:
        w=mp.mpc(x+0.3,wi); s=w-t
        r=rho(+1,t,s); g=mp.gammaprod([s],[w])*mp.power(w,t)*(1-mp.power(2,t-s)*mp.exp(1j*mp.pi*w))
        eta=g/(1+eps*r)-1
        m=max(m,abs(eta))
    print("x=",x," max|eta|=",mp.nstr(m,4)," max|eta|*sqrt(x)=",mp.nstr(m*mp.sqrt(x),4))
