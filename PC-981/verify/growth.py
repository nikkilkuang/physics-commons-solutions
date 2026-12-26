"""STEP B (rigorous).  Upper bounds for the growth rate of the scalar perturbation equation E_S+mu(eta-1)E_eta=K(S)E in the weighted
sup norm sup_D|E/omega|, omega=exp(p(eta)), p(z)=p1 z+p2 z^2+p3 z^3, D = closed ellipse with foci 0,b and semi-minor axis `semi':
   c(S) = max_{z in dD} [ Re( a(S,z)-mu(z-1)p'(z) ) + int_0^1 |F(S,z,tau)| e^{Re(p(tau z)-p(z))} dtau ],     K E(z)=a E(z)+int_0^1 F(S,z,tau)E(tau z)dtau,
   F = c1(z)[ P(t)(M0(z)-M0(t)) + q(t)(N(z)-N(t)) ] + c2(z)[ P(t)+q(t)R(z) ] - c3(z)q(t),   t=tau z,  P=f-qR,
   f=2 phi_eta, rho=f/(x/eta), R(z)=int_z^1 rho ds/s = Rt(z)-r0 ln z,  M0=int_0^z g q,  N(z)=int_0^z g q R ds = N1(z)-r0 M0(z) ln z.
The bracket is subharmonic in z (F analytic in z), so the maximum over D is attained on dD.  Substitution tau=v^2.  For every S-cell the
boundary is covered adaptively by arcs, [0,1] by v-cells; on every cell the integrand is enclosed by a first order Taylor model (class TM)
whose remainder uses global bounds of second derivatives; the term linear in v is averaged over the symmetric v-cell.
usage: growth.py background_cert.npz out.npz semi_num semi_den p1 p2 p3 NS Nv nproc [test]        test: operator of a test field on the background, K E=a E-c3 int q E (c1=c2=0; section 8.7)"""
import sys,time,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np; from multiprocessing import Pool; from numpy.polynomial import chebyshev as C
import fc; from fc import *
def unpack(d,k):
    hi,lo=d['hi_'+k],d['lo_'+k]; a=np.empty(hi.shape[:2],dtype=object); a[:]=Z
    for i in np.ndindex(a.shape):
        if hi[i].any(): a[i]=acb(arb(hi[i][0])+arb(lo[i][0]),arb(hi[i][1])+arb(lo[i][1]))
    return FC(a,int(d['par_'+k]),float(d['err_'+k]))
def functions(d,K=48,N=260):
    """kernel functions as FC objects (rigorous; error = sup over R x D1)"""
    g={k:unpack(d,k) for k in('q','i0','m3','gq','m5','m6','m7')}; tr=lambda F:F.trunc(K,N); rho=tr(mul(g['m3'],g['i0'])); r0=trace(rho,0); vx=X.b/2*((X.rho1+1/X.rho1)/2-1)
    z=rho.poly()-r0.poly(); Rh=teta(avg(FC(fc._div(z.a),1,up(2*rho.err/vx)))); Rt=trace(Rh,1)-Rh; M0=teta(avg(g['gq'])); L=teta(avg(avg(g['gq'])))     # |(d-d(0))/eta|<=2 sup|d|/dist(0,dD1)
    N1=tr(teta(avg(mul(g['gq'],Rt))))+tr(mul(r0,L))                                          # int g q Rt - r0 int g q ln s = N1 - r0 M0 ln z,  int_0^z g q ln s ds = M0 ln z - L
    return dict(f=g['m3'],q=g['q'],rho=rho,gq=g['gq'],Rt=Rt,M0=M0,N1=N1,c1=tr(mul(g['m5'],g['i0'])),c2=teta(g['m6']),c3=tr(mul(g['m7'],g['i0'])),a=g['m7'],r0=r0)
