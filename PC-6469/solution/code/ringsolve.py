"""Global two-patch pseudospectral Newton solver for the Einstein-DeTurck equations of AdS5 black rings (geometry: ringgeom.py).

Patch I : x in [-1,xc], y=yh+tau*(yinf(x)-yh), tau in (0,1], conformal infinity at tau=1 (Dirichlet), yinf=x(1+a^2)/(1-a^2)
Patch II: x in [xc,1],  y in (yh,-1);   xc=-(1-a^2)/(1+a^2), interface x=xc from the horizon to the corner (psi-axis, infinity).
The reference metric of the DeTurck gauge is given by nodal values: the analytic blended flat ring (ringgeom.refq_er) for the first solution,
afterwards the previous solution carried to the new grid and parameters by an explicit smooth map (function carried).
Axes (x=+-1, y=-1) and the horizon y=yh are regular singular lines: no node lies on them and no condition is imposed there; smooth
(polynomial) functions satisfy the regularity conditions through the equations.  Interface: C0 and C1.
"""
import numpy as np, scipy.linalg as sla, functools, time, os
import ringgeom as rg
import jax, jax.numpy as jnp
pi=np.pi

WEIGHTS={}                                   # barycentric weights of Moebius-mapped nodes, keyed by the bytes of the node array
MX=float(os.environ.get('MX','1'))           # default grading of the x-nodes of patch II toward the inner axis x=1 (1: none)
MXO=float(os.environ.get('MXO','1'))         # the same for patch I toward the outer axis x=-1
MPF=float(os.environ.get('MPF','1'))         # factor on the default parameter mp of the radial map (>1: more radial nodes at the horizon, for near-extremal rings)
def bary(x):
    if len(WEIGHTS) and x.tobytes() in WEIGHTS: return WEIGHTS[x.tobytes()]
    n=len(x); d=x[:,None]-x[None,:]; np.fill_diagonal(d,1); l=-np.log(np.abs(d)).sum(1); s=np.prod(np.sign(d),1); return s*np.exp(l-l.max())
def diffmat(x):
    w=bary(x); d=x[:,None]-x[None,:]; np.fill_diagonal(d,1); D=(w[None,:]/w[:,None])/d; np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1))
    D2=2*D*(np.diag(D)[:,None]-1/d); np.fill_diagonal(D2,0); np.fill_diagonal(D2,-D2.sum(1)); return D,D2
def interp(x,z):
    """matrix from values at nodes x to values at points z"""
    w=bary(x); z=np.atleast_1d(z); d=z[:,None]-x[None,:]; hit=np.abs(d)<1e-14; d[hit]=1; M=w/d; M/=M.sum(1)[:,None]
    r=hit.any(1); M[r]=hit[r].astype(float); return M
def nodes(n,kind):
    """nodes on [0,1]: 'R' includes 1, 'L' includes 0, 'G' excludes both"""
    if kind=='G': t=np.cos((2*np.arange(n)+1)*pi/(2*n))[::-1]
    else:
        t=np.cos(2*pi*np.arange(n)/(2*n-1))[::-1]
        if kind=='L': t=-t[::-1]
    return (1+t)/2

def graded(n,mx,xc):
    """nodes on [xc,1] (xc included): x=xc+(1-xc)(1-u/(u+mx(1-u))), u=1-t, t: Gauss-Radau nodes.  Functions are polynomials in t, i.e. rational in x; the
    corresponding barycentric weights are registered for x and for (x-xc)/(1-xc)"""
    t=nodes(n,'L'); x=xc+(1-xc)*t
    if mx!=1:
        w=bary(t); u=1-t; d=u+mx*(1-u); x=xc+(1-xc)*(1-u/d); w=w/d; w=w/np.abs(w).max(); WEIGHTS[x.tobytes()]=w; WEIGHTS[((x-xc)/(1-xc)).tobytes()]=w
    return t,x

def graded_out(n,mx,xc):
    """mirror image of graded: nodes on [-1,xc] (xc included), graded toward x=-1; weights registered for x and for (x+1)/(xc+1)"""
    t=nodes(n,'R'); x=-1+(xc+1)*t
    if mx!=1:
        w=bary(t); d=t+mx*(1-t); x=-1+(xc+1)*(t/d); w=w/d; w=w/np.abs(w).max(); WEIGHTS[x.tobytes()]=w; WEIGHTS[((x+1)/(xc+1)).tobytes()]=w
    return t,x

class Grid:
    def __init__(s,a,yh,n1,n2,m,c=2.0,mp=None,mx=None,lim=False,mxo=None):
        """mp: parameter of the radial map tau=t/(t+mp(1-t)) (t: Gauss-Radau nodes); default sqrt(2/(1-yh)) puts y=1 and y=-infinity
        at equal distance from the interval, mp=1 is the identity.  lim=True: coordinates of the limit Omega1->1 (nullgeom.py): infinity y=x, axis -> y=0"""
        s.a,s.yh,s.n1,s.n2,s.m,s.c=a,yh,n1,n2,m,c; a2=a*a; s.lim=lim; s.mp=mp=float(MPF*np.sqrt(1/(1-yh) if lim else 2/(1-yh)) if mp is None else mp); s.xc=xc=0.0 if lim else -(1-a2)/(1+a2); sl=1.0 if lim else (1+a2)/(1-a2); s.yax=yax=0.0 if lim else -1.0
        assert yh<-sl, 'horizon reaches infinity'
        # patch I
        s.mxo=MXO if mxo is None else mxo; s.q1,s.x1=graded_out(n1,s.mxo,xc); s.s1=nodes(m,'R'); s.t1=s.rad(s.s1); X,TT=np.meshgrid(s.x1,s.t1,indexing='ij'); l=sl*X-yh; s.X1,s.Y1=X.ravel(),(yh+TT*l).ravel()
        Dx,Dx2=diffmat(s.x1); Dt,Dt2=s.rdiff(s.s1); I1,I2=np.eye(n1),np.eye(m); l=l.ravel()[:,None]; t=TT.ravel()[:,None]; tx=-t*sl/l
        kx,kxx,kt,ktt,kxt=np.kron(Dx,I2),np.kron(Dx2,I2),np.kron(I1,Dt),np.kron(I1,Dt2),np.kron(Dx,Dt)
        s.D1=[np.eye(n1*m),kx+tx*kt,kt/l,kxx+2*tx*kxt+tx**2*ktt+2*t*sl**2/l**2*kt,kxt/l+tx/l*ktt-sl/l**2*kt,ktt/l**2]
        # patch II
        s.mx=MX if mx is None else mx; s.q2,s.x2=graded(n2,s.mx,xc); s.s2=nodes(m,'G'); s.t2=s.rad(s.s2); s.y2=yh+s.t2*(yax-yh); X,Y=np.meshgrid(s.x2,s.y2,indexing='ij'); s.X2,s.Y2=X.ravel(),Y.ravel()
        Dx,Dx2=diffmat(s.x2); Dy,Dy2=s.rdiff(s.s2); Dy,Dy2=Dy/(yax-yh),Dy2/(yax-yh)**2; I1=np.eye(n2)
        s.D2=[np.eye(n2*m),np.kron(Dx,I2),np.kron(I1,Dy),np.kron(Dx2,I2),np.kron(Dx,Dy),np.kron(I1,Dy2)]
        s.N1,s.N2=n1*m,n2*m; i=np.arange(s.N1).reshape(n1,m); j=np.arange(s.N2).reshape(n2,m)
        s.inf=i[:,-1]; s.if1=i[-1,:-1]; s.pde1=i[:-1,:-1].ravel(); s.if2=j[0,:]; s.pde2=j[1:,:].ravel()
        s.P21=s.It2(s.t1[:-1]); s.P12=s.It1(s.t2)          # y-interpolation along the interface
        s.C1a=s.D1[1][s.if1]; s.C1b=s.P21@s.D2[1][s.if2]; s.i1=i[-1,:]
    def rad(s,t): return t/(t+s.mp*(1-t))
    def rdiff(s,t):
        """differentiation matrices with respect to tau at tau(t)"""
        D,D2=diffmat(t); w=t+s.mp*(1-t); f1=(s.mp/w**2)[:,None]; f2=(-2*s.mp*(1-s.mp)/w**3)[:,None]; return D/f1,D2/f1**2-f2/f1**3*D
    def inv(s,tau): return s.mp*tau/(1-tau*(1-s.mp))
    def It1(s,tau): return interp(s.s1,s.inv(np.atleast_1d(tau)))
    def It2(s,tau): return interp(s.s2,s.inv(np.atleast_1d(tau)))

