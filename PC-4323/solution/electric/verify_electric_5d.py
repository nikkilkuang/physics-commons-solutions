"""Independent check of the approximate solution data.npz (numerical evidence [N], Section 14 of solution.md) against the five-dimensional field equations of minimal supergravity.
Reads only the coefficients of Y and z; no reduced equation and no program of the solver is used.  5D metric G(-r^2dv^2+2dvdr)+gamma, field strength (sqrt3/2)e dr^dv, e=1, in the coordinates (v,r,theta,phi1,phi2);
G=1/z, gamma=z^2 g, g^{-1}=sum_i e_i x e_i, e_i=Y_ia E'_a, with the frame E'_1=-cot(th)d_1+tan(th)d_2, E'_2=d_th, E'_3=d_1+d_2 (the left-invariant frame rotated by phi1+phi2 about E_3; d_1,d_2: derivatives with respect to phi1,phi2).
Derivatives of the basis functions in theta: exact (jax, forward mode).  Residuals of R_mn-2(F_mr F_n^r-g_mn F^2/6) and of d*F+(2/sqrt3)F^F in an orthonormal frame at random points.
The Maxwell equation holds identically for this ansatz (A = 0, e constant), whatever G and gamma are; its residual tests the evaluation only. The evidence is the residual of the Einstein equation.   usage: verify_electric_5d.py data.npz [number of points]"""
import os,sys; os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=true intra_op_parallelism_threads=4')
import numpy as np, jax, jax.numpy as jnp
from math import lgamma
jax.config.update('jax_enable_x64',True)
d=np.load(sys.argv[1]); n=int(d['n']); NP=int(sys.argv[2]) if len(sys.argv)>2 else 200; r2=np.sqrt(2.)
def typ(q):
    """charges of a typed function, order of the file: F'=sum_c exp(i(al t1+be t2)) sum_j v[c,j] T_{|m|,|n|,j}(cos^2 th), t1=2phi1-phi2, t2=phi1+2phi2, m=2al+be-q, n=2be-al-q"""
    A=(2*n+3*abs(q))//5+1; o=[]
    for al in range(-A,A+1):
        for be in range(-A,A+1):
            m,k=2*al+be-q,2*be-al-q
            if abs(m)+abs(k)<=n: o.append((al,be,abs(m),abs(k)))
    return np.array(o)
class Fun:
    """list of typed functions with the same charge"""
    def __init__(s,q,v):
        s.t=typ(q); assert len(s.t)==len(v); s.v=jnp.array(v); a,b=s.t[:,2].astype(float),s.t[:,3].astype(float); s.a,s.b=jnp.array(a),jnp.array(b); s.J=v.shape[1]; s.c0=jnp.array([np.exp(.5*(np.log(x+y+1)+lgamma(x+y+1)-lgamma(x+1)-lgamma(y+1))) for x,y in zip(a,b)])
    def __call__(s,th,p1,p2):
        """complex value; T normalised in L^2(0,1), x=cos^2 th; three-term recurrence of the orthonormal Jacobi polynomials"""
        a,b=s.a,s.b; ab=a+b; X=jnp.cos(2*th); pr=s.c0*jnp.sin(th)**a*jnp.cos(th)**b; po=0*pr; bl=0*pr; S=s.v[:,0]*pr
        for l in range(s.J-1):
            k=l+1; den=(2*l+ab)*(2*l+ab+2); al=jnp.where(den>0,(b*b-a*a)/jnp.where(den>0,den,1.),0.)
            bn=2*jnp.sqrt((1+a)*(1+b)/(3+ab))/(2+ab) if l==0 else jnp.sqrt(4*k*(k+a)*(k+b)*(k+ab)/((2*k+ab-1)*(2*k+ab+1)))/(2*k+ab)
            pr,po=((X-al)*pr-bl*po)/bn,pr; bl=bn; S=S+s.v[:,k]*pr
        t1,t2=2*p1-p2,p1+2*p2; ph=s.t[:,0]*t1+s.t[:,1]*t2; return jnp.sum(S*jnp.cos(ph)),jnp.sum(S*jnp.sin(ph))
