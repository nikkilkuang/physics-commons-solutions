"""Does Ric+4g of the stored Saturns go to zero under refinement?  Frame components at the SAME points on two grids with the same coordinates (a,y_h,u_c,u_m,c)."""
import sys,numpy as np
from mymetric import *
K='scratch/keep/'
def E(g,z): G=g(z); R=riem(g,z); Ric=jnp.einsum('abac->bc',R); F=zamo(G); return F@(Ric+4*G)@F.T
def Kmax(g,z): return local(g,z)[1]
pairs=[('T112_k1.1739_1.1200_0.000','QS112_k1.1739_1.1200_0.000'),('T105_k1.4414_1.0550_0.000','QS105_k1.4414_1.0550_0.000'),('TK112b_k0.8248_1.1200_1.000','QS112b_k0.8248_1.1200_1.000')]
for c,f in pairs:
    a,b=MSat(K+c+'.npz'),MSat(K+f+'.npz'); rng=np.random.default_rng(11); N=250; print('\n%s %s  against  %s %s'%(c,a.n,f,b.n))
    for p in (1,2,3,4):
        t,r=rng.uniform(.02,.98,N),rng.uniform(.02,.97,N); X={1:(-1,a.xc),2:(a.xc,a.xm),3:(a.xm,1)}; top={1:lambda x:a.sl*x,2:lambda x:-1+0*x,3:lambda x:-x/a.xm}
        if p<4: x=X[p][0]+(X[p][1]-X[p][0])*(t if p<3 else 1-(1-t)/((1-t)+a.mx*t)); tau=r/(r+a.mp*(1-r)); y=a.yh+tau*(top[p](x)-a.yh)
        else: x,y=a.uc+(a.um-a.uc)*r/(r+a.mp4*(1-r)),t
        Z=jnp.stack([jnp.array(x),jnp.array(y)],-1); ea,eb=[np.array(jax.jit(jax.vmap(lambda z,s=s:E(lambda z:s.metric(z[0],z[1],p),z)))(Z)) for s in (a,b)]
        rm=lambda e:np.sqrt((e**2).sum((1,2))); q=lambda v:'%.1e/%.1e/%.1e'%tuple(np.quantile(v,[.5,.9,1.])); cor=np.median((ea*eb).sum((1,2))/(rm(ea)*rm(eb)))
        m=np.median(np.abs(eb),0); i,j=np.unravel_index(m.argmax(),m.shape); nm=['t','psi','phi','x/u','y/w']
        print('  patch %d: |E| (Frobenius, median/90%%/max): coarse %s, fine %s, ratio of medians %.2f; correlation coarse-fine (median cosine) %.2f; largest fine component: %s%s %.1e'%(p,q(rm(ea)),q(rm(eb)),np.median(rm(eb))/np.median(rm(ea)),cor,nm[i],nm[j],m[i,j]),flush=True)
