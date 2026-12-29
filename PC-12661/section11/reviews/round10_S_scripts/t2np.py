# Independent test (reviewer S), double precision. Surface: right half plane minus D(c,a), rho_bar=0 on the circle (circle of the axis), hat O = annulus, no Sigma.
import numpy as np
from numpy.polynomial.legendre import leggauss
xg,wg=leggauss(400)
def quadg(f,a,b): 
    x=0.5*(b-a)*xg+0.5*(a+b); return 0.5*(b-a)*np.sum(wg*f(x))
def run(c,a):
    be=np.sqrt(c*c-a*a); t0=np.log((c-a+be)/(be-(c-a)))
    K=int(45/t0)+5
    def F(W):
        W=np.asarray(W,dtype=complex); s=1/np.tanh(W/2)
        for k in range(1,K+1): s=s+1/np.tanh((W+2*k*t0)/2)+1/np.tanh((W-2*k*t0)/2)
        return be*(s-W/t0)
    def Fp(W):
        W=np.asarray(W,dtype=complex); s=-1/(2*np.sinh(W/2)**2)
        for k in range(1,K+1):
            for sg in (1,-1):
                A=(W+sg*2*k*t0)/2
                A=np.where(A.real<0,-A,A)
                s=s-2*np.exp(-2*A)/(1-np.exp(-2*A))**2
        return be*(s-1/t0)
    Wf=lambda Z: np.log((Z+be)/(Z-be)); Wp=lambda Z: 1/(Z+be)-1/(Z-be)
    y=np.array([.3,1,2,3.]); err=max(abs(F(t0+1j*y).real).max(),abs(F(1j*y).real).max())
    lo,hi=1e-3*t0,(1-1e-3)*t0
    f=lambda t: Fp(t+1j*np.pi).real
    assert f(lo)*f(hi)<0
    for _ in range(200):
        mid=.5*(lo+hi)
        if f(lo)*f(mid)<=0: hi=mid
        else: lo=mid
    t1=.5*(lo+hi); rho1=F(t1+1j*np.pi).real; Zc=be/np.tanh((t1+1j*np.pi)/2)
    g=lambda Z: abs(Fp(Wf(Z))*Wp(Z))
    h=lambda Z: g(Z)*np.log(g(Z))
    # axis: y = c*tan(u)
    I1=2*sum(quadg(lambda u: h(1j*c*np.tan(u))*c/np.cos(u)**2,u0,u1) for u0,u1 in zip(np.linspace(1e-9,np.pi/2-1e-6,9)[:-1],np.linspace(1e-9,np.pi/2-1e-6,9)[1:]))
    I2=2*sum(quadg(lambda p: h(c+a*np.exp(1j*p))*a,p0,p1) for p0,p1 in zip(np.linspace(0,np.pi,9)[:-1],np.linspace(0,np.pi,9)[1:]))
    per=2*quadg(lambda p: g(c+a*np.exp(1j*p))*a,0,np.pi)
    print("c,a=",c,a,"bdry err %.1e"%err,"critical point Z=%.6f"%Zc.real,"rho_bar=%.8f"%rho1,"period of z_bar around circle=%.6f"%per)
    print("   int_Gamma |Z'|log|Z'|dl = %.8f   2 pi k rho(x1) = %.8f   rel.diff %.1e"%(I1+I2,2*np.pi*rho1,(I1+I2)/(2*np.pi*rho1)-1))
    R=c+a; ph=np.linspace(-np.pi/2+1e-3,np.pi/2-1e-3,2001)
    Zb=lambda Z: F(Wf(Z))
    m=Zb(R*1.0000001*np.exp(1j*ph)).real.max()
    q1=q2=0
    for rr in [1.02,1.1,1.3,1.6,2,3,6]:
        Z=rr*R*np.exp(1j*ph)
        q1=max(q1,(abs(Fp(Wf(Z))*Wp(Z)-1)*(rr**2-1)).max())
        q2=max(q2,(abs(Zb(Z)-Z)/(R*np.sqrt(np.log(rr**2/(rr**2-1))))).max())
    z2=abs(Zb(2*R*np.exp(1j*ph)).imag).max()/R
    print("   max rho_bar/R on r=R: %.4f (<=2.25)  quotients in (B2.3): %.4f %.4f (<=1)  |z^e|/R on r=2R: %.4f (<=2.54)"%(m/R,q1,q2,z2))
for c,a in [(1,.5),(1,.1),(1,.9),(2,1.9),(1,.01)]: run(c,a)