ACT={1:(0,1,2,3,4,5,6),2:tuple(range(9))}
def tolog(q,on=None):
    """physical functions (first axis: active functions, T,P1,A,B,P2 first) -> nodal unknowns"""
    q=np.array(q,float)
    if rg.LOGV if on is None else on: q[:5]=np.log(q[:5])
    return q
@functools.lru_cache(None)
def compiled(spin):
    act=jnp.array(ACT[spin]); up=lambda ja: jnp.zeros((9,6)).at[act].set(ja)
    def res(ja,jb,x,y,par): return rg.residual(up(ja),up(jb),x,y,par)[act]
    ax=(0,0,0,0,None); f=jax.jit(jax.vmap(res,ax)); df=jax.jit(jax.vmap(jax.jacfwd(res),ax))
    xi=jax.jit(jax.vmap(lambda ja,jb,x,y,par: rg.tensors(up(ja),up(jb),x,y,par)[2],ax))
    st=jax.jit(jax.vmap(lambda ja,x,y,par: rg.bdy_stress(up(ja),x,y,par),(0,0,0,None)))
    return f,df,xi,st

def batched(f,args,nb=192):
    """f (vectorised over the nodes) evaluated in blocks of nb nodes, to limit the memory of the Jacobian; the last argument (par) is common to all nodes"""
    v,par=args[:-1],args[-1]; n=len(v[0]); out=[]
    for i in range(0,n,nb):
        k=np.minimum(np.arange(i,i+nb),n-1); out.append(np.array(f(*[np.asarray(a)[k] for a in v],par))[:min(nb,n-i)])
    return np.concatenate(out)

_refdip=jax.jit(jax.vmap(rg.refq_dip,(0,0,None,None))); _reffit=jax.jit(jax.vmap(rg.refq_fit,(0,0,None,None))); NTH=7; FP=int(os.environ.get('FP','18'))

