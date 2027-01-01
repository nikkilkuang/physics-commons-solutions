"""Four-patch pseudospectral Newton solver for AdS5 black Saturns with common (kappa,Omega1,Omega2) (geometry: saturngeom.py).
P1: x in [-1,xc], ring horizon to infinity;  P2: x in [xc,xm], ring horizon to the psi-axis y=-1;  P3: x in [xm,1], ring horizon to the
circle u=um (straight line y=-x/xm);  P4: polar annulus uc<u<um around the hole.  Horizons and axes are regular singular lines without
nodes and without conditions; infinity is Dirichlet; interfaces are C0 and C1."""
from ringsolve import *
import saturngeom as sg, os
from ringsolve import ACT

def nodesB(n): return (1-np.cos(np.pi*np.arange(n)/(n-1)))/2
def mobius(alpha,beta): return float(np.sqrt(beta*(1+alpha)/(alpha*(1+beta))))
class Patch:
    """tensor grid; first index: s1 nodes (native coordinate c1 or polar w), second index: radial"""
    pass
def rad(t,mp): return t/(t+mp*(1-t))
def rinv(tau,mp): return mp*tau/(1-tau*(1-mp))
def rdiff(t,mp): D,D2=diffmat(t); w=t+mp*(1-t); f1=(mp/w**2)[:,None]; f2=(-2*mp*(1-mp)/w**3)[:,None]; return D/f1,D2/f1**2-f2/f1**3*D

MXS=float(os.environ.get('MXS','1'))     # default grading of the x-nodes of patch P3 toward the axis x=1 (inner pole of the ring; 1: none)
MXP=float(os.environ.get('MXP','1'))     # default grading of the angular nodes of the hole patch P4 toward the axis w=1 (1: none)
class SGrid:
    def __init__(s,a,yh,uc,n=(8,8,10,20,10,14),c=4.0,um=None,mx=None,mxp=None):
        """n=(n1,n2,n3,m,n4,m4); mx: grading of patch P3 (function graded of ringsolve.py)"""
        s.mx=MXS if mx is None else mx; s.mxp=MXP if mxp is None else mxp
        s.a,s.yh,s.uc,s.c,s.n=a,yh,uc,c,tuple(n); n1,n2,n3,m,n4,m4=n; a2=a*a; s.xc=-(1-a2)/(1+a2); s.uin=a2*(-yh-1)/(-yh+1); assert uc<s.uin and yh<-(1+a2)/(1-a2),'bad domain'
        s.um=um=np.sqrt(uc*s.uin) if um is None else um; s.xm=xm=(a2-um)/(a2+um); mp=float(np.sqrt(2/(1-yh))); s.mp=mp; s.P=[]
        for k,(x0,x1,n,kx,kt,c0,c1) in enumerate(((-1,s.xc,n1,'R','R',0.0,(1+a2)/(1-a2)),(s.xc,xm,n2,'B','G',-1.0,0.0),(xm,1,n3,'L','R',0.0,-1/xm))):
            p=Patch(); p.x0,p.x1,p.nx,p.nt=x0,x1,n,m; p.sx=nodesB(n) if kx=='B' else nodes(n,kx); p.qx=p.sx; p.mx=s.mx if k==2 else 1.
            if p.mx!=1: p.qx,p.sx=graded(n,p.mx,0.); w=WEIGHTS[p.sx.tobytes()]
            p.x=x0+(x1-x0)*p.sx
            if p.mx!=1: WEIGHTS[p.x.tobytes()]=w
            p.s=nodes(m,kt); p.t=rad(p.s,mp); p.mp=mp; X,TT=np.meshgrid(p.x,p.t,indexing='ij'); l=c0+c1*X-yh; p.top=(c0,c1)
            p.X,p.Y=X.ravel(),(yh+TT*l).ravel(); Dx,Dx2=diffmat(p.x); Dt,Dt2=rdiff(p.s,mp); I1,I2=np.eye(n),np.eye(m); l=l.ravel()[:,None]; t=TT.ravel()[:,None]; tx=-t*c1/l
            kx_,kxx,kt_,ktt,kxt=np.kron(Dx,I2),np.kron(Dx2,I2),np.kron(I1,Dt),np.kron(I1,Dt2),np.kron(Dx,Dt); p.D=[np.eye(n*m),kx_+tx*kt_,kt_/l,kxx+2*tx*kxt+tx**2*ktt+2*t*c1**2/l**2*kt_,kxt/l+tx/l*ktt-c1/l**2*kt_,ktt/l**2]; p.N=n*m; p.idx=np.arange(n*m).reshape(n,m); s.P.append(p)
        p=Patch(); p.nx,p.nt=n4,m4; p.qx=p.sx=nodes(n4,'G'); p.mx=s.mxp
        if p.mx!=1: d=1-p.qx+p.mx*p.qx; w=bary(p.qx)/d; p.sx=1-(1-p.qx)/d; WEIGHTS[p.sx.tobytes()]=w/np.abs(w).max()
        p.x=p.sx; p.mp=mobius(uc/(um-uc),(s.uin-um)/(um-uc)); p.s=nodes(m4,'R'); p.t=rad(p.s,p.mp); u=uc+(um-uc)*p.t; X,U=np.meshgrid(p.x,u,indexing='ij'); p.X,p.Y=U.ravel(),X.ravel()  # coordinates (u,w)
        Dw,Dw2=diffmat(p.x); Du,Du2=rdiff(p.s,p.mp); Du,Du2=Du/(um-uc),Du2/(um-uc)**2; I1,I2=np.eye(n4),np.eye(m4); p.D=[np.eye(n4*m4),np.kron(I1,Du),np.kron(Dw,I2),np.kron(I1,Du2),np.kron(Dw,Du),np.kron(Dw2,I2)]; p.N=n4*m4; p.idx=np.arange(p.N).reshape(n4,m4); s.P.append(p)
        P1,P2,P3,P4=s.P; P1.pde=P1.idx[:-1,:-1].ravel(); P2.pde=P2.idx[1:-1,:].ravel(); P3.pde=P3.idx[1:,:-1].ravel(); P4.pde=P4.idx[:,:-1].ravel()
        s.off=np.cumsum([0]+[p.N for p in s.P]); s.w3=(1/xm**2*P3.x**2-1)/(P3.x**2*(1/xm**2-1)); s.x4=1/np.sqrt((1/xm**2-1)*(1/(1/xm**2-1)-P4.x+1)) # x on the line y=-x/xm with given w: w=(sm^2-1/x^2)/(sm^2-1)
        s.x4=1/np.sqrt(1/xm**2-P4.x*(1/xm**2-1))
    def It(s,k,tau): p=s.P[k]; return interp(p.s,rinv(np.atleast_1d(tau),p.mp))

