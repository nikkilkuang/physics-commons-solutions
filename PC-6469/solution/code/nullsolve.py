"""Newton solver for the limit Omega1 -> 1 of the AdS5 black rings (geometry: nullgeom.py; grids, patches and Newton iteration: ringsolve.py)."""
from ringsolve import *
from ringsolve import _refdip
import nullgeom as ng

@functools.lru_cache(None)
def compiled_lim(spin):
    act=jnp.array(ACT[spin]); up=lambda ja: jnp.zeros((9,6)).at[act].set(ja); ax=(0,0,0,0,None)
    res=lambda ja,jb,x,y,par: ng.residual(up(ja),up(jb),x,y,par)[act]
    return jax.jit(jax.vmap(res,ax)),jax.jit(jax.vmap(jax.jacfwd(res),ax)),jax.jit(jax.vmap(lambda ja,jb,x,y,par: ng.tensors(up(ja),up(jb),x,y,par)[2],ax))
_ref=jax.jit(jax.vmap(ng.refq,(0,0,None)))
def enc(q):
    """physical functions -> nodal unknowns (log A, log B, log P2 if LOGV=1)"""
    q=np.array(q,float)
    if rg.LOGV: q[2:5]=np.log(q[2:5])
    return q

class NRing(Ring):
    """solution of the limit problem; parameters kap,O2 (physical), w and Yh=-g.yh (gauge)"""
    def __init__(s,grid,kap,O2=0.0,w=0.3,spin=1): super().__init__(grid,kap,1.0,O2,spin); s.w=w
    @property
    def par(s): return jnp.array([s.w,s.g.yh,s.kap,0.0,s.O2,s.g.c])
    def fun(s): return compiled_lim(s.spin)
    def binf(s):
        x=s.g.X1[s.g.inf]; o=np.ones_like(x); return enc(np.stack([(1-x*x*(1+2*s.w))/(1+x*x),0*o,o,o,o,0*o,o,-s.O2*o,0*o])[list(s.act)])
    def full(s,u):
        q=np.zeros((9,)+u.shape[1:]); q[list(s.act)]=u
        if rg.LOGV: q[2:5]=np.exp(q[2:5])
        return q
    def ref_analytic(s):
        g=s.g; s.b1=enc(np.array(_ref(g.X1,g.Y1,s.par))[:,list(s.act)].T); s.b2=enc(np.array(_ref(g.X2,g.Y2,s.par))[:,list(s.act)].T); s.b1[:,g.inf]=s.binf(); s.u1,s.u2=s.b1.copy(),s.b2.copy()
    def charges(s):
        """s,j,j2 per unit length in z; limits Se=lim S(Omega1-1), f=lim J1(Omega1-1)^2, J2e=lim J2(Omega1-1); ratio=S/S*_K"""
        g=s.g; x,wt,(T,P,A,B,P2,F,U,W2,Q)=s.horizon(); Y=-g.yh; c=g.c; W=x+Y; n=1+Y*Y; X2=1-x*x; bY=(1+4*c*Y/(W*(W+c)))/Y
        with np.errstate(all='ignore'): dA=Y*Y*np.sqrt(P*P2*B/n)/W**3; kap=0.5*np.sqrt(T*n/A)*Y*bY; nN=W*W*Y/np.sqrt(A*T*n)
        ss=pi/2*np.sum(wt*dA); j=np.sum(wt*dA*nN*bY*(U-X2*P2*W2*Q)*Y*Y/W**2)/8; j2=-np.sum(wt*dA*nN*bY*X2*P2*W2/W**2)/8; w=s.w
        Se,f,J2e=2*pi*w*ss,2*pi*w*w*j,2*pi*w*j2; D=2*f+s.kap*Se/(2*pi)+s.O2*J2e                      # D=lim (E-J1)e; long holes with Omega1=1: S*=pi(D^2-J2^2)/D
        return dict(S=Se,f=f,J2=J2e,D=D,ratio=Se*D/(pi*(D*D-J2e**2)),kaperr=np.abs(kap/s.kap-1).max())
    def save(s,fn): g=s.g; np.savez_compressed(fn,logv=rg.LOGV,mx=g.mx,mxo=g.mxo,mp=g.mp,w=s.w,yh=g.yh,n1=g.n1,n2=g.n2,m=g.m,c=g.c,kap=s.kap,O2=s.O2,spin=s.spin,u1=s.u1,u2=s.u2)
    @staticmethod
    def load(fn):
        z=np.load(fn); r=NRing(NGrid(float(z['yh']),int(z['n1']),int(z['n2']),int(z['m']),float(z['c']),float(z['mp']),float(z['mx']),float(z['mxo']) if 'mxo' in z else 1.0),float(z['kap']),float(z['O2']),float(z['w']),int(z['spin'])); u=[z['u1'].copy(),z['u2'].copy()]; old=int(z['logv']) if 'logv' in z else 0
        if old!=rg.LOGV:
            for v in u: v[2:5]=np.exp(v[2:5]) if old else np.log(v[2:5])
        r.u1,r.u2=u; r.b1,r.b2=r.u1.copy(),r.u2.copy(); return r