class Ring:
    """grid g, parameters kap,O1,O2; nodal values u1[nf,N1],u2[nf,N2] of the metric functions and b1,b2 of the reference metric"""
    def __init__(s,grid,kap,O1,O2=0.0,spin=1,beta=0.0):
        s.g=grid; s.kap,s.O1,s.O2,s.spin=kap,O1,O2,spin; s.beta=beta; s.th=np.zeros((4,NTH)); s.act=ACT[spin]; s.nf=len(s.act); s.lu=None; s.its=0
    @property
    def par(s): return jnp.array([s.g.a,s.g.yh,s.kap,s.O1,s.O2,s.g.c])
    def ref_analytic(s):
        g=s.g; f=(lambda x,y:_reffit(x,y,s.par,s.th)) if s.beta==0 else (lambda x,y:_refdip(x,y,s.par,s.beta))
        s.b1=tolog(np.array(f(g.X1,g.Y1))[:,list(s.act)].T); s.b2=tolog(np.array(f(g.X2,g.Y2))[:,list(s.act)].T); s.b1[:,g.inf]=s.binf(); s.u1,s.u2=s.b1.copy(),s.b2.copy()
    def qinf(s): return tolog(np.array([1,1,1,1,1,0,-s.O1,-s.O2,0.])[list(s.act)])
    def binf(s): return np.repeat(s.qinf()[:,None],len(s.g.inf),1)     # Dirichlet values at infinity
    def fun(s): return compiled(s.spin)
    def jets(s,p,u=None):
        g=s.g; D,i=(g.D1,g.pde1) if p==1 else (g.D2,g.pde2); u=(s.u1 if p==1 else s.u2) if u is None else u; return np.stack([(u@d[i].T).T for d in D],-1)
    def pts(s,p): g=s.g; return (g.X1[g.pde1],g.Y1[g.pde1]) if p==1 else (g.X2[g.pde2],g.Y2[g.pde2])
    def args(s,p):
        if not hasattr(s,'_jb'): s._jb=(s.jets(1,s.b1),s.jets(2,s.b2))
        return (s.jets(p),s._jb[p-1],*s.pts(p),s.par)
    def residual(s):
        g=s.g; f=s.fun()[0]; R1=np.zeros_like(s.u1); R2=np.zeros_like(s.u2)
        R1[:,g.pde1]=np.array(f(*s.args(1))).T; R2[:,g.pde2]=np.array(f(*s.args(2))).T
        R1[:,g.inf]=s.u1[:,g.inf]-s.binf(); R1[:,g.if1]=s.u1@g.C1a.T-s.u2@g.C1b.T; R2[:,g.if2]=s.u2[:,g.if2]-s.u1[:,g.i1]@g.P12.T
        return np.concatenate([R1.ravel(),R2.ravel()])
    def factor(s):
        s.lu=None; g=s.g; df=s.fun()[1]; nf,N1,N2=s.nf,g.N1,g.N2; n=nf*(N1+N2); M=np.zeros((n,n),order='F'); o2=nf*N1
        J1=batched(df,s.args(1)); J2=batched(df,s.args(2))                                       # [node,eq,fun,k]
        D1=np.stack([d[g.pde1] for d in g.D1]); D2=np.stack([d[g.pde2] for d in g.D2])
        for e in range(nf):
            for f in range(nf):
                M[e*N1+g.pde1,slice(f*N1,(f+1)*N1)]=np.einsum('nk,knj->nj',J1[:,e,f],D1)
                M[o2+e*N2+g.pde2,slice(o2+f*N2,o2+(f+1)*N2)]=np.einsum('nk,knj->nj',J2[:,e,f],D2)
            M[e*N1+g.inf,e*N1+g.inf]=1; M[e*N1+g.if1,e*N1:(e+1)*N1]=g.C1a; M[e*N1+g.if1,o2+e*N2:o2+(e+1)*N2]=-g.C1b
            M[o2+e*N2+g.if2,o2+e*N2+g.if2]=1; M[np.ix_(o2+e*N2+g.if2,e*N1+g.i1)]=-g.P12
        s.rs=1/np.maximum(M.max(1),-M.min(1)); M*=s.rs[:,None]; s.lu=sla.lu_factor(M,overwrite_a=True,check_finite=False)
    def newton(s,tol=1e-9,maxit=9,verbose=False,dmax=1.0,chord=2e-3):
        """Newton iteration; the LU factors are reused once the step is below chord"""
        last=1e99; k=s.nf*s.g.N1; reuse=False
        for it in range(maxit):
            s.its=it+1; t0=time.time(); R=s.residual()
            if not np.isfinite(R).all(): return False
            if not (reuse and s.lu is not None): s.factor()
            d=-sla.lu_solve(s.lu,s.rs*R,check_finite=False); big=np.abs(d).max()
            if not np.isfinite(big) or big>50: return False
            damp=min(1,dmax/big); s.u1+=damp*d[:k].reshape(s.nf,-1); s.u2+=damp*d[k:].reshape(s.nf,-1)
            if verbose: print('   it %d |R| %.2e |du| %.2e damp %.2f lu %d (%.1fs)'%(it,np.abs(s.rs*R).max(),big,damp,not reuse,time.time()-t0),flush=True)
            if big<tol or (big<1e-6 and big>0.3*last): return True
            reuse=big<chord and (not reuse or big<0.2*last); last=big
        return big<1e-6
    # ---------------- physical quantities
    def full(s,u):
        """the nine physical functions from (interpolated) unknowns"""
        q=np.zeros((9,)+u.shape[1:]); q[list(s.act)]=u
        if rg.LOGV: q[:5]=np.exp(q[:5])
        return q
    def line(s,x0,ys):
        """functions along x=x0 (=-1: patch I, =+1: patch II) at the points ys"""
        g=s.g
        if x0<0: l=(1+g.a**2)/(1-g.a**2)*x0-g.yh; return s.full((s.u1.reshape(s.nf,g.n1,g.m)@g.It1((ys-g.yh)/l).T).transpose(0,2,1)@interp(g.x1,x0)[0])
        return s.full((s.u2.reshape(s.nf,g.n2,g.m)@g.It2((ys-g.yh)/(g.yax-g.yh)).T).transpose(0,2,1)@interp(g.x2,x0)[0])
    def horizon(s,nq=60):
        """functions on the horizon at Gauss-Legendre nodes in x (both patches)"""
        g=s.g; t,w=np.polynomial.legendre.leggauss(nq); t=(t+1)/2; w=w/2; e1=g.It1(0.0)[0]; e2=g.It2(0.0)[0]
        x1=-1+(g.xc+1)*t; x2=g.xc+(1-g.xc)*t; q1=(s.u1.reshape(s.nf,g.n1,g.m)@e1)@interp(g.x1,x1).T; q2=(s.u2.reshape(s.nf,g.n2,g.m)@e2)@interp(g.x2,x2).T
        return np.concatenate([x1,x2]),np.concatenate([w*(g.xc+1),w*(1-g.xc)]),s.full(np.concatenate([q1,q2],1))
    def charges(s):
        g=s.g; a2=g.a**2; x,w,(T,P1,A,B,P2,F,W1,W2,Q)=s.horizon(); yh=g.yh; W=x*(1+a2)-yh*(1-a2); V=x*(1-a2)-yh*(1+a2); Hp=(1-a2)*(4/W-3/(W+g.c*a2)); Y=yh*yh-1; X=1-x*x
        with np.errstate(all='ignore'):
            dA=(2*pi)**2*(2*g.a)**3*np.sqrt(Y*P1*P2*B)/W**3; S=np.sum(w*dA)/4; kap=V*Hp*np.sqrt(T*Y/A)/(4*g.a)
            nN=W**2*np.sqrt(Y)/(2*g.a*V*np.sqrt(A*T)); k=4*a2/W**2; gpp=k*(Y*P1+X*P2*(Y*Q)**2); gpf=k*X*P2*Y*Q; gff=k*X*P2
        J1=-np.sum(w*dA*nN*Hp*(gpp*W1+gpf*W2))/(16*pi); J2=-np.sum(w*dA*nN*Hp*(gpf*W1+gff*W2))/(16*pi)
        return dict(S=S,J1=J1,J2=J2,T=s.kap/(2*pi),kaperr=np.abs(kap/s.kap-1).max())
    def rims(s,nq=80):
        """disc radii X_in, X_out of pure AdS5 at the same proper distance from the centre / same regularised distance from infinity"""
        g=s.g; a=g.a; a2=a*a; yh=g.yh; th=(np.arange(nq)+.5)*pi/nq; out=[]
        for x0,top in ((1.0,-1.0),(-1.0,-(1+a2)/(1-a2))):
            y=(yh+top)/2-(top-yh)/2*np.cos(th); w=(top-yh)/2*np.sin(th)*pi/nq; W,V,Wh,b=[np.array(z) for z in rg.aux(x0+0*y,y,(a,yh,0,0,0,g.c))]; f=np.sqrt(np.maximum(s.line(x0,y)[2],1e-12)/(1-b)); k=2*a/(W*np.sqrt(y*y-1))
            out.append(np.tanh(np.sum(w*k*f)/2) if x0>0 else np.tanh(np.arctanh(a*np.sqrt((yh-1)/(yh+1)))-np.sum(w*k*(f-1))/2))
        return tuple(out)
    def xi2(s):
        f=s.fun()[2]; return max(np.abs(np.array(f(*s.args(p)))).max() for p in (1,2))
    def boundary(s,omin=0.03,deg=6):
        """E,J1,J2 from the boundary stress tensor (Weyl tensor), extrapolated along tau with a polynomial of degree deg in tau"""
        g=s.g; D=np.stack([(s.u1@d.T).T for d in g.D1],-1); idx=np.arange(g.N1).reshape(g.n1,g.m)[:,:-1].ravel(); T,O=compiled(s.spin)[3](D[idx],g.X1[idx],g.Y1[idx],s.par)
        T=np.array(T).reshape(g.n1,g.m-1,3); O=np.array(O).reshape(g.n1,g.m-1); t=g.s1[:-1]; F=np.zeros((g.n1,3))
        for i in range(g.n1): k=np.where(O[i]>omin)[0][-(deg+1):]; F[i]=interp(t[k],1.0)[0]@T[i,k]
        q,w=np.polynomial.legendre.leggauss(40); xq=-1+(g.xc+1)*(q+1)/2; w=w*(g.xc+1)/2*(2*pi)**2/2*(1-g.a**2)**2/(2*g.a**2*np.abs(xq)**3); I=w@(interp(g.x1,xq)@F); return dict(E=I[0],J1=-I[1],J2=-I[2])
    def save(s,fn): g=s.g; np.savez_compressed(fn,logv=rg.LOGV,mx=g.mx,mxo=g.mxo,mp=g.mp,beta=s.beta,th=s.th,a=g.a,yh=g.yh,n1=g.n1,n2=g.n2,m=g.m,c=g.c,kap=s.kap,O1=s.O1,O2=s.O2,spin=s.spin,u1=s.u1,u2=s.u2)
    @staticmethod
    def load(fn):
        """a stored solution; its own metric becomes the reference metric"""
        z=np.load(fn); r=Ring(Grid(float(z['a']),float(z['yh']),int(z['n1']),int(z['n2']),int(z['m']),float(z['c']),float(z['mp']) if 'mp' in z else 1.0,float(z['mx']) if 'mx' in z else 1.0,mxo=float(z['mxo']) if 'mxo' in z else 1.0),float(z['kap']),float(z['O1']),float(z['O2']),int(z['spin']),float(z['beta']) if 'beta' in z else 0.0); r.u1,r.u2=converted(z); r.b1,r.b2=r.u1.copy(),r.u2.copy(); r.th=z['th'] if 'th' in z else r.th; return r

