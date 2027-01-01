#!/usr/bin/env python3
"""Aliasing correction of Fourier powers computed from block averages (bs = L/M sites per block and side).
 P_block(n)/F(n)^2 = P(n) + sum over images n' = n + M j (j != 0): F(n')^2/F(n)^2 P(n'),  F(n) = prod_i sin(pi n_i/M)/(bs sin(pi n_i/L))
 At the image wave vectors (|k'_i| >= 2 pi/bs - k_i) the structure factor S(k) = N P is short-ranged and does not depend on L; it is taken from full-spectrum runs at L=16 (one site per block)
 and interpolated by a polynomial regression of ln S in symmetric functions of c_i = 1 - cos k_i.
 factor(D,m,L,M,orbit) returns 1/(1+eps). usage as script: aliascorr.py -> prints fit quality and examples"""
import sys,itertools,functools,os,numpy as np
sys.path.insert(0,'./src'); from rd import read
def feats(c): # c: [...,D]
    s1=c.sum(-1); s2=(c**2).sum(-1); s3=(c**3).sum(-1); l=np.log(s1); r=s2/s1**2; return np.stack([np.ones_like(l),l,s1,s1**2,s1**3,r,r*s1,r*s1**2,s3/s1**3,s3/s1**2,s2,s2*s1,l*l,r*r,r*l],-1)
@functools.lru_cache(None)
def model(D,m):
    f=f'./data/alias/full_d{D}m{m}.bin'; d,c,a=read(f); L=int(d['L']); X=[];Y=[];E=[]
    for i,x in enumerate(c):
        if x[0]!='P': continue
        n=np.array([int(v) for v in x[1:].split('.')]); k=2*np.pi*n/L
        if (k**2).sum()<0.6: continue
        v=a[:,:,i].mean(1); X.append(1-np.cos(k)); Y.append(np.log(v.mean()*L**D)); E.append(max(v.std(ddof=1)/np.sqrt(len(v))/v.mean(),.01))
    A=feats(np.array(X)); Y=np.array(Y);E=np.array(E); p,*_=np.linalg.lstsq(A/E[:,None],Y/E,rcond=1e-10); r=Y-A@p; return p,float(r.std()),float(np.abs(r).max()),len(Y)
K2MIN=0.8 # the regression is fitted for k^2 >= 0.6 only. Below K2MIN it must not be used (for m=0 it diverges at small k; found by the M2 referee): ln S is continued along the
# direction of k from |k|^2 = K2MIN with the bulk power law S ~ |k|^-(d + 2/d) (alpha close to 1/d). S is reproduced within a factor of about 2 (alias_cmp.py); this is harmless because the correction of these modes is 3e-6 or less.
def lnS(D,m,k):
    k=np.asarray(k,float); k2=(k**2).sum(-1); f=np.sqrt(np.maximum(1.0,K2MIN/np.maximum(k2,1e-12))); return feats(1-np.cos(k*f[...,None]))@model(D,m)[0]+(D+2/D)*np.log(f)
@functools.lru_cache(None)
def eps(D,m,L,M,orb):
    bs=L//M
    if bs==1: return 0.0
    n=np.array(orb); S0=lnS(D,m,2*np.pi*n/L); e=0.0; F=lambda v:(np.sin(np.pi*v/M)/(bs*np.sin(np.pi*v/L))) if v%L else 1.0
    im=[M*j for j in range(-(bs//2),bs//2+1)]; 
    # single-coordinate images (all others are products of two or more small factors); images equivalent mod L are counted once
    for i in range(D):
        seen={int(n[i])%L}
        for s in im:
            v=int(n[i])+s
            if v%L in seen: continue
            seen.add(v%L); q=n.copy(); q[i]=v
            if n[i]==0: continue # F(M j)=0 exactly
            e+=(F(v)/F(int(n[i])))**2*np.exp(lnS(D,m,2*np.pi*q/L)-S0)
    return float(e)
def factor(D,m,L,M,orb): return 1/(1+eps(D,m,L,M,tuple(orb)))
if __name__=='__main__':
    for D in (4,5,6):
        for m in '01':
            if not os.path.exists(f'./data/alias/full_d{D}m{m}.bin'): continue
            p,s,mx,n=model(D,m); print(f'd={D} m={m}: ln S regression, {n} orbits, rms residual {s:.3f}, max {mx:.3f}')
    for D,L,M,o in ((5,24,12,(3,0,0,0,0)),(5,24,12,(3,1,1,1,1)),(5,24,12,(2,2,2,2,2)),(5,24,12,(2,1,1,1,0)),(5,64,32,(6,4,2,0,0)),(5,64,32,(6,0,0,0,0)),(5,48,24,(4,4,2,1,0)),(5,48,24,(2,1,1,0,0)),(6,32,16,(3,3,2,1,1,0)),(6,48,16,(3,3,2,1,1,0)),(4,128,64,(10,5,2,1)),(4,96,48,(8,4,2,1))):
        if os.path.exists(f'./data/alias/full_d{D}m1.bin'): print(D,L,M,o,'eps = %.3f %%'%(100*eps(D,'1',L,M,o)))
