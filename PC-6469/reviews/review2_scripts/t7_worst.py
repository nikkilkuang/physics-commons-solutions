"""T7: worst case of (S*-S_c-S_r)/S_r at fixed eps, own optimiser (DE/best-to-rand with restarts), chi=0; plus corner limit"""
import numpy as np, sys, time
from t6_scan import gain
np.seterr(all='ignore'); 
def run(eps,seed,sa,N=160,G=45):
    rng=np.random.default_rng(seed); lo=np.array([np.log(1e-3),np.log(1e-7),np.log(1e-7),np.log(1e-3)]); hi=np.array([np.log(1e2),-1e-6,0.,np.log(1e9)])
    f=lambda P:gain(np.exp(P[:,0]),np.full(len(P),float(sa)),P[:,1],np.ones(len(P)),P[:,2],P[:,3],np.full(len(P),eps))[0]
    P=rng.uniform(lo,hi,(N,4)); P[:N//3,2]=0.; v=f(P)
    for g in range(G):
        i,j,k=[rng.permutation(N) for _ in range(3)]; B=P[np.argmin(v)]; F=rng.uniform(.4,.9,(N,1)); Q=P+.5*(B-P)*(rng.uniform(size=(N,1))<.6)+F*(P[i]-P[j]); m=rng.uniform(size=(N,4))<.85; Q=np.clip(np.where(m,Q,P),lo,hi); u=f(Q); c=u<v; P[c]=Q[c]; v[c]=u[c]
    t=np.argmin(v); return v[t],P[t]
if __name__=='__main__':
    t0=time.time()
    for eps,txt in ((.03,6.4),(.1,2.75),(.2,.88),(.3,.25)):
        res=[]
        for sa in (-1,1):
            for s in range(3): res.append((*run(eps,10*s+(sa>0),sa),sa))
        v,p,sa=min(res,key=lambda z:z[0]); print('eps=%.2f text %.2f: found min gain %.4f at r+=%.3g a=%+.7f 1-b=%.3g x/x+ -1=%.3g | 3/(8eps)-1=%.4f ; best per sign: %s  (%.0fs)'%(eps,txt,v,np.exp(p[0]),sa*(1-np.exp(p[1])),np.exp(p[2]),np.exp(p[3]),3/(8*eps)-1,{sg:round(min(z[0] for z in res if z[2]==sg),4) for sg in (-1,1)},time.time()-t0),flush=True)