def converted(z):
    """stored nodal values in the current choice of unknowns (rg.LOGV)"""
    u=[z['u1'].copy(),z['u2'].copy()]; old=int(z['logv']) if 'logv' in z else 0
    if old!=rg.LOGV:
        for v in u: v[:5]=np.exp(v[:5]) if old else np.log(v[:5])
    return u

def smoothmap(gn,go,x,y):
    """smooth map from the domain of grid gn to that of grid go: axes, horizon, infinity and their corners go to their counterparts"""
    s1=(1+gn.a**2)/(1-gn.a**2); s0=(1+go.a**2)/(1-go.a**2); e0=(1-s0/s1)/(1+gn.xc); e1=((s0/s1-1)/(1-gn.xc)-e0)/2; et=e0+e1*(x+1); X=(s1/s0)*x*(1+(x-gn.xc)*et)
    al=lambda y:1-(-1-y)*et/s1; W=lambda y:x*(1+gn.a**2)-y*(1-gn.a**2); z=(-1-y)*W(y)/((-1-gn.yh)*W(gn.yh)); return X,y*al(y)+(go.yh-gn.yh*al(gn.yh))*z

FK=int(os.environ.get('FK','0'))                            # 1: filter that keeps values and slopes at the ends of the x-interval (patch interface) and values at the ends of the y-interval (tested: worse); 0: plain
@functools.lru_cache(None)
def _filters(xs,ts,p,keep):
    xs,ts=np.array(xs),np.array(ts); n,m=len(xs),len(ts); Vx=np.polynomial.chebyshev.chebvander(2*xs-1,n-1); Vt=np.polynomial.chebyshev.chebvander(2*ts-1,m-1); f=lambda n:np.exp(-36*(np.arange(n)/(n-1.0))**p)
    Fx=Vx@np.diag(f(n))@np.linalg.inv(Vx); Ft=Vt@np.diag(f(m))@np.linalg.inv(Vt)
    if keep:
        e0,e1=interp(xs,0.0)[0],interp(xs,1.0)[0]; D=diffmat(xs)[0]; H=np.stack([(1+2*xs)*(1-xs)**2,xs*(1-xs)**2,xs**2*(3-2*xs),xs**2*(xs-1)],1); Fx=Fx+H@np.stack([e0,e0@D,e1,e1@D])@(np.eye(n)-Fx)
        e0,e1=interp(ts,0.0)[0],interp(ts,1.0)[0]; Ft=Ft+np.stack([1-ts,ts],1)@np.stack([e0,e1])@(np.eye(m)-Ft)
    return Fx,Ft
def modal_filter(u,xs,ts,p=18):
    if p<=0: return u.copy()                                  # FP=0: no filter
    Fx,Ft=_filters(tuple(xs),tuple(ts),p,FK); return np.einsum('ia,fab,jb->fij',Fx,u.reshape(-1,len(xs),len(ts)),Ft).reshape(u.shape)

REG=int(os.environ.get('REG','1'))                          # 1: carried reference metrics are made exactly regular on the axes (0: as interpolated, runs made before 21:00 UTC)
def regular(q,g,p,X,Y,par=None):
    """remove the conical defects that interpolation leaves in a reference metric: B=P2 at the pole x=-1 (patch I) or x=1 (patch II), A=H P1 on the axis y=-1 (par: parameters of aux)"""
    if not REG: return q
    n,xs,x0=(g.n1,g.x1,-1.0) if p==0 else (g.n2,g.x2,1.0); Q=q.reshape(len(q),n,g.m).copy(); e=interp(xs,x0)[0]; l=e@np.log(Q[3]/Q[4]); s=((xs-g.xc)/(x0-g.xc))**2; Q[3]*=np.exp(-s[:,None]*l[None,:])
    if p==1 and par is not None:
        h=interp(g.s2,1.0)[0]; b=np.array(rg.aux(xs[1:],-1.0+0*xs[1:],par)[3]); v=np.zeros(n); v[1:]=np.log(Q[2]/Q[1])[1:]@h-np.log(1-b); Q[2]*=np.exp(-g.t2[None,:]**2*v[:,None])
    return Q.reshape(q.shape)

CAR=int(os.environ.get('CAR','3'))                          # carried: 1: transports the metric functions, 2: their deviation from the analytic flat-ring metric (carried_dev), 3: 2 on legs dominated by Omega1 or Omega2, 1 on cooling legs
_refer=jax.jit(jax.vmap(rg.refq_er,(0,0,None)))
def refnodes(g,kap,O1,O2,x,y): return np.array(_refer(jnp.array(x),jnp.array(y),jnp.array([g.a,g.yh,kap,O1,O2,g.c]))).T
def zonemap(gn,go,x,y):
    """smooth map from the domain of gn to that of go: axes, horizon, infinity and their corners go to their counterparts; for |y|>>1 (near zone of a thin ring) it tends to x->x, y->y yh_o/yh_n"""
    s1=(1+gn.a**2)/(1-gn.a**2); s0=(1+go.a**2)/(1-go.a**2); e0=(1-s0/s1)/(1+gn.xc); e1=((s0/s1-1)/(1-gn.xc)-e0)/2; et=e0+e1*(x+1); X=(s1/s0)*x*(1+(x-gn.xc)*et)
    al=lambda y:1-et/s1*(-1-y)/(1+s1*x-y); q=lambda y:(-1-y)*(s1*x-y)/(1+s1*x-2*y); qh=q(gn.yh); z=q(y)/qh; h=q(y)/(1+q(y))*(1+qh)/qh; return x+(X-x)*(1-h),y*al(y)+(go.yh-gn.yh*al(gn.yh))*z
