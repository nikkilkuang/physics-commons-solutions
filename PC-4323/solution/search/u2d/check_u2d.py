"""Independent check of the stored solutions near the turning points (st/turn_*.npz); numerical, not used in any proof.
The grid values of v, phi, u are expanded in Chebyshev polynomials times cosines (own code; of the solver only the definition of the grid is used). The metric g = V^2 da^2 + e^{2u}(dx^2+dy^2), V = (1-r^2)v, is inserted into
Ric(g) = (3/2) dphi dphi + V_1 g ,  Lap phi = Q ,  V_1 = (b z^3-3 z^b)/(2(b-3)) ,  Q = b(z^b-z^3)/(2(b-3)) ,  z = e^{-phi} ,   at random points; the Ricci tensor comes from the three-dimensional metric by automatic differentiation, without the reduced equations.
Every file has three consecutive solutions of a branch: b must be smallest at the middle one while min Gamma decreases, so the branch turns back there.
Criterion: at every point the residual is divided by |Ric| at the same point (|Ric| varies by several orders of magnitude); the median of this ratio over 200 random points must be below 2e-3 and the largest value below 4e-2.
Controls, for the middle state: with b+0.01 instead of b the median must be at least 5 times larger; if phi is changed by 0.01 (27/4) r^2 (1-r^2)^2 (at most 0.01) the criterion must fail. The 2009 family, Gamma = (a x+(1-x)/a)^2 with x = |z_2|^2, solves the equations for b = 4 and not for b = 4.01.
usage: check_u2d.py [files]     (default: for every branch the file with the finer grid; last line ALL OK, exit status 0)"""
import sys,os,glob; os.environ.setdefault('JAX_PLATFORMS','cpu')
import numpy as np, jax, jax.numpy as jnp; jax.config.update('jax_enable_x64',True); H=os.path.dirname(os.path.abspath(__file__)); ok=[]
def test(c,t): ok.append(bool(c)); print('%-6s %s'%('ok' if c else 'FAILED',t),flush=True)
def residual(g,p,b,X):
    """at the point X: largest component (orthonormal frame) of Ric-(3/2)dp dp-V_1 g and of Lap p-Q, and of Ric"""
    def Gam(X): d=jnp.moveaxis(jax.jacfwd(g)(X),2,0); L=.5*(jnp.einsum('ijk->kij',d)+jnp.einsum('jik->kij',d)-d); return jnp.linalg.solve(g(X),L.reshape(3,9)).reshape(3,3,3)      # Gamma^k_ij
    G=Gam(X); dG=jnp.moveaxis(jax.jacfwd(Gam)(X),3,0); R=jnp.einsum('kkij->ij',dG)-jnp.einsum('jkki->ij',dG)+jnp.einsum('kkl,lij->ij',G,G)-jnp.einsum('kjl,lki->ij',G,G)
    g0=g(X); dp=jax.grad(p)(X); hp=jax.hessian(p)(X)-jnp.einsum('kij,k->ij',G,dp); z=jnp.exp(-p(X)); V1=(b*z**3-3*z**b)/(2*(b-3)); Q=b*(z**b-z**3)/(2*(b-3)); e=jnp.linalg.inv(jnp.linalg.cholesky(g0)); f=lambda T: jnp.abs(e@T@e.T).max()
    return jnp.maximum(f(R-1.5*jnp.outer(dp,dp)-V1*g0),jnp.abs(jnp.trace(e@hp@e.T)-Q)),f(R)
