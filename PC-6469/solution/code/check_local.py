"""Local test of stored solutions: R_ab+4 g_ab (without any DeTurck term) in an orthonormal frame at random points that are not grid points.  E = largest frame component, K = largest frame component of the Riemann tensor at the same point (K=1 in AdS, where E would be 4 without the cosmological term).
Printed: median, 90 % quantile and maximum of the relative residual E/(4K), its median over the points in the inner tenth of the radial interval (next to a horizon), E/4 (residual relative to the size of R_ab itself): median in
every patch (rings: 1 outside, 2 inside of the ring; Saturns: 1-3 around the ring, 4 around the hole), and the median and maximum of K.
usage: check_local.py FILE.npz [FILE.npz ...]     (rings: ringsolve.py; Saturns are recognised by the entry u3; LOGV is set from the file)"""
import sys,os,numpy as np
def frame(g,E):
    """components in the frame obtained by Gram-Schmidt in the order psi, phi, x, y, t"""
    p=[1,2,3,4,0]; g=g[:,p][:,:,p]; E=E[:,p][:,:,p]; L=np.zeros_like(g); s=np.array([1,1,1,1,-1.])
    for j in range(5):
        d=g[:,j,j]-np.einsum('nk,nk,k->n',L[:,j,:j],L[:,j,:j],s[:j]); L[:,j,j]=np.sqrt(np.abs(d))
        for i in range(j+1,5): L[:,i,j]=(g[:,i,j]-np.einsum('nk,nk,k->n',L[:,i,:j],L[:,j,:j],s[:j]))/(L[:,j,j]*s[j])
    Li=np.linalg.inv(L); return np.einsum('nia,nab,njb->nij',Li,E,Li)
def riemann(rg,jnp,gf):
    """R_abcd of the metric function gf(d)"""
    g,gi,dg,G,dG=rg.curv(gf); R=jnp.einsum('adbc->abcd',dG)-jnp.einsum('acbd->abcd',dG)+jnp.einsum('ace,edb->abcd',G,G)-jnp.einsum('ade,ecb->abcd',G,G); return jnp.einsum('ae,ebcd->abcd',g,R)
def frame4(g,R):
    """frame components of R_abcd: the tensor is transformed pairwise with frame()"""
    n=len(g); A=np.stack([np.stack([frame(g,R[:,:,:,c,d].transpose(0,1,2)) for d in range(5)],-1) for c in range(5)],-2); B=np.stack([np.stack([frame(g,A[:,a,b]) for b in range(5)],1) for a in range(5)],1); return B
def ring(fn,npt,rng):
    from ringsolve import Ring,interp,rg,ACT,report; import jax,jax.numpy as jnp
    r=Ring.load(fn); g=r.g; act=jnp.array(ACT[r.spin]); up=lambda ja:jnp.zeros((9,6)).at[act].set(ja); f=jax.jit(jax.vmap(lambda j,x,y,par:(lambda t:(t[0],t[1]))(rg.tensors(up(j),up(j),x,y,par))+(riemann(rg,jnp,lambda d:rg.metric(rg.dec(rg.qloc(up(j),d)),x+d[0],y+d[1],par)),),(0,0,0,None))); out=[]
    for u,D,n,q,xs,tn,kind in ((r.u1,g.D1,g.n1,g.x1,(-1,g.xc),g.It1,0),(r.u2,g.D2,g.n2,g.x2,(g.xc,1),g.It2,1)):
        x=rng.uniform(*xs,npt); t=rng.uniform(0,1,npt)**1.5*.97; top=(1+g.a**2)/(1-g.a**2)*x if kind==0 else -1+0*x; y=g.yh+t*(top-g.yh); A,B=interp(q,x),tn(t); j=np.stack([np.einsum('ki,fij,kj->kf',A,(u@d.T).reshape(r.nf,n,g.m),B) for d in D],-1); G,E,Rm=[np.array(v) for v in f(jnp.array(j),jnp.array(x),jnp.array(y),r.par)]; out.append((t,np.abs(frame(G,E)).max((1,2)),np.abs(frame4(G,Rm)).max((1,2,3,4))))
    return report(r),*(np.concatenate([o[i] for o in out]) for i in range(3))
def saturn(fn,npt,rng):
    from saturnsolve import loadS,interp,rinv,sg,ACT,reportS; import jax,jax.numpy as jnp
    r=loadS(fn); g=r.g; act=jnp.array(ACT[r.spin]); up=lambda ja:jnp.zeros((9,6)).at[act].set(ja); out=[]
    for k,p in enumerate(g.P):
        met=sg.smetric if k<3 else sg.pmetric; f=jax.jit(jax.vmap(lambda j,x,y,par:tuple(sg.tensors_m(met,up(j),up(j),x,y,par)[:2])+(riemann(sg,jnp,lambda d:met(sg.qloc(up(j),d),x+d[0],y+d[1],par)),),(0,0,0,None))); s=rng.uniform(0,1,npt); t=rng.uniform(0,1,npt)**1.5*.97; A,B=interp(p.sx,s),interp(p.s,rinv(t,p.mp)); j=np.stack([np.einsum('ki,fij,kj->kf',A,(r.u[k]@d.T).reshape(r.nf,p.nx,p.nt),B) for d in p.D],-1)
        if k<3: x=p.x0+(p.x1-p.x0)*s; y=g.yh+t*(p.top[0]+p.top[1]*x-g.yh)
        else: x,y=g.uc+(g.um-g.uc)*t,s
        G,E,Rm=[np.array(v) for v in f(jnp.array(j),jnp.array(x),jnp.array(y),r.par)]; out.append((t,np.abs(frame(G,E)).max((1,2)),np.abs(frame4(G,Rm)).max((1,2,3,4))))
    return reportS(r).split('|')[0],*(np.concatenate([o[i] for o in out]) for i in range(3))
if __name__=='__main__':
    rng=np.random.default_rng(1); print('| solution | κ | Ω₁ | Ω₂ | E/4K: median | 90 % | max | median next to the horizon | E/4: median in the patches | K: median, max |',flush=True)
    for fn in sys.argv[1:]:
        z=np.load(fn); sat='u3' in z.files; lv='0' if sat else str(int(z['logv']) if 'logv' in z.files else 0)
        if os.environ.get('LOGV','0')!=lv: os.system('LOGV=%s %s %s %s | tail -n +2'%(lv,sys.executable,os.path.abspath(__file__),fn)); continue
        rep,t,E,K=(saturn if sat else ring)(fn,400,rng); h=t<.1; e=E/(4*K); print('| %s | %.4f | %.4f | %.2f | %.1e | %.1e | %.1e | %.1e | %s | %.3g, %.3g |'%(os.path.basename(fn)[:-4],z['kap'],z['O1'],z['O2'],np.median(e),np.quantile(e,.9),e.max(),np.median(e[h]),', '.join('%.1e'%(np.median(v)/4) for v in E.reshape(-1,400)),np.median(K),K.max()),flush=True)