def setup_float(F,rho):
    """float coefficients plus global bounds (sums of |coefficients|, valid on R x E_rho) of value, first and second derivatives"""
    out={}; b=float(X.b.mid()); s=1+1e-9; R0=float(F['q'].norm().mid())
    for k,f in F.items():
        c=f.flt(); j=(f.par+2*np.arange(c.shape[0]))/2; w=np.where(j==0,1.,2.)[:,None]; ch=np.cosh(np.arange(c.shape[1])*np.log(rho)); D=lambda A:np.array([np.pad(C.chebder(r),(0,1)) if len(r)>1 else 0*r for r in A])*2/b; J=j[:,None]; c1=D(c); c2=D(c1)
        T=lambda A:s*float((abs(A)*w*ch).sum()); wm=(rho+1/rho)/2
        def clen(A):                                              # a priori rounding bound of Clenshaw's scheme on E_rho: b_k=2w b_{k+1}-b_{k+2}+a_k, |b_k|<=sum_{j>=k}|a_j|U_{j-k}, |U_m(w)|<=U_m:=(m+1)rho^m, <=6u per step
            a=(abs(A)*w).sum(0); n=len(a); U=np.arange(1,n+3)*rho**np.arange(n+2); B=np.array([(a[i:]*U[:n-i]).sum() for i in range(n)]+[0,0]); return 1.01*6*2.**-53*float(sum(U[i]*(2*wm*B[i+1]+B[i+2]+a[i]) for i in range(n)))
        cut=max([n for n in range(c.shape[1]) if (abs(c[:,n:])*w*ch[n:]).sum()>1e-13]+[1])
        out[k]=dict(c=c[:,:cut],dc=c1[:,:cut],j=j,w=w[:,0],e=float(f.err.upper())+2e-13+1e-13*T(c)+clen(c[:,:cut])+clen((c*J)[:,:cut])+clen(c1[:,:cut]),n=T(c),S=T(c*J),z=T(c1),SS=T(c*J*J),Sz=T(c1*J),zz=T(c2))
    return out
class TM:
    """first order Taylor models on a cell |dth|<=ht, |dv|<=hv, |dS|<=hS:  m + T dth + V dv + D dS + (remainder, |.|<=r).  Arrays, float64;
    every operation enlarges r by 1e-14*(size of the terms) to cover rounding."""
    __slots__=('m','T','V','D','r'); h=None
    def __init__(s,m,T,V,D,r): s.m,s.T,s.V,s.D,s.r=m,T,V,D,r
    def var(s): return abs(s.T)*TM.h[0]+abs(s.V)*TM.h[1]+abs(s.D)*TM.h[2]
    def __add__(s,o): return TM(s.m+o.m,s.T+o.T,s.V+o.V,s.D+o.D,s.r+o.r+1e-14*(abs(s.m)+abs(o.m)))
    def __sub__(s,o): return TM(s.m-o.m,s.T-o.T,s.V-o.V,s.D-o.D,s.r+o.r+1e-14*(abs(s.m)+abs(o.m)))
    def __mul__(s,o):
        A,B=abs(s.m),abs(o.m); return TM(s.m*o.m,s.T*o.m+s.m*o.T,s.V*o.m+s.m*o.V,s.D*o.m+s.m*o.D,(A*o.r+B*s.r+(s.var()+s.r)*(o.var()+o.r)+2e-14*A*B)*(1+1e-13))
    def exp(s): A=s.var()+s.r; e=np.exp(s.m); return TM(e,e*s.T,e*s.V,e*s.D,abs(e)*(s.r+.5*A*A*np.exp(A)+1e-14)*(1+1e-13))
G={}
def init(F,b,mu,semi,p,NS,Nv): G.update(F=F,b=b,mu=mu,semi=semi,p=p,NS=NS,Nv=Nv)
def slices(S):
    out={}
    for k,o in G['F'].items(): ph=np.exp(1j*S*o['j'])*o['w']; out[k]=((ph@o['c']).real,((ph*1j*o['j'])@o['c']).real,(ph@o['dc']).real)
    return out
