"""high-resolution approximate solution of the truncated system. usage: mkbar.py start.npz K1 K2 ... out_tag"""
import sys,time,numpy as np
from capt import *
d=np.load(sys.argv[1]); p,q,K0=int(d['p']),int(d['q']),int(d['K']); Sp=Capt(p,q,K0); u=d['u']; tag=sys.argv[-1]
for K in map(int,sys.argv[2:-1]):
    t0=time.time(); S=Capt(p,q,K); u=embed(Sp,u,S); u=newton(S,u,it=6,verbose=False,tol=1e-13); Sp=S; I=S.info(u); r=S.res(u)
    print(tag,'K',K,'n',S.n,{a:'%.13g'%I[a] for a in ('res2','P2pi','vol','Gav','rmax')},'|proj res| %.1e'%np.linalg.norm(r),'mu %.1e'%S.mu_,'tail %.1e'%abs(u[S.kv>=K-1]).max(),'t %.0f'%(time.time()-t0)); sys.stdout.flush()
    np.savez('bar_%s_K%d.npz'%(tag,K),u=u,p=p,q=q,K=K,bt=0.0,bs=0.0)