@functools.lru_cache(None)
def compiledS(spin):
    act=jnp.array(ACT[spin]); up=lambda ja: jnp.zeros((9,6)).at[act].set(ja); ax=(0,0,0,0,None); out=[]
    for f,met in ((sg.residualS,sg.smetric),(sg.residualP,sg.pmetric)):
        res=lambda ja,jb,x,y,par,f=f: f(up(ja),up(jb),x,y,par)[act]
        out.append((jax.jit(jax.vmap(res,ax)),jax.jit(jax.vmap(jax.jacfwd(res),ax)),jax.jit(jax.vmap(lambda ja,jb,x,y,par,met=met: sg.tensors_m(met,up(ja),up(jb),x,y,par)[2],ax))))
    return out
_refS=jax.jit(jax.vmap(sg.refS,(0,0,None))); _refP=jax.jit(jax.vmap(sg.refP,(0,0,None))); _M=jax.jit(jax.vmap(sg.ring_to_polar,(0,0,None)))
_Mw=jax.jit(jax.vmap(lambda u,w,par:(lambda f:(f(u),jax.jacfwd(f)(u)))(lambda u:sg.ring_to_polar(*sg.xy(u,w,par[0]),par)),(0,0,None)))
_xyu=jax.jit(jax.vmap(lambda u,w,a:jnp.stack(jax.jacfwd(lambda u:jnp.stack(sg.xy(u,w,a)))(u)),(0,0,None)))