h33,hs,h2,h1,zf=Fun(0,d['Y0']),Fun(0,d['Y1']),Fun(2,d['Y2']),Fun(1,d['Y3']),Fun(0,d['z0'])
def metric5(X,fac=0.):
    """5D metric in the coordinates (v,r,th,phi1,phi2)"""
    v,r,th,p1,p2=X; a=(th,p1,p2); t33=h33(*a)[0]; tr=hs(*a)[0]; w=h2(*a); u=h1(*a)      # components along (T33), (T11+T22)/sqrt2, (T11-T22)/sqrt2 and T12 sqrt2 (Re, -Im), T13 sqrt2 and T23 sqrt2 (Re,-Im)
    Y=jnp.array([[(tr+w[0])/r2,-w[1]/r2,u[0]/r2],[-w[1]/r2,(tr-w[0])/r2,-u[1]/r2],[u[0]/r2,-u[1]/r2,t33]]); z=zf(*a)[0]*(1+fac*jnp.cos(th)**2)
    E=jnp.array([[0.,-1/jnp.tan(th),jnp.tan(th)],[1.,0.,0.],[0.,1.,1.]]); e=Y@E; gam=z**2*jnp.linalg.inv(e.T@e); G=1/z
    g=jnp.zeros((5,5)).at[2:,2:].set(gam).at[0,0].set(-r*r*G).at[0,1].set(G).at[1,0].set(G); return g
def fieldeqs(X,fac=0.):
    es=jnp.einsum; f=lambda q: metric5(q,fac); g=f(X); dg=jnp.moveaxis(jax.jacfwd(f)(X),2,0)
    def chris(q): g_=f(q); dg_=jnp.moveaxis(jax.jacfwd(f)(q),2,0); low=.5*(es('acb->cab',dg_)+es('bca->cab',dg_)-dg_); return es('cd,dab->cab',jnp.linalg.inv(g_),low)
    U=chris(X); dU=jnp.moveaxis(jax.jacfwd(chris)(X),3,0); Ric=es('ccab->ab',dU)-es('bcca->ab',dU)+es('ccd,dab->ab',U,U)-es('cbd,dca->ab',U,U)
    F=jnp.zeros((5,5)).at[1,0].set(np.sqrt(3)/2).at[0,1].set(-np.sqrt(3)/2); gi=jnp.linalg.inv(g); Fu=es('mr,ns,sr->mn',F,F,gi.T); F2=es('ab,ac,bd,cd->',F,gi,gi,F); Ei=Ric-2*(Fu-g*F2/6)
    dens=lambda q: jnp.sqrt(-jnp.linalg.det(f(q)))*es('ma,nb,ab->mn',jnp.linalg.inv(f(q)),jnp.linalg.inv(f(q)),F); Mx=es('mnm->n',jax.jacfwd(dens)(X))/jnp.sqrt(-jnp.linalg.det(g))      # d*F; F^F=0 because F has one component
    r=X[1]; sG=jnp.sqrt(g[0,1]); L=jnp.linalg.cholesky(g[2:,2:]); fr=jnp.zeros((5,5)).at[0,1].set(1/sG).at[1,0].set(1/sG).at[1,1].set(r*r/2/sG).at[2:,2:].set(jnp.linalg.inv(L)); co=jnp.linalg.inv(fr)
    return es('am,bn,mn->ab',fr,fr,Ei),es('am,bn,mn->ab',fr,fr,Ric),es('na,n->a',co,Mx),1/g[0,1]
rng=np.random.default_rng(5); X=np.stack([0*np.ones(NP),rng.uniform(.3,1.5,NP),np.arccos(np.sqrt(rng.uniform(.02,.98,NP))),*rng.uniform(0,2*np.pi,(2,NP))],1)
X[0,2:]=[np.pi/4,1e-3,2e-3]      # a point close to a minimum of Gamma
run=jax.jit(jax.vmap(lambda q: fieldeqs(q))); run2=jax.jit(jax.vmap(lambda q: fieldeqs(q,.01)))
Ei,Ri,Mx,zz=[np.concatenate(v) for v in zip(*[[np.asarray(w) for w in run(jnp.array(X[i:i+20]))] for i in range(0,NP,20)])]
E=abs(Ei).max((1,2)); M=abs(Mx).max(1); print('%d points, degree %d: Einstein equation: largest residual %.1e, median %.1e (largest component of the Ricci tensor %.2f); Maxwell equation: largest residual %.1e'%(NP,n,E.max(),np.median(E),abs(Ri).max(),M.max())); print('Gamma at the points: %.4f to %.4f (first point, near a minimum: %.4f)'%((1/zz).min(),(1/zz).max(),1/zz[0]))
C=abs(np.asarray(run2(jnp.array(X[:20]))[0])).max(); print('control, z changed by 1 per cent of cos^2(theta): %.1e'%C)
ok=E.max()<1e-5 and M.max()<1e-9 and C>1e-3; print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