def NGrid(yh,n1,n2,m,c=1.0,mp=None,mx=None,mxo=None): return Grid(0.0,yh,n1,n2,m,c,mp,mx,lim=True,mxo=mxo)

def rep(r):
    c=r.charges(); return 'k=%.4f O2=%.3f w=%.3f Yh=%.3f Se=%.7g f=%.7g J2e=%.5g S/S*=%.5f kerr %.1e xi2 %.1e axes %.0e %.0e shift %.2f its %d'%(r.kap,r.O2,r.w,-r.g.yh,c['S'],c['f'],c['J2'],c['ratio'],c['kaperr'],r.xi2(),*axes_lim(r),shift_lim(r),r.its)

FD=float(os.environ.get('FD','1'))                                    # factor applied to the cross term F when a solution is carried over as reference metric (<1: keeps the gauge from shearing)
RX=float(os.environ.get('RX','0'))                                    # relaxation of the carried reference metric toward the analytic one per step
def yhor(kap): return 1+2.3*kap**1.15                                  # gauge: horizon position as a function of kappa (thin strings: 2 sqrt(3) kappa for w=1/3)

def carried_lim(r,kap=None,O2=None,Yh=None,w=None,n=None,spin=None,mx=None,mxo=None):
    """reference metric and initial guess at new parameters, gauge and resolution from the solution r (counterpart of ringsolve.carried)"""
    go=r.g; kap=kap or r.kap; O2=r.O2 if O2 is None else O2; w=w or r.w; Yh=Yh or -go.yh; Yo=-go.yh; spin=spin or r.spin; gn=NGrid(-Yh,*(n or (go.n1,go.n2,go.m)),go.c,mx=mx or go.mx,mxo=mxo or go.mxo); z=NRing(gn,kap,O2,w,spin); out=[]
    f1=modal_filter(r.u1,go.q1,go.s1,FP); f2=modal_filter(r.u2,go.q2,go.s2,FP); H=lambda x,y,p:1-np.array(ng.aux(x,y,p)[4])
    for p,(X,yn) in enumerate(((gn.X1,gn.Y1),(gn.X2,gn.Y2))):
        Y=-yn; y=-(Y+(Yo-Yh)*Y*(X+Y)/(Yh*(X+Yh)))
        if p==0: q=np.einsum('ki,fij,kj->fk',interp(go.x1,X),f1.reshape(r.nf,go.n1,go.m),go.It1((y+Yo)/(X+Yo)))
        else: q=np.einsum('ki,fij,kj->fk',interp(go.x2,X),f2.reshape(r.nf,go.n2,go.m),go.It2((y+Yo)/Yo))
        q=r.full(q)
        ho,hn=H(X,y,(r.w,go.yh,0,0,0,go.c)),H(X,yn,(w,gn.yh,0,0,0,gn.c)); ra=ho/hn; w2=ho*q[7]+r.O2; b=1-hn; w2=w2*(O2/r.O2) if r.O2!=0 else O2*b
        q=np.stack([q[0]*ra+2*(r.w-w)*Y*Y/(1+Y*Y),q[1],q[2]/ra,q[3],q[4],FD*q[5],q[6]*ra,(w2-O2)/hn,q[8]*(O2/r.O2 if r.O2!=0 else 1)])
        if RX: qa=np.array(_ref(X,yn,jnp.array([w,gn.yh,kap,0.0,O2,gn.c]))).T; q=(1-RX)*q+RX*qa
        q=regular(q,gn,p,X,yn)
        n1,e=(gn.n1,gn.It1(0.0)[0]) if p==0 else (gn.n2,gn.It2(0.0)[0]); Th,Ah=q[0].reshape(n1,gn.m)@e,q[2].reshape(n1,gn.m)@e; xs=X.reshape(n1,gn.m)[:,0]; Wh=xs+Yh
        k2=0.25*Th*(1+Yh**2)/Ah*(1+4*gn.c*Yh/(Wh*(Wh+gn.c)))**2; q[0]*=1+b*(np.repeat(kap**2/k2,gn.m)-1); out.append(q[list(z.act)])
    z.b1,z.b2=[enc(q) for q in out]; z.b1[:,gn.inf]=z.binf(); z.u1,z.u2=z.b1.copy(),z.b2.copy(); return z

