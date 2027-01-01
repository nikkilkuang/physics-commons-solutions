#!/usr/bin/env python3
"""width fits. forms: pub: A L^2a (1+B L^-w) with w free (published form); C: A L^2a + C ; Cw: A L^2a (1+B L^-(2-2a)) + C ; C2: A L^2a (1 + B L^-(2-2a)) + C + E L^(2a-2)...
 usage: w2fit.py D m Lmin1,Lmin2.. [Lmax]   (w2 from data/red)"""
import sys,numpy as np
from scipy.optimize import least_squares
D=int(sys.argv[1]); m=sys.argv[2]; Lm=[int(x) for x in sys.argv[3].split(',')]; LX=int(sys.argv[4]) if len(sys.argv)>4 else 10**6
import os
T=[]
for L in (4,6,8,10,12,16,20,24,32,48,64,96,128,192,256):
    p=f'./data/red/d{D}m{m}_L{L}.npz'
    if not os.path.exists(p): continue
    z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B'][:,c.index('w2')]; W=z['W']; mu=(B*W).sum()/W.sum(); n=len(W); e=np.sqrt(((W*(B-mu))**2).sum()*n/(n-1))/W.sum(); T.append((L,mu,e))
T=np.array(T); print(f'd={D} m={m} w2:',' '.join(f'{int(a)}:{b:.5f}({c:.5f})' for a,b,c in T))
a0=1/D
F={'pub (w free, no C)':(lambda p,L:p[1]*L**(2*p[0])*(1+p[2]*L**(-p[3])),[a0,.2,.3,1.]),
   'pub, w=2-2a':(lambda p,L:p[1]*L**(2*p[0])*(1+p[2]*L**(-(2-2*p[0]))),[a0,.2,.3]),
   'const only':(lambda p,L:p[1]*L**(2*p[0])+p[2],[a0,.2,.01]),
   'const + L^-(2-2a)':(lambda p,L:p[1]*L**(2*p[0])*(1+p[3]*L**(-(2-2*p[0])))+p[2],[a0,.2,.01,.01])}
for Lmin in Lm:
    S=T[(T[:,0]>=Lmin)&(T[:,0]<=LX)]; L,y,e=S.T
    for k,(f,p0) in F.items():
        if len(L)<=len(p0)-0: continue
        s=least_squares(lambda p:(f(p,L)-y)/e,p0,x_scale='jac',max_nfev=4000); C=np.linalg.pinv(s.jac.T@s.jac); er=np.sqrt(np.diag(C)); print(f'  L={Lmin}..{int(L.max())} {k:22s} alpha={s.x[0]:.4f}({er[0]:.4f}) chi2/ndf={2*s.cost:.1f}/{len(L)-len(p0)} '+' '.join(f'{v:.3f}({q:.3f})' for v,q in list(zip(s.x,er))[1:]))
