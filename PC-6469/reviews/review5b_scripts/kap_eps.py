from mymetric import *
inv2=lambda g:jnp.array([[g[1,1],-g[0,1]],[-g[0,1],g[0,0]]])/(g[0,0]*g[1,1]-g[0,1]**2)
for fn in ('X12s_k0.2040_1.0192_1.200','K103k_k0.2308_1.0300_1.200'):
    r=MRing('scratch/keep/'+fn+'.npz'); yh=r.yh; print(fn)
    for eps in (1e-5,1e-6,1e-7,1e-8,1e-9):
        def k2(x,p): z=jnp.array([x,yh*(1-eps)]); G=r.metric(z[0],z[1],p); d=jax.jacfwd(lambda z:r.metric(z[0],z[1],p)[0,0])(z); gi=inv2(G[3:,3:]); return jnp.sqrt((d@gi@d)/(-4*G[0,0]))
        v=np.concatenate([np.array(jax.vmap(lambda x:k2(x,p))(jnp.array(np.linspace(a,b,7)))) for p,a,b in ((1,-1+1e-6,r.xc),(2,r.xc,1-1e-6))]); print('  eps %.0e'%eps,' '.join('%.1e'%e for e in v/r.kap-1))