class Saturn:
    def __init__(s,grid,kap,O1,O2=0.0,spin=1): s.g=grid; s.kap,s.O1,s.O2,s.spin=kap,O1,O2,spin; s.act=ACT[spin]; s.nf=len(s.act); s.lu=None; s.its=0
    @property
    def par(s): return jnp.array([s.g.a,s.g.yh,s.kap,s.O1,s.O2,s.g.c,s.g.uc])
    def reference(s): s.b=[np.array((_refS if k<3 else _refP)(p.X,p.Y,s.par))[:,list(s.act)].T for k,p in enumerate(s.g.P)]; s.u=[z.copy() for z in s.b]
    def qinf(s): return np.array([1,1,1,1,1,0,-s.O1,-s.O2,0.])[list(s.act)]
    def jets(s,k,u): p=s.g.P[k]; return np.stack([(u@d[p.pde].T).T for d in p.D],-1)
    def args(s,k):
        if not hasattr(s,'_jb'): s._jb=[s.jets(j,s.b[j]) for j in range(4)]
        p=s.g.P[k]; return s.jets(k,s.u[k]),s._jb[k],p.X[p.pde],p.Y[p.pde],s.par
    def coupling(s):
        """interface rows: list of (patch,row index array,function,[(patch,function,matrix)])"""
        if hasattr(s,'_cp'): return s._cp
        g=s.g; P1,P2,P3,P4=g.P; nf=s.nf; L=[]; i1=P1.idx[-1,:]; i2a=P2.idx[0,:]; i2b=P2.idx[-1,:]; i3=P3.idx[0,:]; full=lambda p,rows:np.eye(p.N)[rows]
        A21=g.It(1,P1.t[:-1]); A12=g.It(0,P2.t); A32=g.It(2,P2.t); A23=g.It(1,P3.t[:-1])
        for f in range(nf):
            L.append((0,i1[:-1],f,[(0,f,P1.D[1][i1[:-1]]),(1,f,-A21@P2.D[1][i2a])]))                # C1 at xc
            L.append((1,i2a,f,[(1,f,full(P2,i2a)),(0,f,-A12@full(P1,i1))]))                        # C0 at xc
            L.append((1,i2b,f,[(1,f,full(P2,i2b)),(2,f,-A32@full(P3,i3))]))                        # C0 at xm
            L.append((2,i3[:-1],f,[(2,f,P3.D[1][i3[:-1]]),(1,f,-A23@P2.D[1][i2b])]))                # C1 at xm
        # circle u=um
        j3=P3.idx[:,-1]; j4=P4.idx[:,-1]; E43=interp(P4.x,g.w3)@full(P4,j4); M=np.array(_M(P3.X[j3],P3.Y[j3],s.par)); mix=[s.act.index(i) for i in (2,3,5)]
        X34=interp(P3.sx,(g.x4-P3.x0)/(P3.x1-P3.x0)); u=np.full(P4.nx,g.um); M4,dM4=[np.array(z) for z in _Mw(u,P4.x,s.par)]; J=np.array(_xyu(u,P4.x,g.a)); Dn=J[:,0][:,None]*(X34@P3.D[1][j3])+J[:,1][:,None]*(X34@P3.D[2][j3])
        for f in range(nf):
            if f in mix:
                a=mix.index(f); L.append((2,j3,f,[(2,f,full(P3,j3))]+[(3,mix[b],-M[:,a,b][:,None]*E43) for b in range(3)]))
                sc=1/np.abs(M4[:,a,a])[:,None]; L.append((3,j4,f,[(2,f,-sc*Dn)]+[(3,mix[b],sc*(M4[:,a,b][:,None]*P4.D[1][j4]+dM4[:,a,b][:,None]*full(P4,j4))) for b in range(3)]))
            else: L.append((2,j3,f,[(2,f,full(P3,j3)),(3,f,-E43)])); L.append((3,j4,f,[(3,f,P4.D[1][j4]),(2,f,-Dn)]))
        s._cp=L; return L
    def residual(s):
        g=s.g; R=[np.zeros_like(u) for u in s.u]; C=compiledS(s.spin)
        for k,p in enumerate(g.P): R[k][:,p.pde]=np.array(C[0 if k<3 else 1][0](*s.args(k))).T
        for k,rows,f,terms in s.coupling(): R[k][f,rows]=sum(m@s.u[q][h] for q,h,m in terms)
        inf=g.P[0].idx[:,-1]; R[0][:,inf]=s.u[0][:,inf]-s.qinf()[:,None]; return np.concatenate([z.ravel() for z in R])
    def factor(s):
        s.lu=None; g=s.g; nf=s.nf; C=compiledS(s.spin); o=nf*g.off; n=o[-1]; M=np.zeros((n,n),order='F')
        for k,p in enumerate(g.P):
            J=batched(C[0 if k<3 else 1][1],s.args(k)); D=np.stack([d[p.pde] for d in p.D])
            for e in range(nf):
                for f in range(nf): M[o[k]+e*p.N+p.pde,o[k]+f*p.N:o[k]+(f+1)*p.N]=np.einsum('nk,knj->nj',J[:,e,f],D)
        for k,rows,f,terms in s.coupling():
            for q,h,m in terms: N=g.P[q].N; M[o[k]+f*g.P[k].N+rows,o[q]+h*N:o[q]+(h+1)*N]=m
        N1=g.P[0].N; inf=g.P[0].idx[:,-1]
        for e in range(nf): M[e*N1+inf]=0; M[e*N1+inf,e*N1+inf]=1
        s.rs=1/np.maximum(M.max(1),-M.min(1)); M*=s.rs[:,None]; s.lu=sla.lu_factor(M,overwrite_a=True,check_finite=False)
    def newton(s,tol=1e-9,maxit=9,verbose=False,dmax=1.0,chord=2e-3):
        last=1e99; reuse=False; o=s.nf*s.g.off
        for it in range(maxit):
            s.its=it+1; t0=time.time(); R=s.residual()
            if not np.isfinite(R).all(): return False
            if not (reuse and s.lu is not None): s.factor()
            d=-sla.lu_solve(s.lu,s.rs*R,check_finite=False); big=np.abs(d).max()
            if not np.isfinite(big) or big>(1e3 if REG else 100): 
                if verbose: print('   it %d |R| %.2e |du| %.2e'%(it,np.abs(s.rs*R).max(),big))
                return False
            U=np.concatenate([u.ravel() for u in s.u]); damp=min(1,dmax/(np.abs(d)/np.maximum(1,np.abs(U))).max()) if REG else min(1,dmax/big)
            for k in range(4): s.u[k]=s.u[k]+damp*d[o[k]:o[k+1]].reshape(s.nf,-1)
            if verbose: print('   it %d |R| %.2e |du| %.2e damp %.2f lu %d (%.1fs)'%(it,np.abs(s.rs*R).max(),big,damp,not reuse,time.time()-t0),flush=True)
            if big<tol or (big<1e-6 and big>0.3*last): return True
            reuse=big<chord and (not reuse or big<0.2*last); last=big
        return big<1e-6
    def full(s,u): q=np.zeros((9,)+u.shape[1:]); q[list(s.act)]=u; return q
    def charges(s,nq=40):
        g=s.g; a,yh,uc=g.a,g.yh,g.uc; a2=a*a; t,w=np.polynomial.legendre.leggauss(nq); t=(t+1)/2; w=w/2; out={}; S=J1=J2=0; kr=[]
        for k in range(3):
            p=g.P[k]; e=g.It(k,0.0)[0]; d=1-t+p.mx*t; q=1-(1-t)/d; x=p.x0+(p.x1-p.x0)*q; wx=w*(p.x1-p.x0)*p.mx/d**2; T,P1,A,B,P2,F,W1,W2,Q=s.full((s.u[k].reshape(s.nf,p.nx,p.nt)@e)@interp(p.sx,q).T); W=x*(1+a2)-yh*(1-a2); V=x*(1-a2)-yh*(1+a2); Hc=1-np.array(sg.bc_u(-a2*(x+yh)/(x-yh),uc)); Hp=(1-a2)*(4/W-3/(W+g.c*a2)); Y=yh*yh-1; X=1-x*x
            dA=(2*pi)**2*(2*a)**3*np.sqrt(Y*P1*P2*B)/W**3; kr.append(V*Hp*np.sqrt(Hc*T*Y/A)/(4*a)); nN=W**2*np.sqrt(Y)/(2*a*V*np.sqrt(A*T*Hc)); K=4*a2/W**2; gpp=K*(Y*P1+X*P2*(Y*Q)**2); gpf=K*X*P2*Y*Q; gff=K*X*P2
            S+=np.sum(wx*dA)/4; J1-=np.sum(wx*dA*nN*Hp*Hc*(gpp*W1+gpf*W2))/(16*pi); J2-=np.sum(wx*dA*nN*Hp*Hc*(gpf*W1+gff*W2))/(16*pi)
        p=g.P[3]; e=interp(p.s,0.0)[0]; T,P1,A,B,P2,F,W1,W2,Q=s.full((s.u[3].reshape(s.nf,p.nx,p.nt)@e)@interp(p.x,t).T); x,y=[np.array(z) for z in sg.xy(uc,t,a)]; Hr=1-np.array(rg.aux(x,y,(a,yh,0,0,0,g.c))[3]); h1=1/uc+4/(1-uc); k4=4*uc/(1-uc)**2; Y=y*y-1
        dA=(2*pi)**2*4*uc**1.5*np.sqrt(B*P1*P2)/(1-uc)**3; kc=.5*(1+uc)*h1*np.sqrt(Hr*T*uc/A); nN=(1-uc)**2*np.sqrt(uc)/((1+uc)*np.sqrt(A*Hr*T)); gpp=k4*(t*P1+(1-t)*P2*(Y*Q)**2); gpf=k4*(1-t)*P2*Y*Q; gff=k4*(1-t)*P2
        Sc=np.sum(w*dA)/4; J1c=-np.sum(w*dA*nN*Hr*h1*(gpp*W1+gpf*W2))/(16*pi); J2c=-np.sum(w*dA*nN*Hr*h1*(gpf*W1+gff*W2))/(16*pi); kr=np.concatenate(kr)
        return dict(S=S+Sc,J1=J1+J1c,J2=J2+J2c,Sr=S,J1r=J1,J2r=J2,Sc=Sc,J1c=J1c,J2c=J2c,T=s.kap/(2*pi),kr=np.abs(kr/s.kap-1).max(),kc=np.abs(kc/s.kap-1).max())
    def xi2(s): C=compiledS(s.spin); return [float(np.abs(np.array(C[0 if k<3 else 1][2](*s.args(k)))).max()) for k in range(4)]
    def pole(s): p=s.g.P[0]; e=np.kron(interp(p.sx,0.0)[0],s.g.It(0,0.0)[0]); return float(s.u[0][2]@e/(s.b[0][2]@e))
    def polec(s): """A of the hole horizon at the two axes relative to the reference"""; p=s.g.P[3]; e=interp(p.s,0.0)[0]; z=(s.u[3][2].reshape(p.nx,p.nt)@e); return tuple(interp(p.x,np.array([0.,1.]))@z)
    def save(s,fn): g=s.g; np.savez_compressed(fn,mx=g.mx,mxp=g.mxp,a=g.a,yh=g.yh,uc=g.uc,um=g.um,n=g.n,c=g.c,kap=s.kap,O1=s.O1,O2=s.O2,spin=s.spin,**{'u%d'%k:s.u[k] for k in range(4)})
    @staticmethod
    def load(fn): z=np.load(fn); r=Saturn(SGrid(float(z['a']),float(z['yh']),float(z['uc']),tuple(int(v) for v in z['n']),float(z['c']),float(z['um']),float(z['mx']) if 'mx' in z else 1.,float(z['mxp']) if 'mxp' in z else 1.),float(z['kap']),float(z['O1']),float(z['O2']),int(z['spin'])); r.reference(); r.u=[z['u%d'%k].copy() for k in range(4)]; return r

