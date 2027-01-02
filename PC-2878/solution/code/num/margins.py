"""Numerical (non-rigorous) range of X phi/(omega Lambda) on L minus B; the proof needs values in (0,1).     usage: margins.py mu
phi = arg W_* - (2/k^2) Re(conj(Z) w) and omega = (k/4)(1-24/k^6) are exactly those of solution.md (sections 2 and 4), with the cut-off function
sigma(ln|u|) = 1 for |u| <= 0.3k, 0 for |u| >= 0.6k, slope at most 1.05/ln 2 (C^1; linear in ln|u| in the middle, parabolic ends)."""
import sys,numpy as np
from lp1 import crit,find_B,uB_fourier,pts_general,state,near_state,fieldC
T1,T2=0.3,0.6; SL=1.05; A=1-1/SL                              # A: length of the two parabolic ends, in units of ln 2
def sigma(t):
    """sigma and d sigma/d ln|u| at t=|u|/k"""
    y=np.clip(np.log(np.maximum(t,1e-300)/T1)/np.log(T2/T1),0,1)
    g=np.where(y<A,SL*y*y/(2*A),np.where(y>1-A,1-SL*(1-y)**2/(2*A),SL*(y-A/2))); d=np.where(y<A,SL*y/A,np.where(y>1-A,SL*(1-y)/A,SL))
    return 1-g,-d/np.log(T2/T1)
def Xarg(Z,w,Zp,wp,k,a):
    """X arg W_*; a = Fourier coefficients of u_B(s), s=-theta"""
    n=len(a); fr=np.fft.fftfreq(n,1/n); W=w+1j*k*Z; Wp=wp+1j*k*Zp; z0=np.abs(Z)<1e-9; Z1=np.where(z0,1,Z)
    u=np.where(z0,1e9,W/Z1); up=np.where(z0,0,(Wp-u*Zp)/Z1); th=np.angle(Z); thp=np.where(z0,0,(Zp/Z1).imag); t=np.abs(u)/k
    ub=np.zeros_like(Z); ubp=np.zeros_like(Z)
    for j in np.flatnonzero(np.abs(a)>1e-15): e=a[j]*np.exp(-1j*fr[j]*th); ub+=e; ubp+=-1j*fr[j]*e*thp
    far=(Wp*np.conj(W)).imag/np.maximum(np.abs(W)**2,1e-300)                                    # X arg(Zu)
    near=thp+((up-ubp)*np.conj(u-ub)).imag/np.maximum(np.abs(u-ub)**2,1e-300)                   # X arg(Z(u-u_B))
    s,ds=sigma(t); mid=(t>T1)&(t<T2); q=np.where(mid,u,1.0); f=np.angle(1-np.where(mid,ub,0)/q)
    return np.where(t<=T1,near,np.where(t>=T2,far,(1-s)*far+s*near+f*ds*(up/q).real))           # (4.1)
def points(mu,k,n=(48,36,40),nb=(48,24)):
    """grid on L (Z=0 excluded) and points at distance |u-u_B| = rad*k from B"""
    RL=crit(mu)[0]; x,TX,Ac,err=find_B(mu,k); a=uB_fourier(mu,k,x,TX)[0]; a=np.where(np.abs(a)>1e-13,a,0); fr=np.fft.fftfreq(len(a),1/len(a))
    R,ph,ps=pts_general(mu,k,n,RL,0); Z,w,U=state(R,ph,ps,mu,k); Zs=[Z]; ws=[w]
    th,e=map(np.ravel,np.meshgrid(np.pi*np.arange(nb[0])/nb[0],2*np.pi*np.arange(nb[1])/nb[1],indexing='ij'))
    ub=(a[None,:]*np.exp(-1j*fr[None,:]*th[:,None])).sum(1)
    for rad in [1e-4,0.02,0.05,0.1,0.15,0.2,0.3]: Zq,wq=near_state(th,ub+rad*k*np.exp(1j*e),mu,k); Zs.append(Zq); ws.append(wq)
    return np.concatenate(Zs),np.concatenate(ws),a,Ac
if __name__=="__main__":
    mu=float(sys.argv[1]); kc=crit(mu)[2]
    for fac in [1.0000001,1.02,1.1,1.3,1.7,2.5]:
        k=kc*fac; Z,w,a,Ac=points(mu,k); Zp,wp,Lam=fieldC(Z,w,mu,k); om=k/4*(1-24/k**6); assert om*Ac<2*np.pi
        r=(Xarg(Z,w,Zp,wp,k,a)-2/k**2*(np.conj(Zp)*w+np.conj(Z)*wp).real)/(om*Lam)
        print("%-8g %-10g %.4f  %.5f  %.5f  %.5f  %8.3f  %d"%(mu,fac,k,r.min(),r.max(),1-r.max(),(1-r.max())*k**3/16,len(r)),flush=True)
