"""2.4: gap gamma(x), speed f_n' from <y,L'y>/<y,Cy>, Lipschitz constant 9, and complex t in D_I:
   every zero of N_I(.,t) within 4.8|t-x| of some f_n(x), |f_n'(t)|<=10.  (eigenvalues of the pencil; complex zeros re-checked with N_I)"""
import numpy as np, scipy.linalg as sl, time, random
from mylib import *
t0=time.time(); setprec(120)
def pencil(t,N):
    tau=t+0.5; k=np.arange(1,N+1); g=2.0**(1-k); b=np.sqrt(3)/2*tau**(-0.5)
    LL=np.zeros((N+1,N+1),dtype=complex if isinstance(t,complex) else float)
    LL[0,0]=-0.5-1/tau; LL[0,1:]=b*g; LL[1:,0]=b*g; LL[1:,1:]=np.diag(k-t)
    J,K=np.meshgrid(k,k,indexing='ij'); CC=np.zeros((N+1,N+1)); CC[0,0]=1
    CC[1:,1:]=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float)); return LL,CC
def dL(t,N):
    tau=t+0.5;k=np.arange(1,N+1);g=2.0**(1-k);bp=-np.sqrt(3)/4*tau**(-1.5)
    D=np.zeros((N+1,N+1),dtype=complex if isinstance(t,complex) else float); D[0,0]=tau**-2; D[0,1:]=bp*g; D[1:,0]=bp*g; D[1:,1:]=-np.eye(N); return D
def spec(t,N=130):
    L,C=pencil(t,N); w,V=sl.eigh(L,C); fp=np.einsum('ij,ij->j',V,dL(t,N)@V)/np.einsum('ij,ij->j',V,C@V); m=int((w<(N-t)/3-9).sum()); return w[:m],fp[:m]   # only converged zeros (s < (N-t)/3-9)
mxr=0;mxs=0;gm={}
xs=np.linspace(0.5,20.999,2051); gam=[];sp=[]
for x in xs:
    w,fp=spec(x); g=np.diff(w).min(); gam.append(g); s=abs(fp).max(); sp.append(s)
    tau=x+0.5; bound=3*(max(1,tau**-2)+0.5*tau**-1.5); mxr=max(mxr,s/bound); mxs=max(mxs,s)
    k=int(np.floor(x)); gm[k]=min(gm.get(k,9),g)
gam=np.array(gam)
print("speed: max |f_n'| on [1/2,21] = %.4f, max ratio to (2.9) = %.4f"%(mxs,mxr))
print("min gap on [k,k+1]:",{k:float("%.3g"%v) for k,v in gm.items()})
print("times 2^k:",{k:float("%.3g"%(v*2**k)) for k,v in gm.items()})
print("max |gamma(x)-gamma(x')|/|x-x'| on the grid: %.3f (claimed <= 9)"%(abs(np.diff(gam))/np.diff(xs)).max())
print("time",time.time()-t0,flush=True)
# complex t
rng=np.random.default_rng(5); worst=0;wd=0;nz=0
for _ in range(250):
    x=rng.uniform(0.5,8); w,_f=spec(x); g=np.diff(w).min(); y=rng.uniform(-1,1)*g/64
    t=complex(x,y); L,C=pencil(t,130); mu,VL,VR=sl.eig(L,C,left=True,right=True)
    o=np.argsort(mu.real); m=len(w)-1; mu=mu[o][:m]; VR=VR[:,o][:,:m]; nz=nz+m
    # L(t), C are complex symmetric: left eigenvector = conj(right) => f' = y^T L' y/(y^T C y)
    fp=np.einsum('ij,ij->j',VR,dL(t,130)@VR)/np.einsum('ij,ij->j',VR,C@VR)
    d=np.array([abs(m-w).min() for m in mu]); wd=max(wd,(d/(4.8*abs(y))).max()); worst=max(worst,abs(fp).max())
    if _<6:
        # recheck with N_I itself: residual of N_I at the computed complex eigenvalue relative to |d_s N_I|*gap
        s=acb(complex(mu[3])); h=acb(2)**(-30); T=acb(t); der=(NI_lib(s+h,T)-NI_lib(s-h,T))/(2*h); print("    t=%.4f%+.5fi  Newton correction of eigenvalue mu_3 with N_I: %.1e"%(t.real,t.imag,float(abs(NI_lib(s,T)/der).mid())))
print("complex t in D_I (250 random t, %d converged zeros in total): max dist/(4.8|Im t|) = %.4f ; max |f_n'(t)| = %.4f (claimed <10)"%(nz,wd,worst))
print("time",time.time()-t0)
