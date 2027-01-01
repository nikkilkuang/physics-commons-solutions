#!/usr/bin/env python3
"""Limit on slower corrections from the tilt velocity: 1 - v(u)/v(0) = a u^2 [1 + (s + t K(u)) |u|^{om/(1-al)}] + analytic invariants of order 4..2N (Gaussian priors from order 6 on).
 A correction operator with exponent om (< 2-2 alpha) gives the relative term |u|^{om/(1-alpha)}. usage: tilt_slow.py D m tags L [umax component] [alpha]"""
import sys,glob,re,numpy as np
D=int(sys.argv[1]); m=sys.argv[2]; tags=sys.argv[3]; L=int(sys.argv[4]); um=float(sys.argv[5]) if len(sys.argv)>5 else 9; al=float(sys.argv[6]) if len(sys.argv)>6 else 1/D
def vel(fn,g=4):
    x=np.loadtxt(fn); t=x[:,0]; h=x[:,1:]; n=(len(t)-1)//g*g; idx=np.arange(0,n+1,g); dh=np.diff(h[idx],axis=0)/np.diff(t[idx])[:,None]; return ((h[idx[-1]]-h[0])/(t[idx[-1]]-t[0])).mean(),dh.std(ddof=1)/np.sqrt(dh.size)
G={}
for tg in tags.split('+'):
    for f in sorted(glob.glob(f'./data/tilt/{tg}_d{D}m{m}_L{L}_*.txt')):
        U=tuple(int(x) for x in re.search(r'_L\d+_([\d_]+)(\.\d+)?\.txt',f).group(1).split('_'))
        try: G.setdefault(U,[]).append(vel(f))
        except Exception: pass
T=[]
for U,V in sorted(G.items()):
    w=np.array([1/x[1]**2 for x in V]); T.append((np.array(U)/L,(w*np.array([x[0] for x in V])).sum()/w.sum(),1/np.sqrt(w.sum())))
T=[t for t in T if t[0].max()<=um]
def parts(n,mx=None):
    if n==0: yield (); return
    for k in range(min(n,mx or n),0,-1):
        for r in parts(n-k,k): yield (k,)+r
v0=[t[1] for t in T if (t[0]==0).all()][0]; y=np.array([t[1] for t in T])/v0; e=np.array([t[2] for t in T])/v0; u2=np.array([(t[0]**2).sum() for t in T]); K=np.array([(t[0]**4).sum()/max((t[0]**2).sum(),1e-30)**2-3/(D+2) if (t[0]>0).any() else 0 for t in T])
def fit(N,sig,om=None,ani=True,ps=None):
    inv=[p for n in range(1,N+1) for p in parts(n)]; X=[np.ones_like(u2)]+[np.array([np.prod([(t[0]**(2*k)).sum() for k in p]) for t in T]) for p in inv]; pr=[0]+[sig if sum(p)>=3 else 0 for p in inv]; ns=len(X)
    if om is not None:
        q=2+om/(1-al); X.append(u2**(q/2)); pr.append(ps or 0)
        if ani: X.append(K*u2**(q/2)); pr.append(ps or 0)
    X=np.array(X).T; g=np.array([1/s**2 if s>0 else 0 for s in pr]); F=(X/e[:,None]).T@(X/e[:,None])+np.diag(g); C=np.linalg.pinv(F); q_=C@(X.T@(y/e**2)); chi=(((y-X@q_)/e)**2).sum()+(q_*q_*g).sum(); a=-q_[1]; se=np.sqrt(np.diag(C)); return chi,a,se[1],[(-q_[i]/a,se[i]/a) for i in range(ns,X.shape[1])]
print(f'd={D} m={m} L={L}: {len(T)} tilt vectors, rel. errors {e.min():.1e}..{e.max():.1e}, |u|max={np.sqrt(u2.max()):.2f}, alpha={al:.3f}')
for N,sig in ((4,.5),(5,.5),(5,1.)):
    c0,a0,ea,_=fit(N,sig); print(f'  analytic only, order {2*N}, prior {sig}: chi2={c0:.1f} a={a0:.4f}({ea:.4f})')
    for om in (.4,.6,.8,1.0,1.2):
        c,a,ea,s=fit(N,sig,om); c2,a2,ea2,s2=fit(N,sig,om,ani=False); print(f'     slow term om={om}: relative amplitude s={s[0][0]:+.3f}({s[0][1]:.3f}) t={s[1][0]:+.3f}({s[1][1]:.3f}) chi2={c:.1f}; isotropic only s={s2[0][0]:+.3f}({s2[0][1]:.3f}) chi2={c2:.1f}')