def reportS(r,extra=''): c=r.charges(); x=r.xi2(); extra='axes '+' '.join('%.0e'%v for v in axesS(r))+' '+extra; return 'k=%.4f O=%.5f O2=%.2f a=%.4f nu=%.4f uc=%.5f S=%.6g J1=%.6g | ring %.6g %.6g hole %.6g %.6g kerr %.1e %.1e xi2 %.0e %.0e %.0e %.0e pole %.2f polec %.2f %.2f its %d %s'%(r.kap,r.O1,r.O2,r.g.a,-1/r.g.yh,r.g.uc,c['S'],c['J1'],c['Sr'],c['J1r'],c['Sc'],c['J1c'],c['kr'],c['kc'],*x,r.pole(),*r.polec(),r.its,extra)

def ring_dev(r,x,y):
    """deviation of a ring solution from its reference metric at points (x,y)"""
    g=r.g; out=np.zeros((9,len(x))); i=x<=g.xc; sl=(1+g.a**2)/(1-g.a**2)
    for sel,d,X0,X1,xs,n,It,top in ((i,r.u1-r.b1,-1,g.xc,g.x1,g.n1,g.It1,sl*x),(~i,r.u2-r.b2,g.xc,1,g.x2,g.n2,g.It2,-1+0*x)):
        if sel.any(): out[np.ix_(list(r.act),np.where(sel)[0])]=np.einsum('ki,fij,kj->fk',interp(xs,x[sel]),d.reshape(r.nf,n,g.m),It((y[sel]-g.yh)/(top[sel]-g.yh)))
    return out