def evalf(g,f1,f2,x,y):
    """functions given by nodal values f1 (patch I), f2 (patch II) at arbitrary points (patch chosen by x)"""
    so=-1/g.xc; m=len(f1); q=np.zeros((m,len(x))); k=x<=g.xc
    if k.any(): q[:,k]=np.einsum('ki,fij,kj->fk',interp((g.x1+1)/(g.xc+1),(x[k]+1)/(g.xc+1)),f1.reshape(m,g.n1,g.m),g.It1((y[k]-g.yh)/(so*x[k]-g.yh)))
    k=~k
    if k.any(): q[:,k]=np.einsum('ki,fij,kj->fk',interp((g.x2-g.xc)/(1-g.xc),(x[k]-g.xc)/(1-g.xc)),f2.reshape(m,g.n2,g.m),g.It2((y[k]-g.yh)/(-1-g.yh)))
    return q
def carried_dev(r,a=None,nu=None,kap=None,O1=None,O2=None,n=None,spin=None,fp=FP):
    """reference metric and initial guess at new gauge/physical parameters and resolution: analytic flat-ring reference at the new parameters times (plus) the smoothly carried deviation of the solution r from
    the analytic reference at the old ones"""
    go=r.g; gn=Grid(a or go.a,-1/nu if nu else go.yh,*(n or (go.n1,go.n2,go.m)),go.c); kap=kap or r.kap; O1=O1 or r.O1; O2=r.O2 if O2 is None else O2; spin=spin or r.spin; z=Ring(gn,kap,O1,O2,spin); D=[]; out=[]
    for u,X,Y,qs in ((r.u1,go.X1,go.Y1,go.q1),(r.u2,go.X2,go.Y2,go.q2)):
        q=r.full(u); b=refnodes(go,r.kap,r.O1,r.O2,X,Y); d=np.zeros_like(q); d[:5]=np.log(q[:5]/b[:5]); d[5]=q[5]; d[6]=(q[6]-b[6])/r.O1
        if r.O2!=0: d[7]=1+q[7]/r.O2; d[8]=q[8]/r.O2
        D.append(modal_filter(d,qs,go.s1 if len(D)==0 else go.s2,fp))
    for p,(X,Y) in enumerate(((gn.X1,gn.Y1),(gn.X2,gn.Y2))):
        x,y=(X,Y) if gn.a==go.a and gn.yh==go.yh else zonemap(gn,go,X,Y); d=evalf(go,D[0],D[1],x,y); q=refnodes(gn,kap,O1,O2,X,Y); W,V,Wh,b=[np.array(v) for v in rg.aux(X,Y,(gn.a,gn.yh,0,0,0,gn.c))]; hn=1-b; ra=(1-np.array(rg.aux(x,y,(go.a,go.yh,0,0,0,go.c))[3]))/hn; d1=Y*Y-1; ry=np.where(d1==0,1.,(y*y-1)/np.where(d1==0,1.,d1))      # d1=0: corner at infinity (Dirichlet values are set below)
        q[:5]*=np.exp(d[:5]); q[5]=d[5]*np.sqrt(ry); q[6]+=O1*ra*d[6]
        if r.O2!=0: q[7]=O2*(ra*d[7]-1); q[8]=O2*d[8]*ry
        else: w=1+hn*q[6]/O1; q[7]=O2*(w*w-1)/hn; q[8]=0
        q=regular(q,gn,p,X,Y,(gn.a,gn.yh,0,0,0,gn.c)); n1,e=(gn.n1,gn.It1(0.0)[0]) if p==0 else (gn.n2,gn.It2(0.0)[0]); xs=X.reshape(n1,gn.m)[:,0]; a2=gn.a**2; W0=xs*(1+a2)-gn.yh*(1-a2); V0=xs*(1-a2)-gn.yh*(1+a2)      # exact surface gravity
        ks2=(V0*(1-a2)*(4/W0-3/(W0+gn.c*a2)))**2*np.exp((np.log(q[0]/q[2])).reshape(n1,gn.m)@e)*(gn.yh**2-1)/(16*a2); q[0]*=1+b*(np.repeat(kap**2/ks2,gn.m)-1); out.append(q[list(z.act)])
    z.b1,z.b2=[tolog(q) for q in out]; z.b1[:,gn.inf]=z.qinf()[:,None]; z.u1,z.u2=z.b1.copy(),z.b2.copy(); return z

def carried(r,a=None,nu=None,kap=None,O1=None,O2=None,n=None,spin=None,car=None,fp=FP):
    """reference metric and initial guess at new gauge/physical parameters and resolution, from the solution r"""
    if (car or CAR)>=2: return carried_dev(r,a,nu,kap,O1,O2,n,spin,fp)
    go=r.g; gn=Grid(a or go.a,-1/nu if nu else go.yh,*(n or (go.n1,go.n2,go.m)),go.c); kap=kap or r.kap; O1=O1 or r.O1; O2=r.O2 if O2 is None else O2; spin=spin or r.spin; z=Ring(gn,kap,O1,O2,spin); out=[]
    f1=modal_filter(r.u1,go.q1,go.s1,fp); f2=modal_filter(r.u2,go.q2,go.s2,fp); so=(1+go.a**2)/(1-go.a**2)
    for p,(X,Y) in enumerate(((gn.X1,gn.Y1),(gn.X2,gn.Y2))):
        x,y=smoothmap(gn,go,X,Y)
        if p==0: q=np.einsum('ki,fij,kj->fk',interp((go.x1+1)/(go.xc+1),(x+1)/(go.xc+1)),f1.reshape(r.nf,go.n1,go.m),go.It1((y-go.yh)/(so*x-go.yh)))
        else: q=np.einsum('ki,fij,kj->fk',interp((go.x2-go.xc)/(1-go.xc),(x-go.xc)/(1-go.xc)),f2.reshape(r.nf,go.n2,go.m),go.It2((y-go.yh)/(-1-go.yh)))
        q=r.full(q)
        ho=1-np.array(rg.aux(x,y,(go.a,go.yh,0,0,0,go.c))[3]); W,V,Wh,b=[np.array(v) for v in rg.aux(X,Y,(gn.a,gn.yh,0,0,0,gn.c))]; hn=1-b; ra=ho/hn; w1=ho*q[6]+r.O1; w2=ho*q[7]+r.O2
        w2=w2*(O2/r.O2) if r.O2!=0 else O2*(w1/r.O1)**2
        q=np.stack([q[0]*ra,q[1],q[2]/ra,q[3],q[4],q[5],(w1*O1/r.O1-O1)/hn,(w2-O2)/hn,q[8]*(O2/r.O2 if r.O2!=0 else 1)])
        q=regular(q,gn,p,X,Y,(gn.a,gn.yh,0,0,0,gn.c))
        # restore the exact surface gravity: factor depends on x only through the horizon value
        n1,e=(gn.n1,gn.It1(0.0)[0]) if p==0 else (gn.n2,gn.It2(0.0)[0]); Th,Ah=q[0].reshape(n1,gn.m)@e,q[2].reshape(n1,gn.m)@e; xs=X.reshape(n1,gn.m)[:,0]; a2=gn.a**2; W0=xs*(1+a2)-gn.yh*(1-a2); V0=xs*(1-a2)-gn.yh*(1+a2)
        ks2=(V0*(1-a2)*(4/W0-3/(W0+gn.c*a2)))**2*Th*(gn.yh**2-1)/(16*a2*Ah); q[0]*=1+b*(np.repeat(kap**2/ks2,gn.m)-1); out.append(q[list(z.act)])
    z.b1,z.b2=[tolog(q) for q in out]; z.b1[:,gn.inf]=z.qinf()[:,None]; z.u1,z.u2=z.b1.copy(),z.b2.copy(); return z