class Solution:
    """fields from the grid values: nodes s_i = (1+cos(2 pi i/(2 Nr-1)))/2, r = r(s), and psi_j = (j+1/2) pi/(n Na), psi = psi(angle)"""
    def __init__(S,d,k):
        S.n,S.Nr,S.Na,S.kap,S.lam,S.b=int(d['n']),int(d['Nr']),int(d['Na']),float(d['kap']),float(d['lam']),float(d['b'][k]); S.pk=[tuple(p) for p in d['pk']]; N=S.Nr*S.Na; t=2*np.pi*np.arange(S.Nr)/(2*S.Nr-1); y=(np.arange(S.Na)+.5)*np.pi/S.Na
        A,C=np.linalg.inv(np.cos(np.outer(t,np.arange(S.Nr)))),np.linalg.inv(np.cos(np.outer(y,np.arange(S.Na)))); S.c=[jnp.array(A@d['U'][k][i*N:(i+1)*N].reshape(S.Nr,S.Na)@C.T) for i in range(3)]
    def psi(S,f):
        """0 <= f <= pi/n -> [0,pi/n]"""
        if not S.pk: return 2/S.n*jnp.arctan2(S.lam*jnp.sin(S.n*f/2),jnp.cos(S.n*f/2))
        L=[(a,c,q) for a,c,q in S.pk if abs(np.sin(a))<1e-9]+[(e*a,c/2,q) for a,c,q in S.pk if abs(np.sin(a))>=1e-9 for e in (1,-1)]; P=lambda f: (1-sum(p[1] for p in S.pk))*f+sum(c*2*jnp.arctan2((1+q)*jnp.sin((f-a)/2),(1-q)*jnp.cos((f-a)/2)) for a,c,q in L)
        return P(f)-P(0.)
    def fields(S,x,y):
        """v, phi, u"""
        r=jnp.sqrt(x*x+y*y); s=r if not S.kap else 1-(1-r)*(1+S.kap)/(1+S.kap-r); w=S.psi(jnp.arccos(jnp.cos(S.n*jnp.arctan2(y,x)))/S.n)*S.n; T=jnp.cos(jnp.arccos(2*s-1)*jnp.arange(S.Nr)); K=jnp.cos(w*jnp.arange(S.Na)); return [T@c@K for c in S.c]
    def geometry(S,eps=0.):
        """metric and phi; eps: phi is changed by eps (27/4) r^2 (1-r^2)^2"""
        def g(X): v,p,u=S.fields(X[1],X[2]); e=jnp.exp(2*u); return jnp.diag(jnp.array([((1-X[1]**2-X[2]**2)*v)**2,e,e]))
        return g,lambda X: S.fields(X[1],X[2])[1]+eps*27/4*(X[1]**2+X[2]**2)*(1-X[1]**2-X[2]**2)**2
    def points(S,m,rng):
        """random points, uniform in the grid variables s, psi"""
        s,w=rng.uniform(.02,.995,m),rng.uniform(.005,.995,m)*np.pi/S.n; r=s if not S.kap else 1-(1-s)*S.kap/(S.kap+s); lo,hi=np.zeros(m),np.full(m,np.pi/S.n)
        for i in range(60): c=(lo+hi)/2; q=np.asarray(S.psi(c))<w; lo,hi=np.where(q,c,lo),np.where(q,hi,c)
        return np.stack([0*r,r*np.cos(lo),r*np.sin(lo)],1)
    def axis(S,m=1441): return np.asarray(jax.vmap(lambda t: jnp.array(S.fields(jnp.cos(t)*(1-1e-15),jnp.sin(t)*(1-1e-15))))(jnp.linspace(0,np.pi/S.n,m)))
def member(a):
    """2009 family with e = 1, coordinates (phi_1, x, phi_2)"""
    q=lambda x: a*x+(1-x)/a; return (lambda X: jnp.diag(jnp.array([4*a**3*(1-X[1])*q(X[1])**3,q(X[1])**6/(X[1]*(1-X[1])),4*X[1]*q(X[1])**3/a**3])),lambda X: 2*jnp.log(q(X[1])))
if __name__=='__main__':
    g,p=member(1.3); r=[max(float(residual(g,p,b,jnp.array([.1,x,.2]))[0]) for x in (.1,.4,.77)) for b in (4.,4.01)]; test(r[0]<1e-10 and r[1]>1e-3,'2009 family (a = 1.3): residual %.1e for b = 4, %.1e for b = 4.01 (control)'%tuple(r)); rng=np.random.default_rng(1)
    F={}
    for f in glob.glob(os.path.join(H,'st','turn_*.npz')):      # the finer grid of every branch
        k=os.path.basename(f)[5:-4].split('_')[0]; d=np.load(f); F[k]=max(F.get(k,(0,'')),(int(d['Nr'])*int(d['Na']),f))
    for f in sys.argv[1:] or [F[k][1] for k in sorted(F,key=lambda k: (k[0]!='n',int(k[1:])))]:
        d=np.load(f); L=[]
        for k in range(3):
            S=Solution(d,k); X=S.points(200,rng); rel=lambda b,eps: np.divide(*map(np.asarray,jax.jit(jax.vmap(lambda X: residual(*S.geometry(eps),b,X)))(X))); q=rel(S.b,0.); cb,cp=(rel(S.b+.01,0.),rel(S.b,.01)) if k==1 else (None,None); a=S.axis()
            if k==1: C=(float(np.median(cb)/np.median(q)),float(np.median(cp)),float(cp.max()))
            L.append((S.b,float(np.median(q)),float(q.max()),float(np.exp(a[:,1].min())),float(np.abs(2*a[:,0]*np.exp(-a[:,2])-1).max())))
        b,md,mx,G,bd=zip(*L); good=max(md)<2e-3 and max(mx)<4e-2; control=C[0]>5 and not (C[1]<2e-3 and C[2]<4e-2)
        test(good and control and max(bd)<1e-5 and b[1]<min(b[0],b[2]) and G[0]>G[1]>G[2],'%s: b = %.6f, %.6f, %.6f ; min Gamma on the axis %.4f, %.4f, %.4f ; residual/|Ric| at the points: median %.1e, largest %.1e (b+0.01: median %.0f times larger; phi changed by 0.01: median %.1e, largest %.1e); smoothness at the axis |2v e^-u-1| %.0e'%(os.path.basename(f)[5:-4],*b,*G,max(md),max(mx),*C,max(bd)))
    print('ALL OK' if all(ok) and len(ok)>1 else 'FAILED'); sys.exit(0 if all(ok) and len(ok)>1 else 1)
