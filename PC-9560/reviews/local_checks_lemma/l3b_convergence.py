"""Convergence study for the test l3 'a' (genus 1, two holes, interior saddles): is |J - int(L3)| a discretisation error?"""
import os,sys
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')
sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np, time
from sem import Surf,trigw
from l3_topology import J_and_I3
eps_list=(1.,.3,.1)          # zeros of Dv are NOT resolved specially here; compare l3c (graded meshes)
nx,ny,holes=2,1,{(0,0):.2,(1,0):.15}
w=trigw(np.random.default_rng(1),nx,ny,.5)
for (p,nxi,etab) in ((6,2,(0,.2,.5,1.)),(8,2,(0,.2,.5,1.)),(8,4,(0,.12,.3,.5,.75,1.))):   # (p=10, 200 elements needs 75 s and was run once: see the report)
    t0=time.time(); S=Surf(nx,ny,holes,w,p=p,nxi=nxi,etab=etab); S.holes=holes; dn1,dn2=S.nodes_hole((0,0)),S.nodes_hole((1,0)); dn=np.r_[dn1,dn2]; dv=np.r_[0*dn1,.45+0*dn2]; s=f'p={p:2d} el={S.ne:4d} N={S.N:6d}'
    for eps,v in S.solve(dn,dv,eps_list):
        r=J_and_I3(S,v,eps,.45,3); s+=f" | eps={eps}: J={r['J']:+.6f} I3={r['I3']:+.6f} diff={r['J']-r['I3']:+.1e}"
    print(s,f'({time.time()-t0:.1f}s)',flush=True)
