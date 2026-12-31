import time
from mpfield import *
from skel import *; from solve import *
S=Skel([-1,0,1],[2,1,2.2],0.15,0.15)
M=lambda v:[mpfr(float(t)) for t in v]
par=S.par0
f=F(M(par[0:3]),M(par[3:6]),M(par[6:9]),M(par[9:12]),M(par[12:18]),M(par[18:27]))
t0=time.time()
V={n:newton_vertex(f,(mpfr(S.v0[n][0]),mpfr(S.v0[n][1]))) for n in NAMES}
a=('S1','M');k=AI[a];pt=(mpfr(S.secx[k]),mpfr(S.secy[k]))
z=manifold(f,V['S1'],'u',pt);print('manifold',time.time()-t0);t0=time.time()
e=flow(f,z,1,[(pt[0],pt[1]-1,pt[1]+1)],1);print('flow',time.time()-t0,e)
z=manifold(f,V['M'],'s',pt);e2=flow(f,z,-1,[(pt[0],pt[1]-1,pt[1]+1)],1);print(float(e[0][1]-e2[0][1]))