def superpose(r,uc,n=(8,8,10,20,10,14)):
    """ring solution r plus a small central hole with the same kappa, Omega: initial guess"""
    s=Saturn(SGrid(r.g.a,r.g.yh,uc,n,r.g.c),r.kap,r.O1,r.O2,r.spin); s.reference()
    for k in range(3): p=s.g.P[k]; s.u[k]=s.b[k]+ring_dev(r,p.X,np.minimum(p.Y,-1e-15-1))[list(s.act)]
    p=s.g.P[3]; x,y=[np.array(z) for z in jax.vmap(lambda u,w:jnp.stack(sg.xy(u,w,s.g.a)))(p.X,p.Y).T]; d=ring_dev(r,x,y); M=np.array(_M(x,y,s.par)); z=np.linalg.solve(M,d[[2,3,5]].T[...,None])[...,0].T; d[[2,3,5]]=z; s.u[3]=s.b[3]+d[list(s.act)]; return s

def hole_uc(S): r=(2*S/pi**2)**(1/3); return (r/(1+np.sqrt(1+r*r)))**2
def transfer(r,a,nu,uc,kap,O1,O2,extra=None,n=None):
    """guess on a new grid: deviations from the reference carried at fixed normalised patch positions"""
    z=Saturn(SGrid(a,-1/nu,uc,n or r.g.n,r.g.c,mx=r.g.mx if n is None else None,mxp=r.g.mxp if n is None else None),kap,O1,O2,r.spin); z.reference()
    for k in range(4):
        d=r.u[k]-r.b[k]; d=d if extra is None else d+extra[k]
        if n is not None and (tuple(n)!=tuple(r.g.n) or z.g.mx!=r.g.mx or z.g.mxp!=r.g.mxp):
            p,q=r.g.P[k],z.g.P[k]; d=np.einsum('ia,fab,jb->fij',interp(p.sx,q.sx),d.reshape(r.nf,p.nx,p.nt),interp(p.s,q.s)).reshape(r.nf,-1)
        z.u[k]=z.b[k]+d
    return z

