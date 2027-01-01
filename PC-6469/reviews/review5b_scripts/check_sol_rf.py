"""R_ab+4g_ab, horizon data, conical defects, Komar charges of stored solutions with my own code (mymetric.py).
usage: check_sol.py N file.npz ..."""
from mymetric import *
import sys,json,time,re,os
D='reviews/review5b_scripts/work/solution/data/'
def rec(fn,kap,O1,O2):
    tag=os.path.basename(fn).split('_')[0]; p=D+tag+'.jsonl'
    if not os.path.exists(p): return None
    L=[json.loads(l) for l in open(p)]; L=[r for r in L if abs(r['kap']/kap-1)<1e-9 and abs(r['O1']/O1-1)<1e-9 and abs(r['O2']-O2)<1e-9]; return L[-1] if L else None
inv2=lambda g:jnp.array([[g[1,1],-g[0,1]],[-g[0,1],g[0,0]]])/(g[0,0]*g[1,1]-g[0,1]**2)
gl=lambda n:(lambda q:((q[0]+1)/2,q[1]/2))(np.polynomial.legendre.leggauss(n))
def gd(f,x0,x1,n=60,grade=True):
    """integral of f over [x0,x1] with Gauss-Legendre after the map x=x0+(x1-x0)(3t^2-2t^3) (clusters nodes at both ends)"""
    t,w=gl(n); X=3*t*t-2*t**3; J=6*t*(1-t); x=x0+(x1-x0)*X; return np.sum(np.array(f(jnp.array(x)))*w*J*(x1-x0))
def ring(fn,N):
    r=MRing(fn); rng=np.random.default_rng(3); rc=rec(fn,r.kap,r.O1,r.O2); yh=r.yh
    print('\n== %s  kappa %.4f O1 %.4f O2 %.3f  a %.4f yh %.3f n (%d,%d,%d) mx %.1f mxo %.1f logv %d'%(os.path.basename(fn),r.kap,r.O1,r.O2,r.a,yh,r.n1,r.n2,r.m,r.mx,r.mxo,r.logv))
    # --- local residual at random points, uniform in the grid variables
    for p in (1,2):
        t,s=rng.uniform(0.01,.99,N),rng.uniform(0.005,.98,N); tau=s/(s+r.mp*(1-s))
        if p==1: x=-1+(r.xc+1)*t/(t+r.mxo*(1-t)); y=yh+tau*(r.sl*x-yh)
        else: u=1-t; x=1-(1-r.xc)*u/(u+r.mx*(1-u)); y=yh+tau*(-1-yh)
        f=jax.jit(jax.vmap(lambda z:local(lambda z:r.metric(z[0],z[1],p),z))); Z=jnp.stack([jnp.array(x),jnp.array(y)],-1); e,R,_=[np.array(v) for v in f(Z)]; q=lambda v:'median %.1e 90%% %.1e max %.1e'%tuple(np.quantile(v,[.5,.9,1.]))
        i=np.argmax(e/R/4); print('   patch %d: |Ric+4g| (frame): %s ;  /(4 max|Riem|): %s ; max|Riem| %.1f..%.1e ; worst at x=%.3f y/yh=%.3f'%(p,q(e),q(e/(4*R)),R.min(),R.max(),x[i],y[i]/yh))
    # --- horizon: area, kappa(x), J by Komar at the horizon and outside
    def area(x,p): 
        def h(x): G=r.metric(x,yh*(1-1e-13),p); g3=G[jnp.ix_(jnp.array([1,2,3]),jnp.array([1,2,3]))]; return jnp.sqrt(jnp.linalg.det(g3))
        return jax.vmap(h)(x)
    S=sum(gd(lambda x:area(x,p),a,b) for p,a,b in ((1,-1,r.xc),(2,r.xc,1)))*(2*pi)**2/4
    def kap(x,p,eps=1e-9):
        # kappa^2 = -lim (grad |K|)^2, |K|^2=-g_tt  (K=d_t null on the horizon), by the derivative normal to the horizon
        def k2(x): z=jnp.array([x,yh*(1-eps)]); G=r.metric(z[0],z[1],p); d=jax.jacfwd(lambda z:r.metric(z[0],z[1],p)[0,0])(z); gi=inv2(G[3:,3:]); return (d@gi@d)/(-4*G[0,0])
        return jnp.sqrt(jax.vmap(k2)(x))
    xs=[np.linspace(-1+1e-6,r.xc,60),np.linspace(r.xc,1-1e-6,60)]; kk=np.concatenate([np.array(kap(jnp.array(x),p)) for p,x in zip((1,2),xs)]); e1=np.abs(kk/r.kap-1)
    def J(i,y0):
        fl=lambda p:(lambda x:jax.vmap(lambda x:komar_density(lambda z:r.metric(z[0],z[1],p),jnp.array([x,y0]),i,4))(x)); return -sum(gd(fl(p),a,b) for p,a,b in ((1,-1,r.xc),(2,r.xc,1)))*(2*pi)**2/(16*pi)
    ys=[yh*(1-1e-9),yh+.25*(-r.sl-yh),yh+.5*(-r.sl-yh),yh+.75*(-r.sl-yh),yh+.9*(-r.sl-yh)]; J1=[J(1,y) for y in ys]; J2=[J(2,y) for y in ys] if r.O2 else [0]*5
    print('   S own %.6f'%S,' stored %.6f'%(rc['S']) if rc else '', ' rel %.1e'%(S/rc['S']-1) if rc else '',' | kappa(x)/kappa-1: max %.1e (stored %.1e)'%(e1.max(),rc['kerr'] if rc else np.nan)); print('   J1 Komar at horizon,1/4,1/2,3/4,0.9:',' '.join('%.6g'%v for v in J1),' stored %.6g'%rc['J1'] if rc else '',' spread %.1e'%(np.ptp(J1)/abs(J1[0])))
    if r.O2: print('   J2 Komar:',' '.join('%.6g'%v for v in J2),' stored %.6g'%rc['J2'] if rc else '',' spread %.1e'%(np.ptp(J2)/abs(J2[0])))
    # --- conical defects: |grad sqrt(g_mm)|^2 on the axes
    def ax(i,x,y,p):
        z=jnp.array([x,y]); g=lambda z:jnp.sqrt(r.metric(z[0],z[1],p)[i,i]); d=jax.jacfwd(g)(z); gi=inv2(r.metric(x,y,p)[3:,3:]); return jnp.sqrt(d@gi@d)
    e=1e-8; tt=np.linspace(0.002,.998,80); y1=yh+tt*(-r.sl*(1-e)-yh); y2=yh+tt*(-1-yh); x3=r.xc+(1-r.xc)*tt
    c=[np.array(jax.vmap(lambda y:ax(2,-1+e,y,1))(jnp.array(y1))),np.array(jax.vmap(lambda y:ax(2,1-e,y,2))(jnp.array(y2))),np.array(jax.vmap(lambda x:ax(1,x,-1-e,2))(jnp.array(x3)))]
    print('   conical defects 2pi/period-1 on outer phi axis, inner phi axis, psi axis: max %.1e %.1e %.1e'%tuple(np.abs(v-1).max() for v in c),' stored axes',rc.get('axes') if rc else '',' xi2 stored',rc['xi2'] if rc else '')
    return r
if __name__=='__main__':
    for fn in sys.argv[2:]: ring(fn,int(sys.argv[1]))
