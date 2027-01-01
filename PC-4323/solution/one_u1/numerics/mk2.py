"""high-level approximate solution for n=2 by a quasi-Newton iteration: inverse Jacobian on the modes k<=K0, -1/mu on the rest.   usage: mk2.py start.npz K0 K1 K2 ... tag"""
import sys,time,numpy as np
from capt import *
d=np.load(sys.argv[1]); p,q,Ks=int(d['p']),int(d['q']),int(d['K']); K0=int(sys.argv[2]); tag=sys.argv[-1]; t0=time.time()
S0=Capt(p,q,Ks); u=d['u']; SB=Capt(p,q,K0); ub=embed(S0,u,SB); ub=newton(SB,ub,it=6,verbose=False,tol=1e-13); M=SB.Minv; print('base K0',K0,'n',SB.n,{a:'%.12g'%SB.info(ub)[a] for a in ('res2','vol','rmax','Gmin','Gmax','smin','smax','tmin','tmax')},'t %.0f'%(time.time()-t0)); sys.stdout.flush()
Sp,u=SB,ub
for K in map(int,sys.argv[3:-1]):
    S=Capt(p,q,K); u=embed(Sp,u,S); idx=np.zeros(SB.n,int)
    for c in range(3):
        for j,s in SB.sl[c].items(): idx[s]=np.arange(S.sl[c][j].start,S.sl[c][j].start+s.stop-s.start)
    tail=np.ones(S.n,bool); tail[idx]=False
    for it in range(60):
        r=S.res(u); dl=np.zeros(S.n); dd=M@np.r_[-r[idx],0.]; dl[idx]=dd[:-1]; dl[tail]=r[tail]/S.muv[tail]; mu=dd[-1]; nd=np.linalg.norm(dl); u=u+dl
        if it%4==0: print('   K',K,'it',it,'|r| %.2e step %.2e mu %.1e'%(np.linalg.norm(r),nd,mu),'t %.0f'%(time.time()-t0)); sys.stdout.flush()
        if nd<1e-13: break
    I=S.info(u); print(tag,'K',K,'n',S.n,{a:'%.13g'%I[a] for a in ('res2','maxres','P2pi','vol','Gav','rmax')},'|proj res| %.1e'%np.linalg.norm(S.res(u)),'tail %.1e'%abs(u[S.kv>=K-1]).max(),'t %.0f'%(time.time()-t0)); sys.stdout.flush()
    np.savez('bar_%s_K%d.npz'%(tag,K),u=u,p=p,q=q,K=K,bt=0.0,bs=0.0); Sp=S
