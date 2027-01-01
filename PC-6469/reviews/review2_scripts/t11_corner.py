"""T11: (a) worst case at eps=0.2,0.3 (table of 5.2); (b) nature of the eps=0.1 worst case: M_r/E_c, S_c/S_r ; (c) min gain at eps=0.1 when the ring is lighter than the hole"""
import numpy as np, sys, time
from t6_scan import gain
from sat import *; np.seterr(all='ignore')
def de(eps,seed,sa,cond=None,N=140,G=38):
    rng=np.random.default_rng(seed); lo=np.array([np.log(1e-3),np.log(1e-7),np.log(1e-7),np.log(1e-3)]); hi=np.array([np.log(1e2),-1e-6,0.,np.log(1e9)])
    def f(P):
        b,info=gain(np.exp(P[:,0]),np.full(len(P),float(sa)),P[:,1],np.ones(len(P)),P[:,2],P[:,3],np.full(len(P),eps))
        if cond is None: return b
        out=np.full(len(P),np.inf)
        for w,r,h,ok,q,r0,R in info: out=np.fmin(out,np.where(cond(r,h),q,np.inf))
        return out
    P=rng.uniform(lo,hi,(N,4)); P[:N//3,2]=0.; v=f(P)
    for g in range(G):
        i,j,k=[rng.permutation(N) for _ in range(3)]; B=P[np.argmin(v)]; F=rng.uniform(.4,.9,(N,1)); Q=P+.5*(B-P)*(rng.uniform(size=(N,1))<.6)+F*(P[i]-P[j]); m=rng.uniform(size=(N,4))<.85; Q=np.clip(np.where(m,Q,P),lo,hi); u=f(Q); c=u<v; P[c]=Q[c]; v[c]=u[c]
    t=np.argmin(v); return v[t],P[t],sa
def show(tag,z,eps):
    v,p,sa=z; o=np.ones(1); b,info=gain(np.exp(p[:1]),sa*o,p[1:2],o,p[2:3],p[3:4],eps*o)
    for w,r,h,ok,q,r0,R in info:
        if ok[0] and abs(q[0]-v)<1e-9*max(1,v): print('%s: gain %.4f r+=%.3g a=%+.6f 1-b=%.3g x/x+=%.3g R=%.3g Omega_r=%.6f | M_r/E_c=%.3g S_c/S_r=%.3g T_r/T_c=%.3g Omega_c1=%.4f'%(tag,v,np.exp(p[0]),sa*(1-np.exp(p[1])),np.exp(p[2]),1+np.exp(p[3]),R[0],r['O'][0],r['M'][0]/h['E'][0],h['S'][0]/r['S'][0],r['T'][0]/h['T'][0],sa*h['O1'][0]),flush=True)
t=time.time()
for eps in (.2,.3): show('(a) eps=%.1f'%eps,min((de(eps,s,sa) for sa,s in ((-1,1),(1,2))),key=lambda z:z[0]),eps)
show('(b) eps=0.1',de(.1,5,-1),.1)
for M in (1.,.1): show('(c) eps=0.1, M_r<=%g E_c'%M,min((de(.1,s,sa,lambda r,h:r['M']<=M*h['E']) for sa,s in ((-1,1),(1,2))),key=lambda z:z[0]),.1)
print('%.0fs'%(time.time()-t))
