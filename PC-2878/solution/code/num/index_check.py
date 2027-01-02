"""Numerical check of solution.md section 9: rotation of transverse vectors along B in the global frame e1=J p, e2=+-IJ p (mod p) and in the u-plane.
Prints min and max over initial directions of the total angle/(2 pi); the index is 3 iff both lie in (1,2).  The two frames must give the same integer part."""
import numpy as np
from rtbp import *
from rtbp import _A,_B
from scan1 import find_B, v_axis
def run(mu,fac,n=2000,eps=1e-6,nd=16):
    RL,Gc,kc=crit(mu); k=kc*fac; c,kap,Gam=params(mu,k); x,T,Ac,err=find_B(mu,k); s0=np.array([x,0,0,v_axis(x,-1.0,c,kap,Gam),0.0]); K=np.zeros((12,5)); tmp=np.zeros(5); h=T/n
    om=lambda a,b:a[2]*b[0]+a[3]*b[1]-b[2]*a[0]-b[3]*a[1]                                  # d lambda=dw^dZ
    J=lambda p:np.array([-p[1],p[0],p[3],-p[2]]); II=lambda p:np.array([p[2],p[3],-p[0],-p[1]])  # J(Z,w)=(iZ,-iw), I(Z,w)=(w,-Z)
    def X(s): f=np.zeros(5); field(np.append(s[:4],0.0),c,kap,Gam,f); return f[:4]
    dK=lambda s,v:om(X(s),v)                                                             # proportional to dKhat(v)
    def frame(s):
        p=s[:4]; e1=J(p); e2=II(J(p)); q=dK(s,p); e1=e1-dK(s,e1)/q*p; e2=e2-dK(s,e2)/q*p; return (e1,e2) if om(e1,e2)>0 else (e1,-e2)
    def comp(s,y): e1,e2=frame(s); d=om(e1,e2); return complex(om(y,e2)/d,om(e1,y)/d)
    def du(s,y):                                                                         # representative in {theta=const}: y-(dtheta(y)/dtheta(X))X, then du
        Z=complex(s[0],s[1]); w=complex(s[2],s[3]); f=X(s); th=lambda v:(complex(v[0],v[1])/Z).imag; y=y[:4]; y=y-th(y)/th(f)*f; dZ=complex(y[0],y[1]); dw=complex(y[2],y[3]); return (dw-w/Z*dZ)/Z
    e1,e2=frame(s0); Y0=[np.cos(a)*e1+np.sin(a)*e2 for a in 2*np.pi*np.arange(nd)/nd]; Y=[np.append(y,0.0) for y in Y0]; s=s0.copy(); a=np.zeros(nd); b=np.zeros(nd); va=[comp(s,y) for y in Y]; vb=[du(s,y) for y in Y]
    for i in range(n):
        P=[]; 
        for y in Y:
            q=s+eps*y; r=s-eps*y; rk8(q,h,c,kap,Gam,_A,_B,K,tmp); rk8(r,h,c,kap,Gam,_A,_B,K,tmp); P.append((q-r)/(2*eps))
        rk8(s,h,c,kap,Gam,_A,_B,K,tmp); Y=P; na=[comp(s,y) for y in Y]; nb=[du(s,y) for y in Y]
        a+=[np.angle(q/p) for q,p in zip(na,va)]; b+=[np.angle(q/p) for q,p in zip(nb,vb)]; va,vb=na,nb
    return k,a/(2*np.pi),b/(2*np.pi)
if __name__=="__main__":
    print("mu      k/k_c   rotation in the global frame   rotation in the u-plane")
    for mu in [0.001,0.1,0.5,0.9,0.999]:
        for fac in [1.001,1.3,2.5]:
            k,a,b=run(mu,fac,n=400,nd=8); print("%-7g %-6g  [%.4f,%.4f]               [%.4f,%.4f]   %s"%(mu,fac,a.min(),a.max(),b.min(),b.max(),"in (1,2)" if min(a.min(),b.min())>1 and max(a.max(),b.max())<2 else "NOT in (1,2)"),flush=True)