def followS(r,kap,O1,O2=None,h0=0.08,hmax=0.35,hmin=4e-3,tmax=1e9,maxit=8,tol=1e-8,target=1.5,band=0.3,cb=None,verbose=True):
    """continuation as in ringsolve.follow; uc follows the size of the hole"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),np.log(r.O1-1),r.O2]); P1=np.array([np.log(kap),np.log(O1-1),O2]); s=0.0; t0=time.time(); L=max(np.abs(P1-P0).max(),1e-12); h=min(1,h0/L); prev=None
    G=getattr(r,'G',None); drift=getattr(r,'drift',0.0); du=getattr(r,'du',0.0); nuo=np.log(-1/r.g.yh/heur(r.kap,r.O1)[1])
    def attempt(r,a,nu,uc,k,o,o2,ex=None,m=maxit):
        try: w=transfer(r,a,nu,uc,k,o,o2,ex); return w if w.newton(tol=tol,maxit=m) and all(np.isfinite(z).all() for z in w.u) and w.pole()>0.05 and min(w.polec())>0.02 else None
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): return None
    def shift(r,dl,G):
        for _ in range(3):
            w=attempt(r,r.g.a*np.exp(dl),-1/r.g.yh,r.g.uc,r.kap,r.O1,r.O2)
            if w: Gn=(w.pole()-r.pole())/dl; return w,(Gn if Gn>1 else G),True
            dl/=3
        return r,G,False
    def tune(r,G):
        for _ in range(4):
            if abs(r.pole()-target)<band: break
            r,G,ok=shift(r,float(np.clip((target-r.pole())/G,-.03,.03)),G)
            if not ok: break
        return r,G
    if not G: r,G,ok=shift(r,0.004,30.0)
    r,G=tune(r,G); opt=np.log(r.g.a/heur(r.kap,r.O1)[0])+np.clip((target-r.pole())/G,-.03,.03); lu=np.log(hole_uc(r.charges()['Sc']))
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0); k,o=np.exp(q[0]),1+np.exp(q[1]); ah,nh=heur(k,o); w=None; ex=None if prev is None else [h/prev[0]*((x-y)-z) for x,y,z in zip(r.u,r.b,prev[1])]
        for extra in (0.0,0.012):
            a=ah*np.exp(opt+np.clip(drift*h*L,-.04,.04)+extra); uc=np.exp(lu+np.clip(du*h*L,-.3,.3)); w=attempt(r,a,min(nh*np.exp(nuo),.95*(1-a*a)/(1+a*a)),uc,k,o,q[2],ex)
            if w: break
        if w:
            its=w.its; w0=w; w,G=tune(w,G); on=np.log(w.g.a/ah)+np.clip((target-w.pole())/G,-.03,.03); drift=(on-opt)/(h*L); opt=on; ln=np.log(hole_uc(w.charges()['Sc'])); du=(ln-lu)/(h*L); lu=ln
            prev=(h,[x-y for x,y in zip(r.u,r.b)]) if w is w0 else None; r=w; r.G,r.drift,r.du=G,drift,du; s+=h; h=min(h*(1.5 if its<=4 else 1.25 if its<=6 else 0.8),hmax/L)
            if cb: cb(r)
            if verbose: print('  s=%.3f '%s+reportS(r,'G %.0f t=%.0f'%(G,time.time()-t0)),flush=True)
        else:
            h*=0.4; prev=None
            if h*L<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True

# ---- previous solution as reference metric, fixed coordinate domain (a,yh,uc,um) ----
def filt(U,p,fp): return modal_filter(U,p.qx,p.s,fp)
def horizon_kappa(s):
    """surface gravity of the ring horizon as a function of x on patches 1-3 (at the nodes) and of the hole horizon as a function of w"""
    g=s.g; a,yh,uc=g.a,g.yh,g.uc; a2=a*a; out=[]
    for k in range(3):
        p=g.P[k]; e=g.It(k,0.0)[0]; q=s.full((s.u[k].reshape(s.nf,p.nx,p.nt)@e)); x=p.x; W=x*(1+a2)-yh*(1-a2); V=x*(1-a2)-yh*(1+a2); Hc=1-np.array(sg.bc_u(-a2*(x+yh)/(x-yh),uc)); Hp=(1-a2)*(4/W-3/(W+g.c*a2)); out.append(V*Hp*np.sqrt(Hc*q[0]*(yh*yh-1)/q[2])/(4*a))
    p=g.P[3]; e=interp(p.s,0.0)[0]; q=s.full(s.u[3].reshape(s.nf,p.nx,p.nt)@e); x,y=[np.array(z) for z in sg.xy(uc,p.x,a)]; Hr=1-np.array(rg.aux(x,y,(a,yh,0,0,0,g.c))[3]); h1=1/uc+4/(1-uc); out.append(.5*(1+uc)*h1*np.sqrt(Hr*q[0]*uc/q[2])); return out
FD=float(os.environ.get('FD','1'))       # factor by which the cross term F of the reference metric is reduced in every step (1: not at all)
def axesS(r):
    """largest conical defects of a Saturn: |B/P2-1| at x=-1 (P1) and x=1 (P3), |A/(Hr P1)-1| at y=-1 (P2), |B/P1-1| at w=0 and |B/P2-1| at w=1 (P4)"""
    g=r.g; P1,P2,P3,P4=g.P; v=lambda k,ax,s0:(lambda p,U:r.full(np.einsum('i,fij->fj',interp(p.sx,s0)[0],U) if ax==0 else np.einsum('j,fij->fi',interp(p.s,s0)[0],U)))(g.P[k],r.u[k].reshape(r.nf,g.P[k].nx,g.P[k].nt)); d=lambda a,b:float(np.abs(a/b-1).max())
    q1,q3,q2,q4,q5=v(0,0,0.0),v(2,0,1.0),v(1,1,1.0),v(3,0,0.0),v(3,0,1.0); Hr=1-np.array(rg.aux(P2.x,-1.0+0*P2.x,(g.a,g.yh,0,0,0,g.c))[3]); return d(q1[3],q1[4]),d(q3[3],q3[4]),d(q2[2],Hr*q2[1]),d(q4[3],q4[1]),d(q5[3],q5[4])

def regularS(UU,g):
    """remove the conical defects that filtering and interpolation leave in a reference metric: factors of the scalars P2 (phi-axes: B=P2 at x=-1, x=1, w=1) and P1 (psi-axis: A=Hr P1 at y=-1,
    B=P1 at w=0) that are 1 at the other interfaces and agree on the interfaces between P2, P3 and P4"""
    if not REG: return UU
    P1,P2,P3,P4=g.P; V=[U.reshape(9,p.nx,p.nt) for U,p in zip(UU,g.P)]; L=np.log; s3=P3.sx; s4=(g.x4-P3.x0)/(P3.x1-P3.x0); h=lambda s:(1-s*s)**2
    V[0][4]*=np.exp(((1-P1.sx)**2)[:,None]*(interp(P1.sx,0.0)[0]@L(V[0][3]/V[0][4]))[None,:])
    l3=interp(P3.sx,1.0)[0]@L(V[2][3]/V[2][4]); l4=interp(P4.sx,1.0)[0]@L(V[3][3]/V[3][4]); V[2][4]*=np.exp((s3**2)[:,None]*l3[None,:]); V[3][4]*=np.exp((s4**2)[:,None]*l4[None,:])
    Hr=1-np.array(rg.aux(P2.x,-1.0+0*P2.x,(g.a,g.yh,0,0,0,g.c))[3]); v=L(V[1][2]/V[1][1])@interp(P2.s,1.0)[0]-L(Hr); v[0]=0; v4=interp(P4.sx,0.0)[0]@L(V[3][3]/V[3][1])
    V[1][1]*=np.exp((P2.t**2)[None,:]*v[:,None]); V[2][1]*=np.exp((P3.t**2)[None,:]*(v[-1]*h(s3))[:,None]); V[3][1]*=np.exp(h(s4)[:,None]*v4[None,:]); return [W.reshape(9,-1) for W in V]

def carriedS(r,kap,O1,O2=None,n=None,spin=None,fp=18):
    """initial guess and reference metric at new (kappa,Omega1,Omega2) from the solution r, same coordinate domain; optional new resolution n"""
    g=r.g; O2=r.O2 if O2 is None else O2; spin=spin or r.spin; gn=g if n is None or (tuple(n)==tuple(g.n) and g.mx==MXS and g.mxp==MXP) else SGrid(g.a,g.yh,g.uc,n,g.c,g.um); z=Saturn(gn,kap,O1,O2,spin); a=g.a; z.u=[]; UU=[]
    for k in range(4):
        p,q=g.P[k],gn.P[k]; U=r.full(filt(r.u[k],p,fp)).reshape(9,p.nx,p.nt)
        if gn is not g: U=np.einsum('ia,fab,jb->fij',interp(p.sx,q.sx),U,interp(p.s,q.s))
        UU.append(U.reshape(9,-1))
    t=Saturn(gn,r.kap,r.O1,r.O2,2); t.u=[U.copy() for U in UU]; ks=horizon_kappa(t if gn is not g else r)          # surface gravities on the nodes of the new grid
    for k in range(4):
        p,q=gn.P[k],gn.P[k]; U=UU[k]; X,Y=q.X,q.Y
        if k<3: x,y=X,Y; u=-a*a*(x+y)/(x-y); w=(y*y-1)/(y*y-x*x)
        else: u,w=X,Y; x,y=[np.array(v) for v in sg.xy(u,w,a)]
        b=np.array(rg.aux(x,y,(a,g.yh,0,0,0,g.c))[3]); bc=np.array(sg.bc_u(u,g.uc)); Hr,Hc=1-b,1-bc; pr=Hc/(Hc+Hr); H=Hr*Hc
        if k<3: kr=interp(p.sx,(x-p.x0)/(p.x1-p.x0))@ks[k]
        else: P3=gn.P[2]; kr=interp(P3.sx,(x-P3.x0)/(P3.x1-P3.x0))@ks[2]
        kc=interp(gn.P[3].x,w)@ks[3]; U[0]*=(1+b*pr*((kap/kr)**2-1))*(1+bc*(1-pr)*((kap/kc)**2-1)); W1=U[6].copy(); U[6]*=O1/r.O1
        if FD<1: chi=(1-g.um/u)**2 if k<3 else (1-(u-g.uc)/(g.um-g.uc))**2; U[5]*=1-(1-FD)*chi        # damping of the cross term of the reference metric (C1 at u=um)
        if spin==2:
            if r.O2!=0: U[7]*=O2/r.O2; U[8]*=O2/r.O2
            else: U[7]=O2*(W1/r.O1)*(2+H*W1/r.O1); U[8]=0
        z.u.append(U)
    z.u=[U[list(z.act)] for U in regularS(z.u,gn)]
    inf=gn.P[0].idx[:,-1]; z.u[0][:,inf]=z.qinf()[:,None]; z.b=[v.copy() for v in z.u]; return z
def goS(r,kap,O1,O2=None,h0=0.06,hmax=0.2,hmin=3e-3,tmax=1e9,maxit=8,tol=1e-8,cb=None,verbose=True):
    """continuation in (log kappa,log(Omega1-1),Omega2) with the previous solution as reference metric"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),np.log(r.O1-1),r.O2]); P1=np.array([np.log(kap),np.log(O1-1),O2]); s=0.0; t0=time.time(); L=max(np.abs(P1-P0).max(),1e-12); h=min(1,h0/L); PT=float(os.environ.get('POL','0')); I0=int(os.environ.get('ITS','5')); maxit=max(maxit,I0+3)
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0)
        try: w=carriedS(r,np.exp(q[0]),1+np.exp(q[1]),q[2]); ok=w.newton(tol=tol,maxit=maxit) and all(np.isfinite(z).all() for z in w.u)
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): ok=False
        if ok:
            r=w; s+=h; h=min(h*(1.5 if w.its<=I0 else 1.2 if w.its==I0+1 else 0.8),hmax/L)
            if PT and (max(r.xi2())>PT or max(axesS(r))>PT):                # solve again with the solution itself (axes made regular) as reference metric
                v=carriedS(r,r.kap,r.O1,r.O2)
                if v.newton(tol=tol,maxit=maxit) and max(v.xi2())<max(r.xi2()): r=v
            if cb: cb(r)
            if verbose: print('  s=%.3f '%s+reportS(r,'t=%.0f'%(time.time()-t0)),flush=True)
        else:
            h*=0.4
            if h*L<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True
def loadS(fn):
    """stored Saturn with its own metric as reference"""
    r=Saturn.load(fn); r.b=[v.copy() for v in r.u]; return r
