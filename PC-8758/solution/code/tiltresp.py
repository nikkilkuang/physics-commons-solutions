#!/usr/bin/env python3
"""table: response of the mode powers to a mean slope u, d ln P/d u^2 at small u, and amplitude iw of the isotropic k^(2-2alpha) term where alpha is known (d=1: 1/2; d=2: 0.3869(4)) or taken from the literature (d=3: 0.3135(15)).
 raw data: data/tilt/P1_*, P2_* (src/naive_tilt.c, q_tiltP2.py), PPred_d3* (rsos_tilt.c, q_tiltP3.py, tiltP3_reduce.py). usage: tiltresp.py > solution/tables/tiltresp.txt"""
import sys,glob,re,numpy as np, scipy.linalg as sl; sys.path.insert(0,'./src'); from gls import Data,Fit
W='./data/tilt/'
def rd(f): l=open(f).read().split('\n'); M=[tuple(int(v) for v in x.split('.')) for x in l[0].split(' modes ')[1].split()]; x=np.array([[float(v) for v in q.split()] for q in l[1:] if q]); return M,x[:,1:]
def ms(A): return A.mean(0),A.std(0,ddof=1)/np.sqrt(len(A))/A.mean(0)
def orb(M,P,axis=True):
    o={}
    for i,n in enumerate(M):
        if axis or sum(v!=0 for v in n)>1: o.setdefault(tuple(sorted((abs(v) for v in n),reverse=True)),[]).append(i)
    K=sorted(o,key=lambda a:sum(v*v for v in a))[:4]; return np.array([P[:,o[k]].mean(1) for k in K]).T
def resp(R,L,umax):
    """weighted mean over the four lowest orbits; extrapolated to u=0 with a term u^4"""
    z=min(R,key=lambda U:sum(v*v for v in U)); m0,e0=ms(R[z]); x=[];y=[];s=[]
    for U,A in R.items():
        u2=sum((v/L)**2 for v in U)
        if 0<u2<=umax: m,e=ms(A); r=np.log(m/m0); v=e**2+e0**2; w=1/v; x.append(u2); y.append((r*w).sum()/w.sum()); s.append(w.sum()**-.5)
    x,y,s=map(np.array,(x,y,s)); G=(np.array([x,x*x]).T/s[:,None]) if len(x)>2 else (x/s)[:,None]; C=np.linalg.inv(G.T@G); p=C@(G.T@(y/s)); return p[0],C[0,0]**.5
def amp(D,Lm,a0,ea,q,slow):
    X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=.8,Lmin=Lm)); best=None
    for sd in (.0025,.0035,.005,.007,.01,.015,.02,.03):
        Aw,n,pr=F.assemble(['i2','i4~.05','cw','c4~.3','q~.3','h~.3','iw']+([f'Mi{q}~.3'] if slow==1 else [f'i{q}~.3'] if slow==2 else []),2-2*a0); g=np.concatenate([np.where(pr>0,1/np.where(pr>0,pr,1)**2,0),np.zeros(F.no),np.full(F.no,1/sd**2)]); H=Aw.T@Aw+np.diag(g); b=Aw.T@F.yw; H[0,0]+=1/ea**2; b[0]+=a0/ea**2; c=sl.cho_factor(H,lower=True); p=sl.cho_solve(c,b); r=F.yw@F.yw+a0**2/ea**2-b@p+2*np.log(np.diag(c[0])).sum()+2*F.no*np.log(sd)
        if best is None or r<best[0]: best=(r,p,np.linalg.inv(H),n)
    _,p,V,n=best; return {m:(p[n.index(f'iw[{m}]')],V[n.index(f'iw[{m}]'),n.index(f'iw[{m}]')]**.5) for m in ('1','0')}
f=lambda a: f'{a[0]:+.2f}({a[1]:.2f})'
print('| d | model | d ln P/d u^2 for small slopes | alpha used | amplitude of k^(2 - 2 alpha), no slow term | the same with one slow term b k^q for both models (prior width 0.3) | with one slow term per model (prior width 0.3 each) |\n|---|---|---|---|---|---|---|')
for m in ('1','0'):
    R={(int(x.split('_')[-1][:-4]),):rd(x)[1] for x in glob.glob(W+f'P1_d1m{m}_L64_*.txt')}; r=resp({k:v for k,v in R.items()},64,.07)
    X=[rd(x) for x in sorted(glob.glob(W+f'P1_d1m{m}_L256_0_r*.txt'))]; P=np.vstack([x[1] for x in X]); n=np.array([a[0] for a in X[0][0]]); k=2*np.pi*n/256; mu,e=ms(P*k**2); G=np.array([np.ones_like(k),k,k*k,k**4]).T/e[:,None]; C=np.linalg.inv(G.T@G); p=C@(G.T@(np.log(mu)/e)); print(f'| 1 | m = {m} | {f(r)} | 1/2 (exact) | {p[1]:+.3f}({C[1,1]**.5:.3f}) | - | - |')
A=[amp(2,32,.3869,.0004,'0.77',s) for s in (0,1,2)]
for m in ('1','0'):
    R={}
    for x in glob.glob(W+f'P2_d2m{m}_L32_*.txt'): U=tuple(int(v) for v in re.search(r'_L32_([\d_]+)\.txt',x).group(1).split('_')); M,P=rd(x); R[U]=orb(M,P)
    print(f'| 2 | m = {m} | {f(resp(R,32,.15))} | 0.3869(4) | {A[0][m][0]:+.3f}({A[0][m][1]:.3f}) | {A[1][m][0]:+.3f}({A[1][m][1]:.3f}) | {A[2][m][0]:+.3f}({A[2][m][1]:.3f}) |')
A=[amp(3,24,.3135,.0015,'0.63',s) for s in (0,1,2)]
for m in ('1','0'):
    R={}
    z=np.load(W+f'PPred_d3m{m}_L32.npz')
    for x in z.files:
        if x[0]=='B': R[tuple(int(v) for v in x[2:].split('_'))]=orb([tuple(int(v) for v in q.split('.')) for q in z['cols']],z[x].astype(float),axis=False)
    print(f'| 3 | m = {m} | {f(resp(R,32,.15))} | 0.3135(15), published | {A[0][m][0]:+.3f}({A[0][m][1]:.3f}) | {A[1][m][0]:+.3f}({A[1][m][1]:.3f}) | {A[2][m][0]:+.3f}({A[2][m][1]:.3f}) |')
for D,L in ((4,32),(5,16)):
    for m in ('1','0'):
        R={}; z=np.load(W+f'PPred_d{D}m{m}_L{L}.npz')
        for x in z.files:
            if x[0]=='B': R[tuple(int(v) for v in x[2:].split('_'))]=orb([tuple(int(v) for v in q.split('.')) for q in z['cols']],z[x].astype(float),axis=False)
        print(f'| {D} | m = {m} | {f(resp(R,L,.15 if D==4 else .26))} | - | - | - | - |')
