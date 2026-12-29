# third uniform refinement for the input of inputs_test_mild.py (base problem only): is the slow decrease in the transition ring only resolution?
import numpy as np, sys, time, re
import geom as G, solve as S, refine_tests as RT
src=open('inputs_test_mild.py').read().split('par=S.params(); res=[]')[0]; exec(src)
par=S.params(); s2=S.Dom('../out/q2_mesh.npz'); p,t,_=RT.refine(s2.p,s2.t,[]); np.savez('../out/q3_mesh.npz',p=p,t=t); s3=S.Dom('../out/q3_mesh.npz'); t0=time.time()
g=[]
for s in (S.Dom('../out/m1f.npz'),S.Dom('../out/q1_mesh.npz'),s2,s3):
    rho,A,CS=run(s,par,finput(s.p)); g.append((s,RT.nodal_grad(s,rho))); print('nodes',s.n,'t=%.0f'%(time.time()-t0),flush=True)
a=g[0][0]; base=(a.bn>=0.5*np.exp(-2*par.ja))&(a.rn<=G.R/2)
ring=(G.de(a.p)>0.3)&(G.de(a.p)<0.85); core=G.de(a.p)<=0.3
for (x,gx),(y,gy) in zip(g[:-1],g[1:]):
    n=a.n; d=np.hypot(*(gx[:n]-gy[:n]).T); em=np.exp(-G.mu(a.p))
    print('%6d -> %6d: ring max %.4f | near e (d<=0.3, slice metric) max %.4f | D_a without ring and core: max %.4f | on sigma max %.4f'%(x.n,y.n,d[base&ring].max(),(d*em)[base&core].max(),d[base&~ring&~core].max(),d[base&a.sig].max()))
