"""Zeros sigma_k(t) of N_A(.,t), t in [-1,-1/2].  By (2.6) (same argument as Lemma 2) they are the eigenvalues of (Lambda-t) v = s C v:
   real, simple, strictly decreasing in t.  From which k on is |sigma_k+t-k|<1/8, and are they consecutive (one per k)?  Cross-check with N_A (Arb)."""
import numpy as np, scipy.linalg as sl, time
from mylib import *
t0=time.time(); setprec(160)
N=260;k=np.arange(1,N+1);J,K=np.meshgrid(k,k,indexing='ij');C=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float))
dev=np.zeros(60);cnt=set()
for t in np.linspace(-1,-0.5,51):
    w=sl.eigh(np.diag(k-t),C,eigvals_only=True)[:60]
    # index: the j-th eigenvalue (j=0,1,..) against k_j = j+1
    dev=np.maximum(dev,abs(w+t-np.arange(1,61))); 
print("max_t |sigma_j + t - j| for j=1..12:",np.round(dev[:12],5)," ; for j=13..41 max: %.1e"%dev[12:41].max())
print("so the j-th zero of N_A is the one near j-t; first k with all later deviations <1/8:",int(np.max(np.where(dev[:41]>=0.125)[0])+2) if (dev[:41]>=0.125).any() else 1)
m=0
for t in (-0.95,-0.7,-0.5):
    w=sl.eigh(np.diag(k-t),C,eigvals_only=True)[:15]
    for s in w:
        h=acb(2)**(-40);S=acb(float(s));T=acb(t);f=lambda x:Q.hypgeom_2f1(-x,-T,1-x-T,regularized=True)
        m=max(m,float(abs(f(S)/((f(S+h)-f(S-h))/(2*h))).mid()))
print("Newton correction with N_A at 45 of these eigenvalues: max %.1e"%m); print("time",time.time()-t0)