def evalq(r,x,y):
    """the nine functions of a solution at arbitrary points (patch chosen by x)"""
    g=r.g; so=1/(-g.xc) if not g.lim else 1.0; f1,f2=r.u1.reshape(r.nf,g.n1,g.m),r.u2.reshape(r.nf,g.n2,g.m); q=np.zeros((r.nf,len(x))); k=x<g.xc
    if k.any(): q[:,k]=np.einsum('ki,fij,kj->fk',interp((g.x1+1)/(g.xc+1),(x[k]+1)/(g.xc+1)),f1,g.It1((y[k]-g.yh)/(so*x[k]-g.yh)))
    k=~k
    if k.any(): q[:,k]=np.einsum('ki,fij,kj->fk',interp((g.x2-g.xc)/(1-g.xc),(x[k]-g.xc)/(1-g.xc)),f2,g.It2((y[k]-g.yh)/(g.yax-g.yh)))
    return r.full(q)

def shifted(q,x,xh,xx,xyr,y,W,Wh_,H,Hh,yy):
    """metric functions after the coordinate change xh=X(x,y); xx=X_x, xyr=X_y/(1-x^2), (W,H) and (Wh_,Hh): conformal factor and H at x and xh; yy: weight of A (y^2-1 or Y^2)"""
    T,P1,A,B,P2,F,W1,W2,Q=q; r=(W/Wh_)**2; h=Hh/H; X=(1-xh)*(1+xh)/((1-x)*(1+x)); s=1-x*x      # X=(1-xh^2)/(1-x^2)
    return T*r*h,P1*r,r*(A/h+yy*H*(B*xyr**2*s/X+2*F*xyr*s)),r*B*xx**2/X,P2*r*X,r*(B*xx*xyr/X+F*xx),W1*h,W2*h,Q

def regauged(r,beta,n=None):
    """the same solution in the coordinate x' with x=(x'+beta f)/(1+beta f x'), f=z(2-z) (1 on the horizon, O(W^4) at infinity): conformal shift of the horizon S^2 that spreads out
    the region at the inner pole (beta>0).  The transformed metric is both initial guess and reference metric."""
    g=r.g; gn=Grid(g.a,g.yh,*(n or (g.n1,g.n2,g.m)),g.c); z=Ring(gn,r.kap,r.O1,r.O2,r.spin); a2=g.a**2; par=(g.a,g.yh,0,0,0,g.c); out=[]
    def ff(x,y): W,V,Wh,b=rg.aux(x,y,par); u=(W/(W+g.c*a2)*(Wh+g.c*a2)/Wh)**4; return u*(2-u)
    fv=jax.vmap(jax.value_and_grad(ff,(0,1)))
    for x,y in ((gn.X1,gn.Y1),(gn.X2,gn.Y2)):
        f,(fx,fy)=[np.array(v) if not isinstance(v,tuple) else [np.array(w) for w in v] for v in fv(jnp.array(x),jnp.array(y))]; f=np.maximum(f,0); d=1+beta*f*x; xh=(x+beta*f)/d
        xx=((1+beta*fx)*d-(x+beta*f)*beta*(f+x*fx))/d**2; xyr=beta*fy/d**2; W,V,_,b=[np.array(v) for v in rg.aux(x,y,par)]; Wp,Vp,_,bp=[np.array(v) for v in rg.aux(xh,y,par)]
        q=list(shifted(evalq(r,np.minimum(xh,1.0),y),x,xh,xx,xyr,y,np.where(W==0,1,W),np.where(W==0,1,Wp),1-b,1-bp,y*y-1)); q[0]=q[0]*(Vp/V)**2; q=regular(np.stack(q),gn,len(out),x,y,par); out.append(q[list(z.act)])
    z.b1,z.b2=[tolog(q) for q in out]; z.b1[:,gn.inf]=z.binf(); z.u1,z.u2=z.b1.copy(),z.b2.copy(); return z

@functools.lru_cache(None)
def _refrims(a,nu,c):
    r=Ring(Grid(a,-1/nu,14,14,20,c),1.0,1.5); r.ref_analytic(); return r.rims()
def matched(r):
    """(a,nu) of the analytic reference ring with the same rim positions (proper distances) as the solution"""
    from scipy.optimize import least_squares
    t=np.arctanh(np.array(r.rims())); g=r.g; lg=lambda p:np.log(p/(1-p)); sg=lambda z:1/(1+np.exp(-z)); par=lambda z:(lambda a:(a,sg(z[1])*0.97*(1-a*a)/(1+a*a)))(sg(z[0])); nu0=-1/g.yh
    f=lambda z:np.arctanh(np.array(_refrims(*par(z),g.c)))-t; s=least_squares(f,[lg(g.a),lg(min(.98,nu0/(0.97*(1-g.a**2)/(1+g.a**2))))],xtol=1e-8,ftol=1e-10,diff_step=1e-4); return par(s.x)+(np.abs(s.fun).max(),)

def er_start(a,nu,n,c=4.0,spin=1):
    from er_ring import er_functions
    k0,Om=er_functions(0.0,-1.5,nu,a)[6:]; r=Ring(Grid(a,-1/nu,*n,c),k0*(1+a*a),np.sqrt(1+Om**2),0.0,spin); r.ref_analytic(); return r

def heur(kap,O1):
    """natural (a,nu) of a ring with given kappa, Omega: flat-ring relations with the AdS5 thin-ring radius"""
    k=O1*O1-1; A,B,C=3*k,2*k-2,-1.0; u=(-B+np.sqrt(B*B-4*A*C))/(2*A); R=np.sqrt(u); z=np.sqrt((1+u)/(2+3*u))/(2*kap)/R; nu=z/np.sqrt(1+z*z); R*=(1-nu)/np.sqrt(1+nu); return R/(np.sqrt(1+R*R)+1),nu
