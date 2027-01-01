"""Black Saturns: field equations, common kappa and null generator on both horizons, S and J of both components, conical defects, with my own code."""
from mymetric import *
import sys,json,os
D='scratch/review5/solution/data/'
inv2=lambda g:jnp.array([[g[1,1],-g[0,1]],[-g[0,1],g[0,0]]])/(g[0,0]*g[1,1]-g[0,1]**2)
def gln(n): t,w=np.polynomial.legendre.leggauss(n); return (t+1)/2,w/2
def quad(f,a,b,n=50): t,w=gln(n); X=3*t*t-2*t**3; J=6*t*(1-t); return float(np.sum(np.array(f(jnp.array(a+(b-a)*X)))*w*J*(b-a)))
def sat(fn,N):
    s=MSat(fn); tag=os.path.basename(fn).split('_')[0]; L=[json.loads(l) for l in open(D+tag+'.jsonl')]; L=[r for r in L if abs(r['kap']/s.kap-1)<1e-9 and abs(r['O1']/s.O1-1)<1e-9]; rc=L[-1]; rng=np.random.default_rng(1); yh,uc,um=s.yh,s.uc,s.um
    print('\n== %s kappa %.4f O1 %.4f O2 %.3f  a %.4f yh %.3f uc %.4f um %.4f n %s mx %.1f mxp %.1f'%(os.path.basename(fn),s.kap,s.O1,s.O2,s.a,yh,uc,um,s.n,s.mx,s.mxp))
    X={1:(-1,s.xc),2:(s.xc,s.xm),3:(s.xm,1)}; top={1:lambda x:s.sl*x,2:lambda x:-1+0*x,3:lambda x:-x/s.xm}; dtop={1:s.sl,2:0.,3:-1/s.xm}
    for p in (1,2,3,4):
        t,r=rng.uniform(.01,.99,N),rng.uniform(.005,.98,N)
        if p<4: x=X[p][0]+(X[p][1]-X[p][0])*(t if p<3 else 1-(1-t)/((1-t)+s.mx*t)); tau=r/(r+s.mp*(1-r)); y=yh+tau*(top[p](x)-yh)
        else: u=uc+(um-uc)*r/(r+s.mp4*(1-r)); x,y=u,t
        e,R,_=[np.array(v) for v in jax.jit(jax.vmap(lambda z:local(lambda z:s.metric(z[0],z[1],p),z)))(jnp.stack([jnp.array(x),jnp.array(y)],-1))]; q=lambda v:'median %.1e 90%% %.1e max %.1e'%tuple(np.quantile(v,[.5,.9,1.])); print('   patch %d: |Ric+4g|: %s;  /(4max|Riem|): %s'%(p,q(e),q(e/4/R)))
    # horizons
    I3=jnp.array([1,2,3]); I4=jnp.array([1,2,4])
    Sr=sum(quad(lambda x:jax.vmap(lambda x:jnp.sqrt(jnp.linalg.det(s.metric(x,yh*(1-1e-13),p)[jnp.ix_(I3,I3)])))(x),*X[p]) for p in (1,2,3))*(2*pi)**2/4
    Sc=quad(lambda w:jax.vmap(lambda w:jnp.sqrt(jnp.linalg.det(s.metric(uc*(1+1e-13),w,4)[jnp.ix_(I4,I4)])))(w),0,1)*(2*pi)**2/4
    def kap(p,x,y): z=jnp.array([x,y]); g=lambda z:s.metric(z[0],z[1],p); G=g(z); d=jax.jacfwd(lambda z:g(z)[0,0])(z); return jnp.sqrt((d@inv2(G[3:,3:])@d)/(-4*G[0,0]))
    kr=np.concatenate([np.array(jax.vmap(lambda x:kap(p,x,yh*(1-1e-9)))(jnp.array(np.linspace(X[p][0]+1e-6,X[p][1]-1e-6,40)))) for p in (1,2,3)]); kc=np.array(jax.vmap(lambda w:kap(4,uc*(1+1e-9),w))(jnp.array(np.linspace(1e-6,1-1e-6,60))))
    gtt=[float(s.metric(.5*(X[p][0]+X[p][1]),yh*(1-1e-9),p)[0,0]) for p in (1,2,3)]+[float(s.metric(uc*(1+1e-9),.5,4)[0,0])]
    def flux_ring(i,tau):
        def f(p):
            def g(x): y=yh+tau*(top[p](x)-yh); z=jnp.array([x,y]); m=lambda z:s.metric(z[0],z[1],p); return komar_density(m,z,i,4)-tau*dtop[p]*komar_density(m,z,i,3)
            return lambda x:jax.vmap(g)(x)
        return -sum(quad(f(p),*X[p]) for p in (1,2,3))*(2*pi)**2/(16*pi)
    def flux_hole(i,u): return sum([quad(lambda w:jax.vmap(lambda w:komar_density(lambda z:s.metric(z[0],z[1],4),jnp.array([u,w]),i,3))(w),0,1)])*(2*pi)**2/(16*pi)
    f=lambda v:' '.join('%.6g'%x for x in v)
    print('   S ring %.6g stored %.6g (%.0e); S hole %.6g stored %.6g (%.0e)'%(Sr,rc['Sr'],Sr/rc['Sr']-1,Sc,rc['Sc'],Sc/rc['Sc']-1)); print('   kappa/kappa_input-1: ring %.1e..%.1e, hole %.1e..%.1e (stored max %.1e); g_tt at 1e-9 from the horizons: %s'%((kr/s.kap-1).min(),(kr/s.kap-1).max(),(kc/s.kap-1).min(),(kc/s.kap-1).max(),rc['kerr'],f(gtt)))
    print('   J1 ring, Komar on tau=0,.3,.6,.9:',f([flux_ring(1,t) for t in (1e-9,.3,.6,.9)]),' stored %.6g'%rc['J1r'],';  J1 hole at u=uc, mid, um:',f([flux_hole(1,u) for u in (uc*(1+1e-9),.5*(uc+um),um*(1-1e-9))]),' stored %.6g'%rc['J1c'])
    if s.O2: print('   J2 ring:',f([flux_ring(2,t) for t in (1e-9,.3,.6,.9)]),' stored %.6g'%rc['J2r'],';  J2 hole:',f([flux_hole(2,u) for u in (uc*(1+1e-9),.5*(uc+um),um*(1-1e-9))]),' stored %.6g'%rc['J2c'])
    tt=np.linspace(0,1,60); q=lambda p,x,y:np.array(jax.vmap(lambda x,y:s.q(x,y,p))(jnp.array(x),jnp.array(y))); a=q(1,-1+0*tt,yh+tt*(-s.sl-yh)); b=q(3,1+0*tt,yh+tt*(-1/s.xm-yh)); x2=np.linspace(s.xc,s.xm,61)[1:]; c=q(2,x2,-1+0*x2); H=np.array(jax.vmap(lambda x:s.Hr(x,-1.))(jnp.array(x2))); u=uc+tt*(um-uc); d0,d1=q(4,u,0*u),q(4,u,0*u+1)
    print('   conical defects: outer phi axis %.1e, inner phi axis (ring side) %.1e, psi axis %.1e, hole: w=0 %.1e, w=1 %.1e   stored %s'%(np.abs(a[:,3]/a[:,4]-1).max(),np.abs(b[:,3]/b[:,4]-1).max(),np.abs(c[:,2]/(H*c[:,1])-1).max(),np.abs(d0[:,3]/d0[:,1]-1).max(),np.abs(d1[:,3]/d1[:,4]-1).max(),rc.get('axes')))
for fn in sys.argv[2:]: sat(fn,int(sys.argv[1]))