def poles(r):
    """P2 at the outer and the inner pole of the horizon"""
    g=r.g; k=list(r.act).index(4); a=r.u1[k]@np.kron(interp(g.x1,-1.0)[0],g.It1(0.0)[0]); b=r.u2[k]@np.kron(interp(g.x2,1.0)[0],g.It2(0.0)[0]); return (np.exp(a),np.exp(b)) if rg.LOGV else (a,b)
def shift_lim(r):
    """ln of the ratio of g_phiphi/(1-x^2) between the inner and the outer pole of the horizon"""
    a,b=poles(r); Y=-r.g.yh; return float(np.log(b/a)+2*np.log((Y-1)/(Y+1)))
def axes_lim(r):
    """largest conical defects |B/P2-1| at x=-1 and x=1"""
    g=r.g; q1=r.full(np.einsum('i,fij->fj',interp(g.x1,-1.0)[0],r.u1.reshape(r.nf,g.n1,g.m))); q2=r.full(np.einsum('i,fij->fj',interp(g.x2,1.0)[0],r.u2.reshape(r.nf,g.n2,g.m))); return np.abs(q1[3]/q1[4]-1).max(),np.abs(q2[3]/q2[4]-1).max()
def regauged_lim(r,beta,n=None):
    """the same string in the coordinate x' with x=(x'+beta f)/(1+beta f x'), f=z^4(2-z^4)(Y/Yh)(2-Y/Yh): counterpart of ringsolve.regauged"""
    g=r.g; gn=NGrid(g.yh,*(n or (g.n1,g.n2,g.m)),g.c,mx=g.mx,mxo=g.mxo); z=NRing(gn,r.kap,r.O2,r.w,r.spin); par=(r.w,g.yh,0,0,0,g.c); out=[]
    def ff(x,y): Y,W,Wh,u,b=ng.aux(x,y,par); return u**4*(2-u**4)*Y/(-g.yh)*(2-Y/(-g.yh))
    fv=jax.vmap(jax.value_and_grad(ff,(0,1)))
    for x,y in ((gn.X1,gn.Y1),(gn.X2,gn.Y2)):
        f,(fx,fy)=[np.array(v) if not isinstance(v,tuple) else [np.array(w) for w in v] for v in fv(jnp.array(x),jnp.array(y))]; f=np.maximum(f,0); d=1+beta*f*x; xh=np.minimum((x+beta*f)/d,1.0)
        xx=((1+beta*fx)*d-(x+beta*f)*beta*(f+x*fx))/d**2; xyr=beta*fy/d**2; Y,W,_,_,b=[np.array(v) for v in ng.aux(x,y,par)]; _,Wp,_,_,bp=[np.array(v) for v in ng.aux(xh,y,par)]
        T,P,A,B,P2,F,U,W2,Q=evalq(r,xh,y); inf=np.abs(W)<1e-14; rr=(np.where(inf,1,W)/np.where(inf,1,Wp))**2; H,Hp=1-b,1-bp; h=Hp/H; X=(1-xh)*(1+xh)/((1-x)*(1+x)); s=1-x*x
        q=np.stack([T*rr*h,P*rr,rr*(A/h+Y*Y*H*(B*xyr**2*s/X+2*F*xyr*s/Y)),rr*B*xx**2/X,P2*rr*X,rr*xx*(Y*B*xyr/X+F),U*rr*h,W2*h,Q]); q=regular(q,gn,len(out),x,y); out.append(q[list(z.act)])
    z.b1,z.b2=[enc(q) for q in out]; z.b1[:,gn.inf]=z.binf(); z.u1,z.u2=z.b1.copy(),z.b2.copy(); return z

