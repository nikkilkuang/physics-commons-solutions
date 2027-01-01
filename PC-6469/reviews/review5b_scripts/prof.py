from mymetric import *
import sys
for fn in sys.argv[1:]:
    r=MRing(fn); yh=r.yh; print(fn.split('/')[-1],'yh',yh,'sl',r.sl,'xc',r.xc)
    f=jax.jit(jax.vmap(lambda y:r.q(-1.0+1e-12,y,1))); tt=np.array([0,.001,.002,.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,.98,.99,.995,.998,.999,1.]); y=yh+tt*(-r.sl-yh); q=np.array(f(jnp.array(y))); print('outer axis tt: B/P2-1'); print(' '.join('%.3g:%.1e'%(t,v) for t,v in zip(tt,q[:,3]/q[:,4]-1)))
    f=jax.jit(jax.vmap(lambda y:r.q(1.0-1e-12,y,2))); y=yh+tt*(-1-yh); q=np.array(f(jnp.array(y))); print('inner axis: B/P2-1'); print(' '.join('%.3g:%.1e'%(t,v) for t,v in zip(tt,q[:,3]/q[:,4]-1)))
    f=jax.jit(jax.vmap(lambda x:r.q(x,-1.0,2))); x=r.xc+tt*(1-r.xc); q=np.array(f(jnp.array(x))); H=np.array(jax.vmap(lambda x:r.H(x,-1.0))(jnp.array(x))); print('psi axis: A/(H P1)-1'); print(' '.join('%.3g:%.1e'%(t,v) for t,v in zip(tt,q[:,2]/(H*q[:,1])-1)))
    for p,(a,b) in ((1,(-1,r.xc)),(2,(r.xc,1))):
        x=np.linspace(a,b,15); q=np.array(jax.vmap(lambda x:r.q(x,yh,p))(jnp.array(x))); a2=r.a**2; W=x*(1+a2)-yh*(1-a2); V=x*(1-a2)-yh*(1+a2); dH=np.array(jax.vmap(jax.grad(lambda y,x:r.H(x,y)),(None,0))(yh,jnp.array(x))); k=V*dH*np.sqrt(q[:,0]*(yh*yh-1)/q[:,2])/(4*r.a); print('kappa(x)/kappa-1 patch',p,' '.join('%.3f:%.1e'%(u,v) for u,v in zip(x,np.abs(k)/r.kap-1)))