def bracket(sl,th,dth):
    """upper bound over the arcs |theta-th|<=dth and |S'-S|<=hS of the bracket, and its value at the midpoints"""
    b,mu,sm,p,Nv,F=[G[k] for k in('b','mu','semi','p','Nv','F')]; aa=np.sqrt(b*b/4+sm*sm); hS=np.pi/G['NS']*(1+1e-12); ht=(dth*(1+1e-12))[:,None]; n1=Nv//4; e=np.concatenate([[0.],np.geomspace(1e-3,.08,n1),np.linspace(.08,1,Nv-n1)[1:]]); v=(.5*(e[1:]+e[:-1]))[None,:]; w=(e[1:]-e[:-1])[None,:]; hv=.5*w*(1+1e-12)+1e-16; TM.h=(ht,hv,hS)      # graded v-cells
    z=(b/2+aa*np.cos(th)+1j*sm*np.sin(th))[:,None]; zt=(-aa*np.sin(th)+1j*sm*np.cos(th))[:,None]; dz=aa*ht*(1+1e-12)+1e-15; rz=.5*aa*ht**2+1e-15               # |z'-z-zt dth|<=rz, |z_th|,|z_thth|<=aa
    t=z*v*v; tT,tV=zt*v*v,2*v*z; vm=v+hv; rt=.5*(aa*(vm*ht)**2+4*vm*aa*ht*hv+2*(abs(z)+dz)*hv**2)*(1+1e-12)+1e-15; dT=abs(tT)*ht+abs(tV)*hv+rt
    def poly(k,x,xT,xV,rx,dx):
        o=F[k]; W=2*x/b-1; ev=lambda c:C.chebval(W,c) if len(c)>1 else c[0]+0*W; m,D,X1=[ev(c) for c in sl[k]]; return TM(m,X1*xT,X1*xV,D,abs(X1)*rx+.5*o['SS']*hS**2+o['Sz']*hS*dx+.5*o['zz']*dx**2+o['e'])
    def logs(B,x,xT,xV,rx,dx):
        """models of R=Rt-r0 ln x and N=N1-r0 M0 ln x (R'=-rho/x, N'=g q R); requires dx<|x|/2; arcs or cells violating this get the bound +inf / the crude bound below"""
        ev=lambda c:C.chebval(2*x/b-1,c); l=np.log(x+0j); az=abs(x)-dx; r0,r0s=sl['r0'][0][0],sl['r0'][1][0]; o=F['r0']; lm=abs(l)+dx/az; rh=ev(sl['rho'][0]); gq=ev(sl['gq'][0]); R=B['Rt'].m-r0*l; RS=B['Rt'].D-r0s*l; Rx=-rh/x; M=F['M0']; gg=F['gq']
        rR=abs(Rx)*rx+F['rho']['e']/az*dx+.5*(F['Rt']['SS']+o['SS']*lm)*hS**2+F['rho']['S']/az*hS*dx+.5*(F['rho']['z']/az+F['rho']['n']/az**2)*dx**2+F['Rt']['e']+o['e']*lm+1e-13*(1+abs(R)); Rm=abs(R)+abs(RS)*hS+abs(Rx)*dx+rR
        m0=ev(sl['M0'][0]); N=ev(sl['N1'][0])-r0*m0*l; NS=ev(sl['N1'][1])-(r0s*m0+r0*ev(sl['M0'][1]))*l; Nx=gq*R; eR=F['Rt']['e']+o['e']*lm
        rN=abs(Nx)*rx+(gg['e']*Rm+(gg['n']+gg['e'])*eR)*dx+.5*(F['N1']['SS']+lm*(o['SS']*M['n']+2*o['S']*M['S']+o['n']*M['SS']))*hS**2+(gg['S']*Rm+gg['n']*(F['Rt']['S']+o['S']*lm))*hS*dx+.5*(gg['z']*Rm+gg['n']*F['rho']['n']/az)*dx**2+F['N1']['e']+lm*(o['n']*M['e']+(M['n']+M['e'])*o['e'])+1e-13*(1+abs(N))
        return TM(R,Rx*xT,Rx*xV,RS,rR),TM(N,Nx*xT,Nx*xV,NS,rN)
    B={k:poly(k,z,zt,0*zt,rz,dz) for k in('c1','c2','c3','a','M0','Rt')}; okz=dz<.5*abs(z); dzl=np.where(okz,dz,0); Q={k:poly(k,t,tT,tV,rt,dT) for k in('f','q','M0','Rt')}; RZ,NZ=logs(B,z,zt,0*zt,rz,dzl); ok=dT<.5*abs(t)
    with np.errstate(all='ignore'): Rt_,Nt_=logs(Q,t,tT,tV,rt,np.where(ok,dT,0))
    P=Q['f']-Q['q']*Rt_; Fm=B['c1']*(P*(B['M0']-Q['M0'])+Q['q']*(NZ-Nt_))+B['c2']*(P+Q['q']*RZ)-B['c3']*Q['q']
    pp=lambda x:p[0]*x+p[1]*x*x+p[2]*x**3; dp=lambda x:p[0]+2*p[1]*x+3*p[2]*x*x; P2=2*abs(p[1])+6*abs(p[2])*1.1
    ex=TM(pp(t)-pp(z),dp(t)*tT-dp(z)*zt,dp(t)*tV,0*t,abs(dp(t))*rt+abs(dp(z))*rz+.5*P2*(dT**2+dz**2)+1e-13); J=Fm*ex.exp()*TM(2*v+0*z,0*t,2+0*t,0*t,0*abs(t))
    # mean over the v-cell: (|a+b x|+|a-b x|)/2 <= sqrt(|a|^2+|b|^2x^2), then Jensen in x
    I=np.where(ok,np.sqrt(abs(J.m)**2+abs(J.V)**2*hv**2/3)*(1+1e-14)+abs(J.T)*ht+abs(J.D)*hS+J.r,0)*w; near=0.
    if not ok.all():                                              # cells next to tau=0: crude bound, int |ln tau| evaluated exactly
        nb=int((~ok).sum(1).max()); assert ok[:,nb:].all(); tm=e[nb]**2*(1+1e-12); q=F['q']['n']; r0=F['r0']['n']; Rb=F['Rt']['n']+r0*(abs(np.log(z+0j))+dzl/(abs(z)-dzl)); gq=F['gq']['n']; zz=abs(z)+dz; il=tm*(1-np.log(tm)); sup=lambda A:abs(A.m)+A.var()+A.r
        c1,c2,c3=[sup(B[k]) for k in('c1','c2','c3')]; MZ=sup(B['M0'])+gq*zz*tm; NN=sup(NZ)+gq*zz*(Rb*tm+r0*il); f=F['f']['n']; near=c1*((f+q*Rb)*tm*MZ+q*r0*il*MZ+q*NN*tm)+c2*((f+q*Rb)*tm+q*r0*il+q*sup(RZ)*tm)+c3*q*tm
        near=near[:,0]*np.exp(np.maximum(0,-pp(z).real)[:,0]+.2); near=np.where((abs(p[0])*zz*tm+abs(p[1])*(zz*tm)**2+abs(p[2])*(zz*tm)**3+(abs(dp(z))+P2*dz)*dz<.2)[:,0],near,np.inf); I=np.where(np.arange(v.shape[1])[None,:]<nb,0,I)
    a=B['a']; VV=mu*(z-1)*dp(z); VT=mu*(dp(z)+(z-1)*(2*p[1]+6*p[2]*z))*zt; g=a.m-VV; gT=a.T-VT; rV=mu*(abs(dp(z)+(z-1)*(2*p[1]+6*p[2]*z))*rz+.5*(2*P2+6*abs(p[2])*1.2)*dz**2)+1e-13
    up_=(g.real+abs(gT.real)*ht+abs(a.D.real)*hS+a.r+rV)[:,0]+I.sum(1)*(1+1e-12)+near; up_=np.where(okz[:,0],up_,np.inf); mid=g.real[:,0]+(np.where(ok,abs(J.m),0)*w).sum(1); return up_*(1+1e-13)+1e-12,mid
