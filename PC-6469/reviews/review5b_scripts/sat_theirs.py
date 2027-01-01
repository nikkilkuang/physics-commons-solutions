"""Ric+4g of stored Saturns in patches 3 and 4 with THEIR curvature code and frame (saturngeom.py, check_local.py; from my copy), on two grids, against my own values at the same points."""
import sys,os,numpy as np
W='reviews/review5b_scripts/work/solution/code'; sys.path.insert(0,W)
from saturnsolve import loadS,interp,rinv,sg,ACT
from check_local import frame as fr
import jax,jax.numpy as jnp
import mymetric as mm
K='scratch/keep/'
def E_mine(g,z): G=g(z); R=mm.riem(g,z); Ric=jnp.einsum('abac->bc',R); return G,Ric+4*G
for fn in sys.argv[1:]:
    r=loadS(K+fn); s=mm.MSat(K+fn); g=r.g; act=jnp.array(ACT[r.spin]); up=lambda ja:jnp.zeros((9,6)).at[act].set(ja); rng=np.random.default_rng(4); N=120
    for k in (2,3):
        p=g.P[k]; met=sg.smetric if k<3 else sg.pmetric; f=jax.jit(jax.vmap(lambda j,x,y,par:tuple(sg.tensors_m(met,up(j),up(j),x,y,par)[:2]),(0,0,0,None)))
        a=rng.uniform(.02,.98,N); t=rng.uniform(.02,.97,N); A,B=interp(p.sx,a),interp(p.s,rinv(t,p.mp)); j=np.stack([np.einsum('ki,fij,kj->kf',A,(r.u[k]@d.T).reshape(r.nf,p.nx,p.nt),B) for d in p.D],-1)
        if k<3: x=p.x0+(p.x1-p.x0)*a; y=g.yh+t*(p.top[0]+p.top[1]*x-g.yh)
        else: x,y=g.uc+(g.um-g.uc)*t,a
        G,E=[np.array(v) for v in f(jnp.array(j),jnp.array(x),jnp.array(y),r.par)]; e=np.abs(fr(G,E)).max((1,2))
        G2,E2=[np.array(v) for v in jax.jit(jax.vmap(lambda z:E_mine(lambda z:s.metric(z[0],z[1],k+1),z)))(jnp.stack([jnp.array(x),jnp.array(y)],-1))]; e2=np.abs(fr(G2,E2)).max((1,2))
        q=lambda v:'%.2e/%.2e/%.2e'%tuple(np.quantile(v,[.5,.9,1.])); print('%s patch %d: |Ric+4g| median/90%%/max, their code %s, mine %s; largest relative difference of the metric %.1e, median |E_theirs-E_mine| (frame) %.1e'%(fn[:-4],k+1,q(e),q(e2),np.abs(G-G2).max()/np.abs(G).max(),np.median(np.abs(fr(G,E-E2)).max((1,2)))),flush=True)
