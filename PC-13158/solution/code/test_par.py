import os
import sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tmlib,tmdlib,numpy as np
rng=np.random.default_rng(0)
for n in (16,17,18):
    c=[1,3]
    while len(c)<=n: c.append(3*c[-1]-c[-2])
    x=rng.standard_normal(c[n]); a=x.copy(); b=x.copy(); t0=time.time(); tmdlib.lib.tmd_open_apply(a,n,0.7,3.3,1); t1=time.time(); tmdlib.lib.tmd_open_apply(b,n,0.7,3.3,8); t2=time.time()
    z=rng.standard_normal(c[n]); zz=z.copy(); tmdlib.lib.tmd_open_apply(zz,n,0.7,3.3,8)
    print('diag open n',n,c[n],'serial/par rel diff',abs(a-b).max()/abs(a).max(),'symmetry',abs(z@b-x@zz)/abs(z@b),'t',round(t1-t0,3),round(t2-t1,3))
for n in (17,18,19):
    p=[1,2]
    while len(p)<=n: p.append(2*p[-1]+p[-2])
    x=rng.standard_normal(p[n]); a=x.copy(); b=x.copy(); tmlib.lib.tm_open_apply(a,n,0.7,1.5,1,0); tmlib.lib.tm_open_apply(b,n,0.7,1.5,8,0); z=rng.standard_normal(p[n]); zz=z.copy(); tmlib.lib.tm_open_apply(zz,n,0.7,1.5,8,0)
    print('row open n',n,p[n],'serial/par',abs(a-b).max()/abs(a).max(),'symmetry',abs(z@b-x@zz)/abs(z@b))
for (L,K) in ((20,0),(20,1)):
    t=tmlib.TM(L,K,1,8); x=rng.standard_normal(t.dim); y=rng.standard_normal(t.dim); tx=t.apply(0.7,3.3,x).copy(); ty=t.apply(0.7,3.3,y).copy(); print('row reduced L',L,'K',K,'symmetry',abs(y@tx-x@ty)/np.linalg.norm(x)/np.linalg.norm(ty)); t.close()
for (N,K,P) in ((18,0,1),(18,0,-1),(18,1,1),(18,1,-1)):
    v=tmdlib.VD(N,K,P,8); x=rng.standard_normal(v.dim); y=rng.standard_normal(v.dim); vx=v.V(0.7,3.3,x).copy(); vy=v.V(0.7,3.3,y).copy(); print('diag reduced N',N,K,P,'symmetry',abs(y@vx-x@vy)/np.linalg.norm(x)/np.linalg.norm(vy)); v.close()
