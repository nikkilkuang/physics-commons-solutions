#!/usr/bin/env python3
"""ln(P^a_n/P^b_n) against k and K4 for all sizes. usage: ratk.py D a b kmax L1 L2 ..; prints table and fits R + i k^w + j K4 k^w for several w"""
import sys,numpy as np
sys.path.insert(0,'./src'); import fitpn
D,a,b,km=int(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]); Ls=[int(x) for x in sys.argv[5:]]
A,B=fitpn.getdata(D,a,Ls),fitpn.getdata(D,b,Ls); R=[]
def me(d):
    o,B_,W=d; m=(B_*W[:,None]).sum(0)/W.sum(); n=len(W); e=np.sqrt(((W[:,None]*(B_-m))**2).sum(0)*n/(n-1))/W.sum(); return {x:(m[i],e[i]) for i,x in enumerate(o)}
for L in Ls:
    if L not in A or L not in B: continue
    p,q=me(A[L]),me(B[L])
    for o in p:
        if o not in q: continue
        n2=sum(v*v for v in o); k=2*np.pi*np.sqrt(n2)/L
        if k>km: continue
        K4=sum(v**4 for v in o)/n2**2-3/(D+2); y=np.log(p[o][0]/q[o][0]); e=np.hypot(p[o][1]/p[o][0],q[o][1]/q[o][0]); R.append((L,o,k,K4,y,e))
R.sort(key=lambda r:(r[0],r[2]))
for r in R:
    if r[5]<0.012: print(f"L={r[0]:3d} {''.join(map(str,r[1]))} k={r[2]:.3f} K4={r[3]:+.3f} ln ratio={r[4]:+.4f}({r[5]:.4f})")
def fit(rows,cols):
    X=np.array([[f(r) for f in cols] for r in rows]); y=np.array([r[4] for r in rows]); e=np.array([r[5] for r in rows]); C=np.linalg.inv((X/e[:,None]).T@(X/e[:,None])); p=C@((X/e[:,None]).T@(y/e)); c=(((y-X@p)/e)**2).sum(); return p,np.sqrt(np.diag(C)),c,len(rows)-len(p)
for Lm in (8,12,16):
    for kk in (0.8,1.0,1.3):
        rows=[r for r in R if r[0]>=Lm and r[2]<=min(kk,km)]
        if len(rows)<6: continue
        for w in (1.2,1.58,2.0,2.5):
            p,e,c,nd=fit(rows,[lambda r:1,lambda r:r[2]**w,lambda r:r[3]*r[2]**w]); print(f'L>={Lm} k<={kk} w={w}: R={np.exp(p[0]):.4f}({e[0]:.4f}) i={p[1]:+.4f}({e[1]:.4f}) j={p[2]:+.4f}({e[2]:.4f}) chi2/ndf={c:.1f}/{nd}')
