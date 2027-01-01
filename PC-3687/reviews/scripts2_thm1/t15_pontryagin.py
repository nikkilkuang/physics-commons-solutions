"""Independent check of Step 1 (exactly one zero with Im s>0 for t in U_+) through the pencil (2.8), which is an algebraic identity in sqrt(tau)
   and therefore valid for every tau != 0.  For real t<-1/2 the pencil is self-adjoint w.r.t. an indefinite metric with ONE negative square (Pontryagin space Pi_1):
   at most one non-real pair, Jordan chains of length <=3."""
import numpy as np, scipy.linalg as sl, time
from mylib import *
t0=time.time(); setprec(120)
N=150
k=np.arange(1,N+1); J,K=np.meshgrid(k,k,indexing='ij'); C=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float)); L=np.linalg.inv(C)*0.75
CC=np.zeros((N+1,N+1)); CC[0,0]=1; CC[1:,1:]=C
CI=np.linalg.inv(CC)
g=2.0**(1.0-k)
def eigs(t):
    tau=complex(t)+0.5; b=np.sqrt(3)/2/np.sqrt(tau)
    LL=np.zeros((N+1,N+1),complex); LL[0,0]=-0.5-1/tau; LL[0,1:]=b*g; LL[1:,0]=b*g; LL[1:,1:]=np.diag(k-t)
    return np.linalg.eigvals(CI@LL)
rng=np.random.default_rng(99); cnt={}; bad=[]
M=1500
for i in range(M):
    r=0.5*np.sqrt(rng.uniform(0.004,1)); th=np.pi*(rng.uniform(0,1) if i%3 else 1-10**rng.uniform(-6,-1)); t=-0.5+r*np.exp(1j*th)
    w=eigs(t); n=int((w.imag>1e-10).sum()); cnt[n]=cnt.get(n,0)+1
    if n!=1: bad.append((t,n))
print("number of eigenvalues with Im s>0 for %d random t in U_+ (one third within 1e-6..1e-1 rad of the negative real axis):"%M,cnt,bad[:3])
# agreement with N_I for a few of them
m=0
for t in (-0.7+0.2j,-0.58+0.01j,-0.35+0.1j,-0.9+0.05j):
    w=eigs(t); z=w[np.argmax(w.imag)]; h=acb(2)**(-30); s=acb(complex(z)); T=acb(t)
    d=(NI_lib(s+h,T)-NI_lib(s-h,T))/(2*h); m=max(m,float(abs(NI_lib(s,T)/d).mid()))
print("Newton correction with N_I at the upper zero, max over 4 points: %.1e"%m)
# real t in (-1,-1/2): number of non-real pairs
cnt={}
for t in np.linspace(-0.999,-0.54,1500):
    w=eigs(t); n=int((w.imag>1e-7).sum()); cnt[n]=cnt.get(n,0)+1
print("real t in (-1,-0.54): number of non-real pairs:",cnt)
print("time",time.time()-t0)