def nudged(a,nu,k0,O0,k1,O1,pull=None):
    """gauge parameters for the next step: heuristic change with (kappa,Omega), plus a pull towards the matched values"""
    L=lambda p:np.log(p/(1-p)); a0,n0=heur(k0,O0); a1,n1=heur(k1,O1); la,ln=L(a)+L(a1)-L(a0),L(nu)+L(n1)-L(n0)
    if pull: la+=np.clip(L(pull[0])-L(a),-.15,.15); ln+=np.clip(L(pull[1])-L(nu),-.15,.15)
    a=1/(1+np.exp(-la)); return a,min(1/(1+np.exp(-ln)),0.95*(1-a*a)/(1+a*a))

def report(r,extra=''):
    c=r.charges(); X=r.rims(); return 'k=%.4f O=%.5f O2=%.3f a=%.4f nu=%.4f S=%.7g J1=%.7g J2=%.4g kerr %.1e xi2 %.1e axes %.0e %.0e %.0e rims %.3f %.3f its %d %s'%(r.kap,r.O1,r.O2,r.g.a,-1/r.g.yh,c['S'],c['J1'],c['J2'],c['kaperr'],r.xi2(),*axes(r),*X,r.its,extra)

DIP=float(os.environ.get('DIP','0'))                      # threshold of dipole(r) for the coordinate change regauged (0: never)
def go(r,kap,O1,O2=None,h0=0.10,verbose=True,tmax=1e9,hmin=1e-3,cb=None,maxit=8,tol=1e-8,hmax=0.3,pull=True):
    """continuation in (log kappa, log(Omega1-1), Omega2); every step uses the last solution, carried to the new grid, as reference metric"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),np.log(r.O1-1),r.O2]); P1=np.array([np.log(kap),np.log(O1-1),O2]); s=0.0; t0=time.time(); L=max(np.abs(P1-P0).max(),1e-12); h=min(1,h0/L); m=matched(r) if pull else None
    PT=float(os.environ.get('POL','0')); I0=int(os.environ.get('ITS','5')); maxit=max(maxit,I0+3)      # number of iterations up to which the step grows (most iterations reuse the LU factors)
    lr=lambda r:float(np.mean([np.log(v/(1-v)) for v in r.rims()])); track=CAR>=2 and not pull and abs(P1[1]-P0[1])>abs(P1[0]-P0[0]); car=CAR if CAR<3 else 1 if abs(P1[0]-P0[0])>=np.abs(P1-P0).max() else 2; fp=0 if car==2 and track and 'FP' not in os.environ else FP; rim=(lr(r),None) if track else None      # track: the ring radius a follows the measured rims (a running ahead of them makes noise grow)
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0); k,o=np.exp(q[0]),1+np.exp(q[1]); ok=False
        try:
            r.lu=None; a,nu=nudged(r.g.a,-1/r.g.yh,r.kap,r.O1,k,o,m)
            if track: x=np.log(r.g.a/(1-r.g.a)); y=np.log(a/(1-a))-x; y=.9*y if rim[1] is None else rim[1]*h; a=1/(1+np.exp(-x-y)); nu=min(nu,0.95*(1-a*a)/(1+a*a))
            w=carried(r,a,nu,k,o,q[2],car=car,fp=fp); ok=w.newton(tol=tol,maxit=maxit) and np.isfinite(w.u1).all()
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError) as ex: ok=False
        if ok:
            r=w; s+=h; rim=(lr(r),(lr(r)-rim[0])/h) if track else None; h=min(h*(1.5 if w.its<=I0 else 1.2 if w.its==I0+1 else 0.8),hmax/L); m=matched(r) if pull else None
            if DIP and dipole(r)>DIP:                                     # the horizon has moved toward the inner pole: change the x-coordinate
                r.lu=None; v=regauged(r,float(np.tanh((dipole(r)-DIP+1.5)/4)))
                if v.newton(tol=tol,maxit=maxit): r=v
            if PT and r.xi2()>PT:                                         # solve again with the solution itself as reference metric
                r.lu=None; v=carried(r,car=1,fp=0)
                if v.newton(tol=tol,maxit=maxit) and v.xi2()<r.xi2(): r=v
            if cb: cb(r)
            if verbose: print('  s=%.3f '%s+report(r,'match %.3f %.3f (%.0e) t=%.0f'%(*m,time.time()-t0) if m else ''),flush=True)
        else:
            h*=0.4
            if h*L<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True

def analytic(r,a,nu,kap,O1,O2=None,extra=None,n=None,beta=None,th=None):
    """initial guess for the analytic reference ring at new parameters: deviations u-b are transferred at fixed normalised patch positions"""
    go=r.g; O2=r.O2 if O2 is None else O2; gn=Grid(a,-1/nu,*(n or (go.n1,go.n2,go.m)),go.c); z=Ring(gn,kap,O1,O2,r.spin,r.beta if beta is None else beta); z.th=r.th if th is None else th; z.ref_analytic()
    if th is None: d1,d2=r.u1-r.b1,r.u2-r.b2
    else: t=Ring(go,r.kap,r.O1,r.O2,r.spin); t.th=th; t.ref_analytic(); d1,d2=r.u1-t.b1,r.u2-t.b2
    if extra is not None: d1=d1+extra[0]; d2=d2+extra[1]
    if n: 
        nx=lambda g:((g.x1+1)/(g.xc+1),(g.x2-g.xc)/(1-g.xc)); A,B=nx(go); C,D=nx(gn); d1=np.einsum('ia,fab,jb->fij',interp(A,C),d1.reshape(-1,go.n1,go.m),go.It1(gn.t1)).reshape(r.nf,-1); d2=np.einsum('ia,fab,jb->fij',interp(B,D),d2.reshape(-1,go.n2,go.m),go.It2(gn.t2)).reshape(r.nf,-1)
    z.u1=z.b1+d1; z.u2=z.b2+d2; return z

def goa(r,kap,O1,O2=None,h0=0.08,verbose=True,tmax=1e9,hmin=2e-3,cb=None,maxit=8,tol=1e-8,hmax=0.3,adapt=False):
    """continuation with the analytic reference metric, heuristic gauge and secant predictor; adapt=True: move a to lower xi^2; adapt='rim': a = geometric mean of the rim radii"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),np.log(r.O1-1),r.O2]); P1=np.array([np.log(kap),np.log(O1-1),O2]); s=0.0; t0=time.time(); L=max(np.abs(P1-P0).max(),1e-12); h=min(1,h0/L); prev=None
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0); k,o=np.exp(q[0]),1+np.exp(q[1]); ok=False
        try:
            a0=r.g.a if adapt!='rim' else float(np.clip(np.sqrt(np.prod(r.rims())),.9*r.g.a,1.1*r.g.a)); a,nu=nudged(a0,-1/r.g.yh,r.kap,r.O1,k,o); ex=None if prev is None else tuple(h/prev[0]*((x-y)-z) for x,y,z in ((r.u1,r.b1,prev[1]),(r.u2,r.b2,prev[2])))
            w=analytic(r,a,nu,k,o,q[2],ex); ok=w.newton(tol=tol,maxit=maxit) and np.isfinite(w.u1).all()
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): ok=False
        if ok:
            prev=(h,r.u1-r.b1,r.u2-r.b2); r=w; s+=h; h=min(h*(1.5 if w.its<=4 else 1.2 if w.its==5 else 0.8),hmax/L)
            if adapt==True:
                x0=r.xi2(); a0=r.g.a
                for f in ((1.02,1/1.02) if getattr(r,'dirn',1)>0 else (1/1.02,1.02)):
                    moved=False
                    while True:
                        try: w=analytic(r,min(r.g.a*f,.999),min(-1/r.g.yh,.95*(1-(r.g.a*f)**2)/(1+(r.g.a*f)**2)),r.kap,r.O1,r.O2); good=w.newton(tol=tol,maxit=6) and w.xi2()<0.8*x0
                        except (AssertionError,ValueError): good=False
                        if not good: break
                        x0=w.xi2(); w.dirn=1 if f>1 else -1; r=w; moved=True
                    if moved: prev=None; break
            if cb: cb(r)
            if verbose: print('  s=%.3f '%s+report(r,'t=%.0f'%(time.time()-t0)),flush=True)
        else:
            h*=0.4; prev=None
            if h*L<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True

