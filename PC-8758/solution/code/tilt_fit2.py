#!/usr/bin/env python3
"""Bayesian polynomial fit of v(u)/v0 with symmetric invariants up to order 2N and Gaussian priors on the high orders; reports a, b, c, iso/a, cubic/a, iso/cubic. usage: tilt_fit2.py D m tags L"""
import sys,glob,re,itertools,numpy as np
D=int(sys.argv[1]); m=sys.argv[2]; tags=sys.argv[3]; L=int(sys.argv[4])
from importlib.machinery import SourceFileLoader
def vel(fn,g=4):
    x=np.loadtxt(fn); t=x[:,0]; h=x[:,1:]; n=(len(t)-1)//g*g; idx=np.arange(0,n+1,g); dh=np.diff(h[idx],axis=0)/np.diff(t[idx])[:,None]; v=((h[idx[-1]]-h[0])/(t[idx[-1]]-t[0])).mean(); return v,dh.std(ddof=1)/np.sqrt(dh.size)
G={}
for tg in tags.split('+'):
    for f in sorted(glob.glob(f'./data/tilt/{tg}_d{D}m{m}_L{L}_*.txt')): U=tuple(int(x) for x in re.search(r'_L\d+_([\d_]+)(\.\d+)?\.txt',f).group(1).split('_')); G.setdefault(U,[]).append(vel(f))
T=[(np.array(U)/L,)+(lambda w,v:((w*v).sum()/w.sum(),1/np.sqrt(w.sum())))(np.array([1/x[1]**2 for x in V]),np.array([x[0] for x in V])) for U,V in sorted(G.items())]
def parts(n,mx=None):
    if n==0: yield (); return
    for k in range(min(n,mx or n),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def run(N,sig,label,umax=9):
    TT=[t for t in T if t[0].max()<=umax]; inv=[p for n in range(1,N+1) for p in parts(n)]; X=np.array([[1.0]+[np.prod([(u**(2*k)).sum() for k in p]) for p in inv] for u,_,_ in TT]); v0=[t for t in TT if (t[0]==0).all()][0][1]; y=np.array([t[1] for t in TT])/v0; e=np.array([t[2] for t in TT])/v0
    F=(X/e[:,None]).T@(X/e[:,None]); 
    for i,p in enumerate(inv):
        if sum(p)>=3: F[i+1,i+1]+=1/sig**2
    C=np.linalg.inv(F); q=C@(X.T@(y/e**2)); S=np.random.default_rng(0).multivariate_normal(q,C,4000); ix={p:i+1 for i,p in enumerate(inv)}; a=S[:,ix[(1,)]]/S[:,0]; b=S[:,ix[(1,1)]]/S[:,0]; c=S[:,ix[(2,)]]/S[:,0]; iso=b+3/(D+2)*c
    f=lambda x:f'{np.mean(x):.4f}({np.std(x):.4f})'; chi=(((y-X@q)/e)**2).sum(); print(f'{label} order {2*N} prior {sig}: a={f(-a)} b={f(b)} c={f(c)} iso={f(iso)} iso/a={f(iso/a)} cubic/a={f(c/a)} iso/cubic={f(iso/c)} chi2={chi:.1f} ({len(TT)} points)')
for N,s in ((3,99),(3,1.),(4,1.),(4,.5),(5,1.),(5,.5)): run(N,s,f'd={D} m={m} L={L}')
run(3,99,'u_i<=0.5',.51); run(4,1.,'u_i<=0.5',.51)
