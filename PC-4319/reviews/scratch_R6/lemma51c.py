import numpy as np, geom_checks_lib as G
rng=np.random.default_rng(5)
for name in ('poly3','octa'):
    P=G.conf(name); d=np.linalg.norm(P[:,None]-P[None],axis=2); sig=np.sum(1/(2*d[0,1:])); beta=min(d[d>0])/8; mmax=(beta/4)**6*sig**2
    for fac in (0.9,1e-3,1e-6):
        out=[]
        for s in (0.5,1.,2.):
            S=G.setup(P,fac*mmax,s); pts=[]
            for a in range(len(P)):
                u=rng.normal(size=(6000,3)); u/=np.linalg.norm(u,axis=1)[:,None]; rad=np.exp(rng.uniform(np.log(4*S['mu']),np.log(.6),6000)); pts.append(S['q'][a]+rad[:,None]*u)
            x=np.concatenate(pts); nx=np.linalg.norm(x,axis=1); rho=np.linalg.norm(x[:,None]-S['q'][None],axis=2); k=(nx<=.5)&(rho.min(1)>=4*S['mu']); x=x[k]
            gs,gt,rho,psi=G.gtilde(S,x); nx=np.linalg.norm(x,axis=1); w=np.minimum(1,S['m']+rho.min(1)); rhs=S['m']/w+(nx+w)**2; q=np.maximum(abs(gs-1),abs(gt-1))/rhs; on=(rho<2*S['r1']).any(1)
            out.append((q.max(),q[on].max(),(S['D']/(nx+w))[on].max()))
        print(name,'m=%.1e'%(fac*mmax),' sup ratio (j=0) for s=.5,1,2: all points',['%.3f'%o[0] for o in out],' on supp chi_a',['%.3f'%o[1] for o in out],' sup D/(|x|+w) on supp chi_a',['%.3f'%o[2] for o in out],'(claim <= 8/3)')
