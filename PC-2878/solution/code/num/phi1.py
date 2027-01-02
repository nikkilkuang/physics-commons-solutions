"""min over L of F/((2pi/T_B)Lambda), F=(2pi/T_B)Lambda - X phi, phi = arg(w+2iZ/Losc) - beta Re(conj(Z) w); points with |u|>=0.1k"""
import numpy as np
from rtbp import *
from scan1 import find_B
def tideC(xi,kap):
    x,y=xi.real,xi.imag
    if kap<1e-3:
        r2=x*x+y*y
        T=(3*x*x-r2)/2-kap*(5*x**3-3*x*r2)/2; Tx=2*x-kap*(9*x*x-3*r2)/2; Ty=-y+3*kap*x*y
        return T,Tx+1j*Ty
    D=np.abs(1+kap*xi)
    return (1/D-1+kap*x)/kap**2,(1-(1+kap*xi)/D**3)/kap
def quantities(R,ph,ps,mu,k):
    c,kap,Gam=params(mu,k)
    xi=R*np.exp(1j*ph); Z=np.sqrt(R)*np.exp(0.5j*ph)
    T,gT=tideC(xi,kap)
    U=R*(Gam/2-1/R-R*R/2-c*T)
    ok=U<=0
    V=np.sqrt(np.maximum(-8*U,0))*np.exp(1j*ps); w=V+2j*R*Z
    J=(np.conj(Z)*w).imag
    Zp=V/4
    wp=-Gam*Z+Z*J-0.5j*R*w+c*(2*Z*T+2*R*np.conj(Z)*gT)
    Lam=0.5*((np.conj(w)*Zp).real-(np.conj(Z)*wp).real)
    return c,kap,Gam,xi,Z,T,gT,ok,w,J,Zp,wp,Lam
def phidot(q,k,mode):
    c,kap,Gam,xi,Z,T,gT,ok,w,J,Zp,wp,Lam=q
    G=J/2; Gp=0.5*((np.conj(Zp)*w).imag+(np.conj(Z)*wp).imag)
    xip=2*Z*Zp; Tp=(np.conj(gT)*xip).real
    ct=c if mode['tideL'] else 0
    iL2=Gam-2*G-2*ct*T; iL2p=-2*Gp-2*ct*Tp
    iL=np.sqrt(iL2); iLp=iL2p/(2*iL); Lo=1/iL; Lop=-iLp/iL2
    A=w+2j*iL*Z; Ap=wp+2j*iL*Zp+2j*iLp*Z
    d=(Ap*np.conj(A)).imag/np.abs(A)**2
    S=(np.conj(Z)*w).real; Sp=(np.conj(Zp)*w+np.conj(Z)*wp).real
    be=mode['b']*0.25*Lo**2*(1-k*G/2); bep=mode['b']*(0.5*Lo*Lop*(1-k*G/2)-0.25*Lo**2*k*Gp/2)
    return d-bep*S-be*Sp, iL2, A
def scan(mu,k,mode,n=(60,72,72)):
    RL,_,_=crit(mu)
    x,TX,Ac,err=find_B(mu,k)
    R=RL*(np.arange(n[0])+0.5)/n[0]; ph=np.pi*np.linspace(0,1,n[1]); ps=2*np.pi*np.arange(n[2])/n[2]
    R,ph,ps=np.meshgrid(R,ph,ps,indexing='ij')
    q=quantities(R,ph,ps,mu,k); Lam=q[-1]; ok=q[7]
    pd,iL2,A=phidot(q,k,mode)
    u=q[8]/q[4]+1j*k
    ok=ok&(np.abs(u)>0.1*k)
    f=np.where(ok,1-pd*Ac/(2*np.pi)/Lam,np.inf)
    i=np.unravel_index(np.argmin(f),f.shape)
    return f[i],R[i]/RL,ph[i]/np.pi,ps[i]/np.pi,(u[i]/k),iL2[ok].min(),Lam[i]
if __name__=="__main__":
    for mu in [0,0.01,0.1,0.5,0.9,0.99,0.9999]:
        RL,Gc,kc=crit(mu)
        for fac in [1.00001,1.1,1.5,2.5]:
            k=kc*fac
            for mode in [dict(tideL=True,b=1),dict(tideL=False,b=1)]:
                r=scan(mu,k,mode)
                print(f"mu={mu:<7g} k/kc={fac:<8g} eps={8/k**3:.4f} tideL={mode['tideL']!s:5} min F/..={r[0]:.4f} (2eps={16/k**3:.4f}) at R/RL={r[1]:.3f} phi/pi={r[2]:.3f} psi/pi={r[3]:.3f} u/k={r[4]:.3f} minL^-2={r[5]:.3f} Lam={r[6]:.3f}")
