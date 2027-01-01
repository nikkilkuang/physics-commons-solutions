"""pointwise derivative of u1solver.residual with respect to the jets, by JAX forward differentiation"""
import os
os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=true intra_op_parallelism_threads=6')
import jax, jax.numpy as jnp, numpy as np
jax.config.update('jax_enable_x64',True)
eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
cs=-2*eps; I6=np.array([[1,2,3],[2,4,5],[3,5,6]])
def r1(j,U0,dU0,xi):
    es=jnp.einsum; G=j[I6]; g=G[:,:,0]; dg=jnp.moveaxis(G[:,:,1:4],2,0); dd=jnp.moveaxis(G[:,:,4:13].reshape(3,3,3,3),(2,3),(0,1))
    cof=jnp.stack([jnp.stack([g[(i+1)%3,(k+1)%3]*g[(i+2)%3,(k+2)%3]-g[(i+1)%3,(k+2)%3]*g[(i+2)%3,(k+1)%3] for i in range(3)]) for k in range(3)])
    det=g[0,0]*cof[0,0]+g[0,1]*cof[1,0]+g[0,2]*cof[2,0]; gi=cof/det
    cg=es('abd,dc->abc',cs,g)
    low=.5*(es('abc->cab',dg)+es('bac->cab',dg)-dg+es('abc->cab',cg)-es('acb->cab',cg)-es('bca->cab',cg)); up=es('cd,dab->cab',gi,low)
    dcg=es('abd,edc->eabc',cs,dg)
    dlow=.5*(es('eabc->ecab',dd)+es('ebac->ecab',dd)-dd+es('eabc->ecab',dcg)-es('eacb->ecab',dcg)-es('ebca->ecab',dcg))
    dup=es('cd,edab->ecab',gi,dlow)-es('cf,efh,hab->ecab',gi,dg,up); U,dU=up,dup
    F=j[0]; f=F[0]; df=F[1:4]; ddf=F[4:13].reshape(3,3); A=j[7:10]; a=A[:,0]; da=A[:,1:4].T
    Ric=es('aabc->bc',dU)-es('baac->bc',dU)+es('aad,dbc->bc',U,U)-es('abd,dac->bc',U,U)-es('abd,adc->bc',cs,U)
    H=ddf-es('cab,c->ab',U,df); lap=es('ab,ab->',gi,H); au=gi@a; uu=au@a
    X=es('ab,cab->c',gi,U-U0); dgi=-es('ac,ecd,db->eab',gi,dg,gi); dX=es('eab,cab->ec',dgi,U-U0)+es('ab,ecab->ec',gi,dU-dU0)
    nX=dX+es('cad,d->ac',U,X); nXl=es('ac,cb->ab',nX,g)
    rhs=H/f-jnp.outer(df,df)/(2*f*f)+(1/(2*f*f))*(1+8*xi*xi*uu)*g-6*xi*xi/(f*f)*jnp.outer(a,a)
    E=Ric-.5*(nXl+nXl.T)-rhs; EG=lap+2-2/f*(1+2*xi*xi*uu); dA=da-da.T-es('abc,c->ab',cs,a); cur=.5*es('cab,ab->c',eps,dA)
    EA=cur+2*xi/f*jnp.sqrt(det)*au
    return jnp.stack([E[0,0],E[0,1],E[0,2],E[1,1],E[1,2],E[2,2],EG,EA[0],EA[1],EA[2]])
_J=jax.jit(jax.vmap(jax.jacfwd(r1),in_axes=(2,3,4,None))); _R=jax.jit(jax.vmap(r1,in_axes=(2,3,4,None)))
def dres(j,ref,xi,chunk=4096):
    N=j.shape[2]; o=np.empty((10,13,10,N))
    for s in range(0,N,chunk):
        e=min(N,s+chunk); J=np.asarray(_J(j[:,:,s:e],ref[0][...,s:e],ref[1][...,s:e],xi)); o[...,s:e]=np.moveaxis(J,0,-1).transpose(1,2,0,3)
    return o
def res(j,ref,xi): return np.asarray(_R(j,ref[0],ref[1],xi)).T
# --- faster: full tangents only for values and first derivatives; second derivatives enter linearly
def _low(j01,j2,U0,dU0,xi): return r1(jnp.concatenate([j01,j2],axis=1),U0,dU0,xi)
def r2lin(j2,g,f,xi):
    """part of the residual that is linear in the second derivatives j2 (10,9)"""
    es=jnp.einsum; cof=jnp.stack([jnp.stack([g[(i+1)%3,(k+1)%3]*g[(i+2)%3,(k+2)%3]-g[(i+1)%3,(k+2)%3]*g[(i+2)%3,(k+1)%3] for i in range(3)]) for k in range(3)]); det=g[0,0]*cof[0,0]+g[0,1]*cof[1,0]+g[0,2]*cof[2,0]; gi=cof/det
    dd=jnp.moveaxis(j2[I6].reshape(3,3,3,3),(2,3),(0,1)); dlow=.5*(es('eabc->ecab',dd)+es('ebac->ecab',dd)-dd); dup=es('cd,edab->ecab',gi,dlow)
    Ric=es('aabc->bc',dup)-es('baac->bc',dup); H=j2[0].reshape(3,3); dX=es('ab,ecab->ec',gi,dup); nXl=dX@g; E=Ric-.5*(nXl+nXl.T)-H/f; EG=es('ab,ab->',gi,H)
    return jnp.stack([E[0,0],E[0,1],E[0,2],E[1,1],E[1,2],E[2,2],EG,0.*EG,0.*EG,0.*EG])
def _dj(j,U0,dU0,xi):
    A=jax.jacfwd(_low,argnums=0)(j[:,:4],j[:,4:],U0,dU0,xi)             # (10,10,4)
    g=j[I6][:,:,0]; Bt=jax.jacfwd(lambda q:r2lin(jnp.concatenate([q,jnp.zeros((3,9))]),g,j[0,0],xi))(jnp.zeros((7,9)))   # (10,7,9)
    return jnp.concatenate([A,jnp.concatenate([Bt,jnp.zeros((10,3,9))],axis=1)],axis=2)
_J2=jax.jit(jax.vmap(_dj,in_axes=(2,3,4,None)))
def dres2(j,ref,xi,chunk=4096):
    N=j.shape[2]; o=np.empty((10,13,10,N))
    for s in range(0,N,chunk):
        e=min(N,s+chunk); J=np.asarray(_J2(j[:,:,s:e],ref[0][...,s:e],ref[1][...,s:e],xi)); o[...,s:e]=J.transpose(2,3,1,0)
    return o