def axes(r):
    """largest conical defects: |B/P2-1| at x=-1 and x=1, |A/(H P1)-1| at y=-1"""
    g=r.g; q1=r.full(np.einsum('i,fij->fj',interp(g.x1,-1.0)[0],r.u1.reshape(r.nf,g.n1,g.m))); q2=r.full(np.einsum('i,fij->fj',interp(g.x2,1.0)[0],r.u2.reshape(r.nf,g.n2,g.m)))
    q3=r.full(np.einsum('j,fij->fi',interp(g.s2,1.0)[0],r.u2.reshape(r.nf,g.n2,g.m))); b=np.array(rg.aux(g.x2[1:],-1.0+0*g.x2[1:],(g.a,g.yh,0,0,0,g.c))[3]); return np.abs(q1[3]/q1[4]-1).max(),np.abs(q2[3]/q2[4]-1).max(),np.abs(q3[2,1:]/q3[1,1:]/(1-b)-1).max()

def pole(r):
    """A at the outer pole of the horizon (x=-1,y=yh) relative to the reference metric; it goes to zero when the DeTurck gauge degenerates"""
    g=r.g; e=np.kron(interp(g.x1,-1.0)[0],g.It1(0.0)[0]); a,b=r.u1[2]@e,r.b1[2]@e; return float(np.exp(a-b) if rg.LOGV else a/b)

def follow(r,kap,O1,O2=None,h0=0.10,hmax=0.35,hmin=3e-3,tmax=1e9,maxit=8,tol=1e-8,target=1.5,band=0.3,cb=None,verbose=True):
    """continuation with the analytic reference metric; a is steered so that pole(r) stays near target.
    G = d pole/d ln a (secant), opt = ln(a/a_heuristic) at which pole=target (linear estimate), drift = change of opt per unit step length"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),np.log(r.O1-1),r.O2]); P1=np.array([np.log(kap),np.log(O1-1),O2]); s=0.0; t0=time.time(); L=max(np.abs(P1-P0).max(),1e-12); h=min(1,h0/L); prev=None
    G=getattr(r,'G',None); drift=getattr(r,'drift',0.0); nuo=np.log(-1/r.g.yh/heur(r.kap,r.O1)[1])
    def attempt(r,a,nu,k,o,o2,ex=None,m=maxit):
        try: w=analytic(r,a,nu,k,o,o2,ex); return w if w.newton(tol=tol,maxit=m) and np.isfinite(w.u1).all() and pole(w)>0.05 else None
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): return None
    def shift(r,dl,G):
        for _ in range(3):
            w=attempt(r,r.g.a*np.exp(dl),-1/r.g.yh,r.kap,r.O1,r.O2)
            if w: Gn=(pole(w)-pole(r))/dl; return w,(Gn if Gn>1 else G),True
            dl/=3
        return r,G,False
    def tune(r,G):
        for _ in range(4):
            if abs(pole(r)-target)<band: break
            r,G,ok=shift(r,float(np.clip((target-pole(r))/G,-.03,.03)),G)
            if not ok: break
        return r,G
    if not G: r,G,ok=shift(r,0.004,30.0)
    r,G=tune(r,G); opt=np.log(r.g.a/heur(r.kap,r.O1)[0])+np.clip((target-pole(r))/G,-.03,.03)
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0); k,o=np.exp(q[0]),1+np.exp(q[1]); ah,nh=heur(k,o); w=None
        ex=None if prev is None else tuple(h/prev[0]*((x-y)-z) for x,y,z in ((r.u1,r.b1,prev[1]),(r.u2,r.b2,prev[2])))
        for extra in (0.0,0.012):
            a=ah*np.exp(opt+np.clip(drift*h*L,-.04,.04)+extra); w=attempt(r,a,min(nh*np.exp(nuo),.95*(1-a*a)/(1+a*a)),k,o,q[2],ex)
            if w: break
        if w:
            its=w.its; w0=w; w,G=tune(w,G); on=np.log(w.g.a/ah)+np.clip((target-pole(w))/G,-.03,.03); drift=(on-opt)/(h*L); opt=on; prev=(h,r.u1-r.b1,r.u2-r.b2) if w is w0 else None; r=w; r.G,r.drift=G,drift; s+=h; h=min(h*(1.5 if its<=4 else 1.25 if its<=6 else 0.8),hmax/L)
            if cb: cb(r)
            if verbose: print('  s=%.3f '%s+report(r,'pole %.2f G %.0f t=%.0f'%(pole(r),G,time.time()-t0)),flush=True)
        else:
            h*=0.4; prev=None
            if h*L<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True

def to_spin2(r):
    """the same singly spinning solution as a member of the doubly spinning family (Omega2=0)"""
    z=Ring(r.g,r.kap,r.O1,0.0,2,r.beta); z.ref_analytic(); k=[z.act.index(i) for i in r.act]; z.u1[k]=r.u1; z.u2[k]=r.u2; z.G,z.drift=getattr(r,'G',None),0.0; return z

def dipole(r,u1=None,u2=None):
    """log of the ratio of g_phiphi/(1-x^2) between the inner (x=1) and the outer (x=-1) pole of the horizon"""
    g=r.g; a2=g.a**2; i=r.act.index(4); u1=r.u1 if u1 is None else u1; u2=r.u2 if u2 is None else u2; q1=u1[i]@np.kron(interp(g.x1,-1.0)[0],g.It1(0.0)[0]); q2=u2[i]@np.kron(interp(g.x2,1.0)[0],g.It2(0.0)[0]); W=lambda x:x*(1+a2)-g.yh*(1-a2); return float((q2-q1 if rg.LOGV else np.log(q2/q1))+2*np.log(W(-1)/W(1)))

def reload(fn):
    """stored solution together with its analytic reference metric"""
    z=Ring.load(fn); r=Ring(z.g,z.kap,z.O1,z.O2,z.spin,z.beta); r.th=z.th; r.ref_analytic(); r.u1,r.u2=z.u1,z.u2; return r
