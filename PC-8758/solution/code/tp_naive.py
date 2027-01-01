#!/usr/bin/env python3
"""independent numpy check of tpoly.c: polymer recursion on the full space-time lattice of both sublattices (np.roll), own random numbers. usage: tp_naive.py D L T replicas burn every nmeas seed"""
import sys,numpy as np
from itertools import product
D,L=int(sys.argv[1]),int(sys.argv[2]); T=float(sys.argv[3]); R=int(sys.argv[4]); burn,ev,nm=[int(x) for x in sys.argv[5:8]]; rng=np.random.default_rng(int(sys.argv[8]))
par=np.indices((L,)*D).sum(0)%2; h=np.zeros((R,)+(L,)*D); ax=range(1,D+1); out=[]
def step(h,p):
    a=np.stack([np.roll(h,s,axis=j) for j in ax for s in (1,-1)]); m=a.max(0)
    if T>0: m=m+T*np.log(np.exp((a-m)/T).sum(0))
    return np.where(par==p,m+np.log(rng.random(h.shape)),h)
x=np.arange(L); t=0
def obs(h,p):
    w=(par==p); M=w.sum(); f=np.where(w,h,0.); f=np.where(w,h-(f.sum(tuple(ax))/M)[(slice(None),)+(None,)*D],0.); o=[(f**2).sum(tuple(ax))/M,(f**3).sum(tuple(ax))/M]
    F=np.abs(np.fft.fftn(f,axes=tuple(ax)))**2/M**2; o.append(sum(F[(slice(None),)+tuple(1 if j==i else 0 for j in range(D))] for i in range(D))/D); o.append(sum(F[(slice(None),)+tuple(2 if j==i else 0 for j in range(D))] for i in range(D))/D)
    b=L//2; B=[]
    for c in product(range(2),repeat=D): s=(slice(None),)+tuple(slice(k*b,(k+1)*b) for k in c); B.append(f[s].sum(tuple(ax))/w[s[1:]].sum())
    B=np.array(B); o+=[(B**2).mean(0),(B**3).mean(0)]; return np.array(o)
for _ in range(burn): t+=1; h=step(h,t%2)
for _ in range(nm):
    for _ in range(ev): t+=1; h=step(h,t%2)
    h-=h[(slice(None),)+(0,)*D][(slice(None),)+(None,)*D]; out.append(obs(h,t%2))
A=np.array(out).mean(0); m=A.mean(1); e=A.std(1,ddof=1)/R**.5; print(f'naive D={D} L={L} T={T}: '+'  '.join(f'{n} {a:.5f}({b:.5f})' for n,a,b in zip(('w2','w3','P1','P2','b2_2','b2_3'),m,e)))