def cell(i,n0=40,lev=6,tol=.03):
    sl=slices(2*np.pi*(i+.5)/G['NS']); th=np.pi*(np.arange(n0)+.5)/n0; dt=np.full(n0,np.pi/n0/2); top=-1e9; best=-1e9
    for l in range(lev+1):
        u,mid=bracket(sl,th,dt); best=max(best,mid.max()); split=(u>best+tol) if l<lev else np.zeros(len(th),bool)
        if (~split).any(): top=max(top,u[~split].max())
        if not split.any(): break
        th,dt=np.concatenate([th[split]-dt[split]/2,th[split]+dt[split]/2]),np.tile(dt[split]/2,2)
    return top+1e-6,best,l                                        # 1e-6: margin for the rounding errors of the Taylor model arithmetic (each <1e-12)
if __name__=='__main__':
    a=sys.argv; t0=time.time(); d=np.load(a[1]); semi=(int(a[3]),int(a[4])); p=[float(v) for v in a[5:8]]; NS,Nv,npr=map(int,a[8:11]); fc.setup(tuple(int(v) for v in d['b']),tuple(int(v) for v in d['semi']),120)
    rho=float(fc.rho_of(fc.X.bb,semi).upper()); assert rho<float(fc.X.rho1.lower()); F=setup_float(functions(d),rho*(1+1e-12)); test=a[11:]==['test']
    if test: F.update({k:{n:v if n in('j','w') else 0*v for n,v in F[k].items()} for k in('c1','c2')})
    print('functions ready %.0fs; error radii'%(time.time()-t0),{k:'%.0e'%o['e'] for k,o in F.items()},flush=True); b=float(d['b'][0])/float(d['b'][1])
    with Pool(npr,init,(F,b,float(d['mu_hi']),semi[0]/semi[1],p,NS,Nv)) as pool: r=np.array(pool.map(cell,range(NS),chunksize=4))
    ex=r[:,0].sum()*2*np.pi/NS*(1+1e-10); print('semi-minor %s  p=%s NS=%d Nv=%d: CERTIFIED exponent int c dS <= %.4f (e^ = %.0f);  midpoint estimate %.4f   %.0fs'%(semi[0]/semi[1],p,NS,Nv,ex,np.exp(ex),r[:,1].sum()*2*np.pi/NS,time.time()-t0))
    np.savez(a[2],c=r[:,0],p=p,semi=semi,NS=NS)
