"""Where is |Ric+4g| large in the stored Saturns?  Hole patch (4): at THEIR collocation points and at random points, coarse against fine grid."""
import sys,os,numpy as np
from mymetric import *
sys.path.insert(0,'reviews/review5b_scripts/work/solution/code')
from saturnsolve import loadS
K='scratch/keep/'
def med(v): return '%.1e/%.1e/%.1e'%tuple(np.quantile(v,[.5,.9,1.]))
for fn in sys.argv[1:]:
    s=MSat(K+fn); r=loadS(K+fn); uc,um=s.uc,s.um; F=jax.jit(jax.vmap(lambda z:local(lambda z:s.metric(z[0],z[1],4),z)[:2]))
    p=r.g.P[3]; X,Y=np.array(p.X).ravel(),np.array(p.Y).ravel(); ok=(Y>1e-4)&(Y<1-1e-4)&(X>uc*(1+1e-6)); X,Y=X[ok],Y[ok]
    e,R=[np.array(v) for v in F(jnp.stack([jnp.array(X),jnp.array(Y)],-1))]
    rng=np.random.default_rng(5); t=rng.uniform(.02,.98,300); q=rng.uniform(.01,.98,300); u=uc+(um-uc)*q/(q+s.mp4*(1-q)); e2,R2=[np.array(v) for v in F(jnp.stack([jnp.array(u),jnp.array(t)],-1))]
    print('\n%s n %s: patch 4, |Ric+4g| median/90%%/max: collocation points %s, random points %s;  /(4 max Riem): %s, %s'%(fn[:-4],[int(v) for v in s.n],med(e),med(e2),med(e/4/R),med(e2/4/R2)))
    U=(u-uc)/(um-uc)
    print('   random points, median of |Ric+4g| in bins; rows (u-uc)/(um-uc) in 0-.1-.3-.6-1, columns w in 0-.1-.3-.7-.9-1')
    for a,b in ((0,.1),(.1,.3),(.3,.6),(.6,1)): print('   ',' '.join('%8.1e'%np.median(e2[(U>=a)&(U<b)&(t>=c)&(t<d)]) if ((U>=a)&(U<b)&(t>=c)&(t<d)).any() else '    -   ' for c,d in ((0,.1),(.1,.3),(.3,.7),(.7,.9),(.9,1))),flush=True)
