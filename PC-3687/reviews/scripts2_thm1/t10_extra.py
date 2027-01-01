import numpy as np, scipy.linalg as sl, time, math, cmath
from scipy.optimize import minimize_scalar
from mylib import *
t0=time.time()
# --- table entries k=14,16 with my Newton at higher precision
setprec(260); NI=NI_lib
def mid(z): return acb(z.real.mid(),z.imag.mid())
def jets(s,t):
    h=acb(2)**(-55)
    f=NI(s,t);sp=NI(s+h,t);sm=NI(s-h,t);tp=NI(s,t+h);tm=NI(s,t-h)
    pp=NI(s+h,t+h);pm=NI(s+h,t-h);mp=NI(s-h,t+h);mm=NI(s-h,t-h)
    return f,(sp-sm)/(2*h),(tp-tm)/(2*h),(sp-2*f+sm)/(h*h),(pp-pm-mp+mm)/(4*h*h)
def branch(s,t):
    s=acb(s);t=acb(t)
    for _ in range(60):
        f,fs,ft,fss,fst=jets(s,t); det=fs*fst-ft*fss
        ds=(f*fst-ft*fs)/det; dt=(fs*fs-f*fss)/det; s=mid(s-ds);t=mid(t-dt)
        if float(abs(ds).mid())+float(abs(dt).mid())<1e-22: return complex(s).real,complex(t).real
for g in [(14.5592,-0.56104405),(14.56286,-0.5610175),(16.55405,-0.55456496),(16.55507,-0.55455899)]:
    s,t=branch(*g); print("  s*=%.6f t*=%.10f   (s*+1/2)(t*+1/2)=%.5f"%(s,t,(s+0.5)*(t+0.5)))
# --- speed and gaps up to 60
def pencil(t,N):
    tau=t+0.5; k=np.arange(1,N+1); g=2.0**(1-k); b=np.sqrt(3)/2*tau**(-0.5)
    LL=np.zeros((N+1,N+1)); LL[0,0]=-0.5-1/tau; LL[0,1:]=b*g; LL[1:,0]=b*g; LL[1:,1:]=np.diag(k-t)
    J,K=np.meshgrid(k,k,indexing='ij'); CC=np.zeros((N+1,N+1)); CC[0,0]=1
    CC[1:,1:]=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float)); return LL,CC
def dL(t,N):
    tau=t+0.5;k=np.arange(1,N+1);g=2.0**(1-k);bp=-np.sqrt(3)/4*tau**(-1.5)
    D=np.zeros((N+1,N+1)); D[0,0]=tau**-2; D[0,1:]=bp*g; D[1:,0]=bp*g; D[1:,1:]=-np.eye(N); return D
def spec(t,N):
    L,C=pencil(t,N); w,V=sl.eigh(L,C); m=N-35; fp=np.einsum('ij,ij->j',V,dL(t,N)@V)/np.einsum('ij,ij->j',V,C@V); return w[:m],fp[:m]
mx=0
for x in np.linspace(40,60,81):
    w,fp=spec(x,200); mx=max(mx,abs(fp).max())
print("max |f_n'| on 81 points of [40,60]: %.4f"%mx)
for k in (9,10,12,14,20):
    xs=np.linspace(k,k+1,41); best=9
    def G(x): return np.diff(spec(x,110)[0]).min()
    for a,b in zip(xs[:-1],xs[1:]):
        r=minimize_scalar(G,bounds=(a,b),method='bounded',options=dict(xatol=1e-10)); best=min(best,r.fun)
    print("  min gap on [%d,%d]: %.3e   times 2^k: %.2f   [%.0fs]"%(k,k+1,best,best*2**k,time.time()-t0),flush=True)
