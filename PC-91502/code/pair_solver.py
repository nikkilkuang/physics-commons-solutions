# Independent check of the pair equations at finite eps, d=2 (axisymmetric domains, cosine series).
# Unknown per angular order n: b_n (complex, common exterior multipoles), c_{j,n} (complex, interior), r_{j,n} (real).
# Equations on each boundary: u=v_j, d_nu u = lam d_nu v_j (two complex equations).  Gauss-Newton with minimum-norm steps.
import numpy as np, sys
from scipy.special import jv, jvp, hankel1, h1vp
def fields(th,rad,drad,b,c,eps,nb):
    n=np.arange(nb)[None,:]; R=rad[:,None]; C=np.cos(n*th[:,None]); S=-n*np.sin(n*th[:,None])
    inc=np.exp(1j*eps*rad*np.cos(th))
    H=hankel1(n,eps*R)/hankel1(n,eps); Hp=eps*h1vp(n,eps*R)/hankel1(n,eps)
    u=inc+(H*C)@b; ur=1j*eps*np.cos(th)*inc+(Hp*C)@b; ut=-1j*eps*rad*np.sin(th)*inc+(H*S)@b
    s0=1.0; J=jv(n,R); Jp=jvp(n,R); sc=np.maximum(np.abs(jv(np.arange(nb),rad.mean())),1e-3*np.abs(jvp(np.arange(nb),rad.mean())))+1e-300
    J=J/sc; Jp=Jp/sc
    v=(J*C)@c; vr=(Jp*C)@c; vt=(J*S)@c
    q=drad/rad**2
    return u,ur-q*ut,v,vr-q*vt
def residual(x,N,eps,lam,nd,th):
    nb=N; k=0; b=x[:nb]+1j*x[nb:2*nb]; k=2*nb; out=[]
    n=np.arange(N)
    for j in range(nd):
        c=x[k:k+nb]+1j*x[k+nb:k+2*nb]; k+=2*nb; a=x[k:k+N]; k+=N
        rad=np.cos(np.outer(th,n))@a; dr=-(np.sin(np.outer(th,n))*n)@a
        u,un,v,vn=fields(th,rad,dr,b,c,eps,nb)
        out+= [ (u-v).real,(u-v).imag,(un-lam*vn).real,(un-lam*vn).imag ]
    return np.concatenate(out)
def jac(f,x):
    J=np.empty((len(f(x)),len(x)))
    for i in range(len(x)):
        h=1e-6; e=np.zeros(len(x)); e[i]=h; J[:,i]=(f(x+e)-f(x-e))/(2*h)
    return J
def start(radii,N,eps,lam):
    # exact ball solution for the first radius supplies b; each ball gets its own interior coefficients by matching u
    r=radii[0]; n=np.arange(N); inn=(1j**n)*np.where(n==0,1,2)
    J,Jp=jv(n,eps*r),eps*jvp(n,eps*r); H,Hp=hankel1(n,eps*r),eps*h1vp(n,eps*r); I,Ip=jv(n,r),jvp(n,r)
    t=-(J*lam*Ip-Jp*I)/(H*lam*Ip-Hp*I); b=inn*t*hankel1(n,eps); x=[b.real,b.imag]
    for r in radii:
        sc=np.maximum(np.abs(jv(n,r)),1e-3*np.abs(jvp(n,r)))+1e-300
        u=inn*jv(n,eps*r)+inn*t*hankel1(n,eps*r); c=u*sc/jv(n,r); a=np.zeros(N); a[0]=r; x+=[c.real,c.imag,a]
    return np.concatenate(x)
def solve(radii,N,eps,lam,it=12,pin=None):
    M=2*N+1; th=np.pi*(np.arange(M)+0.5)/M; nd=len(radii); f=lambda x:residual(x,N,eps,lam,nd,th); x=start(radii,N,eps,lam); hist=[]
    for _ in range(it):
        F=f(x); hist.append(np.abs(F).max()); J=jac(f,x); sc=1/np.maximum(np.linalg.norm(J,axis=0),1e-12)
        dx=np.linalg.lstsq(J*sc,-F,rcond=1e-11)[0]*sc; x=x+dx
        if np.abs(dx*1).max()<1e-13: break
    F=f(x); hist.append(np.abs(F).max()); return x,hist,np.linalg.svd(J*sc,compute_uv=False)
if __name__=="__main__":
    pass
