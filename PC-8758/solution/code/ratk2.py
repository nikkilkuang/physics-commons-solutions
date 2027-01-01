#!/usr/bin/env python3
"""model ratio fit with second order: ln R + i k^w + i4 k^(2w) + j K4 k^wc + j4 K4 k^4; scan w; also adds a slow term k^s to bound slower corrections. usage: ratk2.py D a b kmax L.."""
import sys,numpy as np
sys.path.insert(0,'./src'); from fitk import Data
D,a,b,km=int(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]); Ls=[int(x) for x in sys.argv[5:] if x[0]!="-"]; X=Data(D,[a,b],Ls); R=[]
for L in Ls:
    if (a,L) not in X.d or (b,L) not in X.d: continue
    oa,ob=X.d[(a,L)][0],X.d[(b,L)][0]
    for i,o in enumerate(oa):
        if o in ob:
            j=ob.index(o); n2=sum(v*v for v in o); k=2*np.pi*np.sqrt(n2)/L; e=np.hypot(X.sum[(a,L)][1][i],X.sum[(b,L)][1][j])
            if k<=km and e<.05: R.append((L,o,k,sum(v**4 for v in o)/n2**2-3/(D+2),X.sum[(a,L)][0][i]-X.sum[(b,L)][0][j],e))
k=np.array([r[2] for r in R]);K=np.array([r[3] for r in R]);y=np.array([r[4] for r in R]);e=np.array([r[5] for r in R])
def f(cols): A=np.array(cols).T/e[:,None]; C=np.linalg.inv(A.T@A); p=C@(A.T@(y/e)); return p,np.sqrt(np.diag(C)),(((y-np.array(cols).T@p)/e)**2).sum(),len(y)-len(p)
o=np.ones_like(k); print(len(y),'points')
for w in (1.0,1.2,1.4,1.6,1.8,2.0,2.2,2.5):
    p,q,c,n=f([o,k**w,k**(2*w),K*k**1.6]); print(f'w={w}: R={np.exp(p[0]):.4f}({q[0]:.4f}) i={p[1]:+.4f}({q[1]:.4f}) i4={p[2]:+.4f}({q[2]:.4f}) j={p[3]:+.4f}({q[3]:.4f}) chi2/ndf={c:.1f}/{n}')
for s in (0.4,0.8,1.2,1.6):
    p,q,c,n=f([o,k**2,k**4,K*k**1.6,k**s]); print(f'slow term k^{s}: R={np.exp(p[0]):.4f}({q[0]:.4f}) i2={p[1]:+.4f}({q[1]:.4f}) slow={p[4]:+.4f}({q[4]:.4f}) chi2/ndf={c:.1f}/{n}')
if '-v' in sys.argv or True:
    p,q,c,n=f([o,k**2,k**4,K*k**1.6]); z=(y-np.array([o,k**2,k**4,K*k**1.6]).T@p); 
    print('residuals (w=2) by L: '+' '.join(f'L={L}: chi2={((z/e)**2)[[i for i,r in enumerate(R) if r[0]==L]].sum():.1f}/{sum(r[0]==L for r in R)}' for L in Ls))
    for i in sorted(range(len(R)),key=lambda i:-abs(z[i]/e[i]))[:14]: print(f'   L={R[i][0]} {"".join(map(str,R[i][1]))} k={k[i]:.3f} K4={K[i]:+.3f} res={z[i]:+.4f} ({z[i]/e[i]:+.1f} sigma)')
