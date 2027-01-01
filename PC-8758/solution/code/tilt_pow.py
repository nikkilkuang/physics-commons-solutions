#!/usr/bin/env python3
"""Free power of the first correction in the tilt velocity: 1 - v(u)/v(0) = a u^2 + (b + c K(u)) |u|^p + (sixth-order terms with Gaussian priors), K(u) = sum u_i^4/|u|^4 - 3/(d+2).
 omega = (p-2)(1-alpha). usage: tilt_pow.py D m tags L [umax_component]"""
import sys,glob,re,numpy as np
D=int(sys.argv[1]); m=sys.argv[2]; tags=sys.argv[3]; L=int(sys.argv[4]); um=float(sys.argv[5]) if len(sys.argv)>5 else 9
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
u2=np.array([(t[0]**2).sum() for t in T]); u4=np.array([(t[0]**4).sum() for t in T]); u6=np.array([(t[0]**6).sum() for t in T]); y=np.array([t[1] for t in T]); e=np.array([t[2] for t in T]); K=np.where(u2>0,u4/np.maximum(u2,1e-30)**2-3/(D+2),0); K6=np.where(u2>0,u6/np.maximum(u2,1e-30)**3,0)
v0=y[u2==0][0]; y=y/v0; e=e/v0
def fit(p,sig6,cub='p'):
    X=[np.ones_like(u2),-u2,u2**(p/2),K*(u2**(p/2) if cub=='p' else u2**2),u2**3,K*u2**3,K6*u2**3]; pr=[0,0,0,0,sig6,sig6,sig6]
    X=np.array(X).T; F=(X/e[:,None]).T@(X/e[:,None]); g=[1/s**2 if s>0 else 0 for s in pr]; F2=F+np.diag(g) if sig6>0 else F[:4,:4]; X=X if sig6>0 else X[:,:4]; q=np.linalg.solve(F2,X.T@(y/e**2)); chi=(((y-X@q)/e)**2).sum()+(sum(v*v*h for v,h in zip(q,g)) if sig6>0 else 0); return chi,q,np.sqrt(np.diag(np.linalg.inv(F2))),np.linalg.slogdet(F2)[1]
print(f'd={D} m={m} L={L}: {len(T)} tilt vectors, |u|max={np.sqrt(u2.max()):.2f}, v0={v0:.6f}')
P=np.arange(2.3,7.01,.05)
for lab,s6,cub in (('no 6th order',0,'p'),('6th order, prior 0.3',.3,'p'),('6th order, prior 1',1.,'p'),('cubic part fixed at 4th order, 6th prior 0.3',.3,'4')):
    R=[fit(p,s6,cub) for p in P]; c=np.array([r[0] for r in R]); ld=np.array([r[3] for r in R]); i=c.argmin(); ok=P[c<=c.min()+1]; w=np.exp(-(c-c.min())/2-(ld-ld[i])/2*0); mean=(w*P).sum()/w.sum(); sd=np.sqrt((w*(P-mean)**2).sum()/w.sum()); r=R[i]
    print(f'  {lab}: p={P[i]:.2f} [{ok.min():.2f},{ok.max():.2f}] posterior {mean:.2f}+-{sd:.2f} chi2min={c.min():.1f} chi2(p=4)={fit(4.0,s6,cub)[0]:.1f} chi2(p=3.25)={fit(3.25,s6,cub)[0]:.1f}; a={r[1][1]:.3f} b={r[1][2]:.3f} c={r[1][3]:.3f} -> omega=(p-2)(1-1/d)={(mean-2)*(1-1/D):.2f}+-{sd*(1-1/D):.2f}')