def go_lim(r,kap,O2=None,h0=.05,hmax=.15,hmin=1e-3,tmax=1e9,cb=None,tol=1e-8,maxit=9,verbose=True,yh=yhor,w=None):
    """continuation in (log kappa, Omega2) with the previous solution as reference metric; the gauge position Yh follows yh(kappa) with the offset of the start removed gradually"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),r.O2]); P1=np.array([np.log(kap),O2]); L=max(np.abs(P1-P0).max(),1e-12); s=0.; h=min(1,h0/L); t0=time.time(); w0=r.w; w=w or r.w; off=-r.g.yh/yh(r.kap); PT=float(os.environ.get('POL','0')); I0=int(os.environ.get('ITS','5')); maxit=max(maxit,I0+3)
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0); k=float(np.exp(q[0])); ok=False
        try: z=carried_lim(r,k,float(q[1]),yh(k)*off**(1-(s+h)),w0+(s+h)*(w-w0)); ok=z.newton(tol=tol,maxit=maxit) and np.isfinite(z.u1).all() and z.charges()['kaperr']<.05
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): ok=False
        if ok:
            r=z; s+=h; h=min(h*(1.5 if z.its<=I0 else 1.2 if z.its==I0+1 else .8),hmax/L)
            if DIP and shift_lim(r)>DIP:
                v=regauged_lim(r,float(np.tanh((shift_lim(r)-DIP+1.5)/4)))
                if v.newton(tol=tol,maxit=maxit): r=v
            if PT and r.xi2()>PT:                                         # solve again with the solution itself as reference metric
                v=carried_lim(r)
                if v.newton(tol=tol,maxit=maxit) and v.xi2()<r.xi2(): r=v
            if cb: cb(r)
            if verbose: print('  s=%.3f %s t=%.0f'%(s,rep(r),time.time()-t0),flush=True)
        else:
            h*=.4
            if h*L<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True

def dipole(r):
    """ln of the ratio of g_phiphi/(1-x^2) factors P2 at the outer and inner pole of the horizon: position of the string relative to the centre of the ring coordinates"""
    a,b=poles(r); return float(np.log(a/b)) if a>0 and b>0 else np.nan
def analytic_lim(r,kap,O2,Yh,w,extra=None):
    """initial guess for the analytic reference at new parameters: deviations u-b are kept at fixed normalised patch positions"""
    g=r.g; z=NRing(NGrid(-Yh,g.n1,g.n2,g.m,g.c,mx=g.mx,mxo=g.mxo),kap,O2,w,r.spin); z.ref_analytic(); d1,d2=r.u1-r.b1,r.u2-r.b2
    if extra is not None: d1=d1+extra[0]; d2=d2+extra[1]
    z.u1=z.b1+d1; z.u2=z.b2+d2; return z
def follow_lim(r,kap,O2=None,h0=.05,hmax=.12,hmin=2e-3,tmax=1e9,cb=None,tol=1e-8,maxit=9,target=.4,band=.4,verbose=True,yh=None):
    """continuation with the analytic reference metric; w is steered so that dipole(r) stays near target (D: d dipole/dw, secant)"""
    O2=r.O2 if O2 is None else O2; P0=np.array([np.log(r.kap),r.O2]); P1=np.array([np.log(kap),O2]); L=max(np.abs(P1-P0).max(),1e-12); s=0.; h=min(1,h0/L); t0=time.time(); D=getattr(r,'D',-15*r.kap); dw=getattr(r,'dw',0.); prev=None; yh=yh or (lambda k:3.33*k); off=-r.g.yh/yh(r.kap)
    def attempt(z,k,o,Y,w,ex=None):
        try: q=analytic_lim(z,k,o,Y,w,ex); return q if q.newton(tol=tol,maxit=maxit) and np.isfinite(q.u1).all() and np.isfinite(dipole(q)) else None
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): return None
    while True:
        for _ in range(3):                                                  # tune w at fixed parameters
            if abs(dipole(r)-target)<band: break
            st=float(np.clip((target-dipole(r))/D,-.02,.02)); z=attempt(r,r.kap,r.O2,-r.g.yh,r.w+st)
            if z is None: break
            Dn=(dipole(z)-dipole(r))/st; D=Dn if Dn<-2 else D; r=z; prev=None
        r.D,r.dw=D,dw
        if s>0 and cb: cb(r)
        if s>0 and verbose: print('  s=%.3f %s dip %.2f D %.0f t=%.0f'%(s,rep(r),dipole(r),D,time.time()-t0),flush=True)
        if s>=1-1e-12: return r,True
        if time.time()-t0>tmax: return r,False
        while True:
            h=min(h,1-s); q=P0+(s+h)*(P1-P0); k=float(np.exp(q[0])); ex=None if prev is None else tuple(h/prev[0]*(a-b) for a,b in ((r.u1-r.b1,prev[1]),(r.u2-r.b2,prev[2]))); z=attempt(r,k,float(q[1]),yh(k)*off**(1-(s+h)),r.w+dw*h*L,ex)
            if z is not None: break
            h*=.4; prev=None
            if h*L<hmin: return r,False
        wopt0=r.w+(target-dipole(r))/D; wopt1=z.w+(target-dipole(z))/D; dw=float(np.clip((wopt1-wopt0)/(h*L),-.3,.3)); prev=(h,r.u1-r.b1,r.u2-r.b2); r=z; s+=h; h=min(h*(1.5 if z.its<=5 else 1.2 if z.its==6 else .8),hmax/L)

DATA=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
def record(tag,r):
    import json
    c=r.charges(); d=dict(kap=r.kap,O2=r.O2,w=r.w,Yh=-r.g.yh,Se=c['S'],f=c['f'],J2e=c['J2'],ratio=c['ratio'],kerr=c['kaperr'],xi2=float(r.xi2()),axes=[float(v) for v in axes_lim(r)],n=[r.g.n1,r.g.n2,r.g.m],mx=r.g.mx)
    with open(os.path.join(DATA,tag+'.jsonl'),'a') as f: f.write(json.dumps(d)+'\n')
