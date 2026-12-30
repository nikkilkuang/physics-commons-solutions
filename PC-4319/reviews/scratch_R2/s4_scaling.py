"""Scaling test of the bounds in Lemma 5.1 and 5.2 (R2). All suprema over random samples; ratios must stay bounded as m->0.
Derivatives of order j=1,2 by central differences of the exact expressions in mpmath-free 80-bit arithmetic (h=0.01*scale)."""
import numpy as np, sys
from s3_pairing import *
from s3b_debug_outer import exactE
rng=np.random.default_rng(1)
def dirs_(n):
    v=rng.normal(size=(n,3)).astype(ld); return v/np.sqrt((v**2).sum(1))[:,None]
def pts(S,lo,hi,n=1500):
    t=np.exp(np.log(float(lo))+rng.random(n)*(np.log(float(hi))-np.log(float(lo)))).astype(ld); v=dirs_(n); return S.R*S.P[0]+v*t[:,None],t
def gout(S,X):
    r2=(X**2).sum(-1); Phi=1+r2/4; N0=(1-r2/4)/Phi; H=sum(1/(2*np.sqrt(((X-S.R*p)**2).sum(-1))) for p in S.P); c0=chi(2*np.sqrt(r2))
    psi=1+S.mu/(1-S.mu*S.c)*c0*H; ph=1-S.mu/(1+S.mu*S.c)*c0*H; return np.stack([N0**2*(ph/psi)**2,psi**4/Phi**2],-1)
def D012(f,X,h):
    f0,f1,f2=derivs(f,X,h); n=len(X)
    return np.abs(f0).reshape(n,-1).max(1),np.abs(np.moveaxis(f1,1,0)).reshape(n,-1).max(1),np.abs(np.moveaxis(f2,2,0)).reshape(n,-1).max(1)
for name in('3gon','tetra'):
  for m in(1e-9,1e-11,1e-13):
    for s in(.5,2.):
        S=Cfg(conf(name,5),m,s); D,r1,mu,bD=S.D,S.r1,S.mu,S.beta*S.D; out=[]
        e=lambda X:gout(S,X)-np.stack(S.gin(X),-1)
        # (a)
        X,t=pts(S,4*mu*ld(1.1),2*bD*ld(.95)); d=D012(e,X,ld(.01)*t); out.append('5.1a j=0,1,2: '+' '.join(f'{float((d[j]/(D*t**(1-j))).max()):.2f}' for j in range(3)))
        # (b)
        l1=-S.A**2*(S.R/(1+S.R**2/4)+2*S.mu*S.sig/S.R**2)
        def ep(X):
            z=(X-S.R*S.P[0])@S.P[0]; return e(X)-np.stack([2*S.B**2*S.gam*z,l1*z],-1)
        X,t=pts(S,r1,2*r1); d=D012(ep,X,ld(.01)*t); out.append('5.1b j=0,1,2: '+' '.join(f'{float((d[j]/r1**(2-j)).max()):.2f}' for j in range(3))+f' |l1|/D={float(abs(l1)/D):.2f} gamma/(D(s^-2-s))-1={float(S.gam/(D*(S.s**-2-S.s))-1):.1e}')
        # (c) of 5.2 with exact E, region w>=2r1, |x|<=1/2
        def Ef(X):
            Et,Ei,V,U=exactE(S,X); return np.concatenate([Et[:,None],Ei.reshape(len(X),9)],-1)
        X1,t1=pts(S,2*r1,bD); X2,t2=pts(S,bD,.4); X=np.concatenate([X1,X2]); w=S.m+np.min([np.sqrt(((X-S.R*p)**2).sum(1)) for p in S.P],0); keep=(w>=2*r1)&(np.sqrt((X**2).sum(1))<.5); X=X[keep]; w=w[keep]
        d=D012(Ef,X,ld(.01)*w); out.append('5.2c j=0,1,2: '+' '.join(f'{float((w**j*d[j]/(S.m*(D/w**2+1/w))).max()):.2f}' for j in range(3)))
        # (b) of 5.2: annulus, generic FD curvature
        X,t=pts(S,r1*ld(1.02),r1*ld(1.98),400); g,gi,G,Ein=geom(S.g4,X,np.full(len(X),ld(.008)*r1)); out.append(f'5.2b j=0: {float((np.abs(Ein+3*g).reshape(len(X),-1).max(1)/(D/r1)).max()):.1f}')
        print(f'{name} m={m:.0e} s={s} | '+' | '.join(out),flush=True)
