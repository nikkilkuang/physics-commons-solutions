"""pointwise residual (Einstein frame g=Gam^2 gamma, phi=ln Gam) of  Ric - D_(a X_b) = (3/2) dphi dphi + V(phi) g ,  Lap phi = V'(phi)/3 ; V given by parameters th: V = sum_i c_i exp(-b_i phi) ; purely electric sector, e=1.
j (10,13,P): j[0] phi, j[1:7] g (11,12,13,22,23,33); rows 7-9 unused."""
import os
os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=true intra_op_parallelism_threads=4')
import jax, jax.numpy as jnp, numpy as np
jax.config.update('jax_enable_x64',True)
eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
cs=-2*eps; I6=np.array([[1,2,3],[2,4,5],[3,5,6]])
def V(p,th): return jnp.sum(th[0]*jnp.exp(-th[1]*p))
def dV(p,th): return jnp.sum(-th[1]*th[0]*jnp.exp(-th[1]*p))
def r1(j,U0,dU0,th):
    es=jnp.einsum; G=j[I6]; g=G[:,:,0]; dg=jnp.moveaxis(G[:,:,1:4],2,0); dd=jnp.moveaxis(G[:,:,4:13].reshape(3,3,3,3),(2,3),(0,1))
    cof=jnp.stack([jnp.stack([g[(i+1)%3,(k+1)%3]*g[(i+2)%3,(k+2)%3]-g[(i+1)%3,(k+2)%3]*g[(i+2)%3,(k+1)%3] for i in range(3)]) for k in range(3)])
    det=g[0,0]*cof[0,0]+g[0,1]*cof[1,0]+g[0,2]*cof[2,0]; gi=cof/det
    cg=es('abd,dc->abc',cs,g)
    low=.5*(es('abc->cab',dg)+es('bac->cab',dg)-dg+es('abc->cab',cg)-es('acb->cab',cg)-es('bca->cab',cg)); up=es('cd,dab->cab',gi,low)
    dcg=es('abd,edc->eabc',cs,dg)
    dlow=.5*(es('eabc->ecab',dd)+es('ebac->ecab',dd)-dd+es('eabc->ecab',dcg)-es('eacb->ecab',dcg)-es('ebca->ecab',dcg))
    dup=es('cd,edab->ecab',gi,dlow)-es('cf,efh,hab->ecab',gi,dg,up); U,dU=up,dup
    F=j[0]; f=F[0]; df=F[1:4]; ddf=F[4:13].reshape(3,3)
    Ric=es('aabc->bc',dU)-es('baac->bc',dU)+es('aad,dbc->bc',U,U)-es('abd,dac->bc',U,U)-es('abd,adc->bc',cs,U)
    H=ddf-es('cab,c->ab',U,df); lap=es('ab,ab->',gi,H)
    X=es('ab,cab->c',gi,U-U0); dgi=-es('ac,ecd,db->eab',gi,dg,gi); dX=es('eab,cab->ec',dgi,U-U0)+es('ab,ecab->ec',gi,dU-dU0)
    nX=dX+es('cad,d->ac',U,X); nXl=es('ac,cb->ab',nX,g)
    E=Ric-.5*(nXl+nXl.T)-1.5*jnp.outer(df,df)-V(f,th)*g; EG=lap-dV(f,th)/3
    return jnp.stack([E[0,0],E[0,1],E[0,2],E[1,1],E[1,2],E[2,2],EG,0.*EG,0.*EG,0.*EG]),X
rr=lambda j,U0,dU0,th: r1(j,U0,dU0,th)[0]
_R=jax.jit(jax.vmap(rr,in_axes=(2,3,4,None))); _X=jax.jit(jax.vmap(lambda *a:r1(*a)[1],in_axes=(2,3,4,None)))
def _dj(j,U0,dU0,th): return jax.jacfwd(lambda q: rr(jnp.concatenate([q,j[7:]]),U0,dU0,th))(j[:7])     # (10,7,13)
_J=jax.jit(jax.vmap(_dj,in_axes=(2,3,4,None)))
def res(j,ref,th): return np.asarray(_R(j,ref[0],ref[1],th)).T
def deturck(j,ref,th): return np.asarray(_X(j,ref[0],ref[1],th)).T
def dres2(j,ref,th,chunk=4096):
    N=j.shape[2]; o=np.zeros((10,13,10,N))
    for s in range(0,N,chunk):
        e=min(N,s+chunk); J=np.asarray(_J(j[:,:,s:e],ref[0][...,s:e],ref[1][...,s:e],th)); o[:7,:,:,s:e]=J.transpose(2,3,1,0)
    return o
