"""STEP X3 (rigorous; interval arithmetic (mid,rad) in double precision, every operation enlarges the radius by more than its rounding error).
Pointwise error majorants along orbits of the unstable manifold.  Exact solution y=(q,H), Z=H_eta, approximate one y^ (manifold.py), both in the gauge
sigma'=-sigma (q in stage A relative to the factor lam(t), lam'=-mu B^ k1^ lam):   d/dt+mu(eta-1)d_eta  applied to
   q : -mu B kap q (+ mu B^ k1^ q),   H : mu B kap Psi,   Z : mu[(B kap-1)Z+Bqp(x p^2 g/2-3 kap)].
The label interval is divided into cells moving with the characteristics; |q-q^|<=Wq, |H-H^|<=WH, |Z-Z^|<=Wz on each cell for all S0 in an S0-cell.
The differences satisfy the linear equations with the derivative DN taken at intermediate states ("tube"); with the NET kernels
   d kap(eta)=int_0^eta [K_H dH + K_q dq],    x K_H=q'{x kap(2p'-R)+(x'/2x)(2p'G'+u')-u/2},      ' = at eta', G=gbar, R=int_{eta'}^eta 2pq/x,
   x K_q=x kap(Psi'p'-H'R+R2)+(x'/2x)(Psi'p'G'+H'u'-v')-(H'u-v)/2-kap+(G-g')/(2x),   R2=int_{eta'}^eta(2pq Hb/x-p^2q),
   u=(1/x)int 2pqG,  v=(1/x)int qGp(2Hb-Psi)   (H may be replaced by H-const),    d Hb=(1/x)int[q'dH+(H'-Hb)dq].
All integrals are over cells with enclosures of the integrands.  usage: see fate.py"""
import numpy as np
U=2.0**-53; B0=1.05
class Iv:
    __slots__=('m','r')
    def __init__(s,m,r=0.): s.m=m; s.r=r
    def __add__(s,o):
        if not isinstance(o,Iv): m=s.m+o; return Iv(m,s.r*(1+1e-13)+4*U*(abs(s.m)+abs(o)))
        m=s.m+o.m; return Iv(m,(s.r+o.r)*(1+1e-13)+4*U*(abs(s.m)+abs(o.m)))
    __radd__=__add__
    def __neg__(s): return Iv(-s.m,s.r)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,Iv): return Iv(s.m*o,abs(o)*s.r*(1+1e-13)+4*U*abs(s.m*o))
        a,b=abs(s.m),abs(o.m); return Iv(s.m*o.m,(a*o.r+b*s.r+s.r*o.r)*(1+1e-13)+4*U*a*b)
    __rmul__=__mul__
    def __getitem__(s,i): return Iv(s.m[i],s.r[i])
    lo=property(lambda s:s.m-s.r-2*U*abs(s.m)); hi=property(lambda s:s.m+s.r+2*U*abs(s.m)); sup=property(lambda s:(abs(s.m)+s.r)*(1+1e-13))
def hull(a,b): m=.5*(a+b); return Iv(m,(.5*(b-a)+4*U*(abs(a)+abs(b)))*(1+1e-13))
def uni(x,y): return hull(np.minimum(x.lo,y.lo),np.maximum(x.hi,y.hi))
def cut(x,a,b,c=None):
    """intersection of x with [a,b] (where c holds)"""
    l,h=np.maximum(x.lo,a),np.minimum(x.hi,b); assert ((l<=h) if c is None else (l<=h)|~c).all(); return hull(l,h) if c is None else hull(np.where(c,l,x.lo),np.where(c,h,x.hi))
def inv(x): assert (x.lo>0).all(); return hull(1/x.hi*(1-4*U),1/x.lo*(1+4*U))
def cum(c):
    """[0, c0, c0+c1, ...] with radii"""
    n=len(c.m); m=np.concatenate([[0.],np.cumsum(c.m)]); r=np.concatenate([[0.],np.cumsum(c.r)]); a=np.concatenate([[0.],np.cumsum(abs(c.m))]); return Iv(m,r*(1+1e-12)+2*n*U*a)
def expI(x): return hull(np.exp(x.lo)*(1-8*U),np.exp(x.hi)*(1+8*U))
def mean(node,E,th):
    """average over [0,eta], eta in cell i: convex combination of its value at the left node and the values E of the averaged function on the cell, weight of the latter in [0,th]"""
    d=E-node; r=node+Iv(.5*th,.5*th)*d; r.m[0],r.r[0]=E.m[0],E.r[0]; return r
class Cells:
    """interval enclosures of all background functions and net kernels on the cells; q,H,p,Z: Iv arrays; w0,w1: cell widths at the two ends of the time step"""
    def __init__(s,q,H,p,Z,w0,w1,keep=False,kern=True,aux=None):
        n=len(q.m); s.n=n; w=hull(np.minimum(w0,w1),np.maximum(w0,w1)); s.w=np.maximum(w0,w1)*(1+4*U); c=H.m[0]; H=H-c; s.q,s.H,s.p,s.Z=q,H,p,Z; assert (q.lo>0).all()
        dx=q*w; XN=cum(dx); L,Rr=XN[:-1],XN[1:]; s.xl=L; x=hull(np.maximum(L.lo,0),Rr.hi); s.x=x; tl=lambda k:np.concatenate([[1.],np.clip(1-(np.maximum(L.lo[1:],0)/Rr.hi[1:])**k*(1-8*U),0,1)])     # weight of the last cell in averages w.r.t. d(x^k)
        t1,t2,t3=tl(1),tl(2),tl(3); xi=np.where(L.lo>0,1/np.maximum(L.lo,1e-300),np.inf); s.xi=xi*(1+4*U)
        def av(E,dm,k,th):                                          # averages of E with respect to dm=d(x^k), nodes i>=1 ; node 0: E itself
            C=cum(E*dm); D=cum(dm); nd=Iv(np.empty(n),np.empty(n)); nd.m[0],nd.r[0]=E.m[0],E.r[0]; q_=C[1:-1]*inv(D[1:-1]); nd.m[1:],nd.r[1:]=q_.m,q_.r
            lo,hi=np.minimum.accumulate(E.lo),np.maximum.accumulate(E.hi); a=np.maximum(nd.lo,np.concatenate([[lo[0]],lo[:-1]])); b=np.minimum(nd.hi,np.concatenate([[hi[0]],hi[:-1]])); nd=hull(np.minimum(a,b),np.maximum(a,b)); return mean(nd,E,th)     # an average also lies between inf and sup
        XX=Iv(XN.m,XN.r); x2=XX*XX; x3=x2*XX; d2=x2[1:]-x2[:-1]; d3=x3[1:]-x3[:-1]; d2=hull(np.maximum(d2.lo,(2*np.maximum(L.lo,0)+dx.lo)*dx.lo*(1-1e-12)),np.minimum(d2.hi,(2*L.hi+dx.hi)*dx.hi*(1+1e-12))); d3=hull(np.maximum(d3.lo,3*np.maximum(L.lo,0)**2*dx.lo*(1-1e-12)+dx.lo**3*(1-1e-12)),np.minimum(d3.hi,(3*Rr.hi**2*dx.hi)*(1+1e-12)))
        P2=p*p; G_=cum(P2*d2*.5); P2h=(P2*d2*.5); g=expI(hull(G_.lo[:-1],G_.hi[:-1]+P2h.hi))
        if aux:                                                     # sharper: enclosures ag,ak,ab of polynomials for g,kap,gbar (errors eg (relative),ek) plus the effect of the tubes Tq,Tp
            ag,ak,ab,eg,ek,Tq,Tp,TH=aux; U_=1+1e-10; sq,sp,xs=q.sup,p.sup,x.hi; cs=lambda a:np.cumsum(s.w*a)*U_; i1=1/np.where(L.lo>0,L.lo,np.inf); Dx=cs(Tq); DP=np.minimum(xs*Tp+sp*Dx,np.where(L.lo>0,TH+np.maximum.accumulate(TH)+(np.ptp(H.m)+2*H.r.max())*Dx*i1*U_,np.inf)); Ds=xs*sp; Dl=(cs(2*sp*sq*DP+xs*sp**2*Tq+sp**2*sq*Dx)+eg*1.0001)*U_; g=cut(g,ag.lo*np.exp(-Dl)*(1-1e-12),ag.hi*np.exp(Dl)*(1+1e-12)); gs=g.hi; dg=gs*np.expm1(Dl)*U_
        gb=av(g,dx,1,t1)
        if aux: Dg=(cs(dg*sq+gs*Tq)*i1+gb.hi*Dx*i1+eg*1.0001*gs+2*xs*ek)*U_; gb=cut(gb,ab.lo-Dg,ab.hi+Dg,L.lo>0)
        m=av(P2*g*(1/3.),d3,3,t3); ka=x*m*.5                      # kap=(x/2)m
        if aux: Dk=(cs(2*Ds*gs*sq*DP+Ds**2*(dg*sq+gs*Tq))*.5*i1**2+2*ka.hi*Dx*i1+ek)*U_; ka=cut(ka,ak.lo-Dk,ak.hi+Dk,L.lo>0); mm=ka*2.*hull(1/x.hi*(1-4*U),i1*(1+4*U)); m=cut(m,mm.lo,mm.hi,L.lo>0)
        s.g,s.gb,s.m,s.ka=g,gb,m,ka
        if not kern: return                                         # one-dimensional enclosures only (end criteria)
        Hb=av(H,dx,1,t1); Ps=x*p; s.Ps=Ps; s.Hb=Hb; u=av(p*gb*2.,dx,1,t1); v=av(gb*p*(Hb*2.-Ps),dx,1,t1); s.u,s.v=u,v; f=p*q*2.; s.a0r=(q.hi[0]/q.lo[0]); 
        rho=Iv(np.empty(n),np.empty(n)); fx=Iv(f.m[1:],f.r[1:])*hull(1/x.hi[1:],xi[1:]); rho.m[1:],rho.r[1:]=fx.m,fx.r; rho.m[0]=0; rho.r[0]=0; I=rho*w; J=(rho*Hb-P2*q)*w; J0=(P2*q)[0]*w[0]; J.m[0],J.r[0]=-J0.m,J0.r; s.lg0=2*p.sup[0]*s.a0r*(1+1e-12)          # int_{eta'}^{eta_1}|2pq/x| averaged over eta' in cell 0 is <= 2|p| q/a0
        CI,CJ=cum(I),cum(J); i=np.arange(n); low=i[:,None]>=i[None,:]; dgn=np.eye(n,dtype=bool)
        def rng(C,c,extra0):                                        # int_{eta'}^{eta}, eta in cell i, eta' in cell j<i : cells j+1..i-1 plus parts of j and i; j=i: part of one cell
            a=abs(c.m)+c.r; mm=C.m[:-1][:,None]-C.m[1:][None,:]+.5*(c.m[:,None]+c.m[None,:]); rr=np.maximum(C.r[:-1][:,None]-C.r[1:][None,:],0)+.5*(abs(c.m)[:,None]+abs(c.m)[None,:])+c.r[:,None]+c.r[None,:]+8*U*n*abs(C.m).max(); mm=np.where(dgn,.5*c.m,mm); rr=np.where(dgn,.5*abs(c.m)+c.r,rr); rr[:,0]=rr[:,0]+extra0; mm[0,0]=0; rr[0,0]=extra0+a[0]; return Iv(mm,rr)
        R=rng(CI,I,s.lg0); R2=rng(CJ,J,s.lg0*Hb.sup[0]+0.); col=lambda z:Iv(z.m[None,:],z.r[None,:]); row=lambda z:Iv(z.m[:,None],z.r[:,None])
        # ratio x'/x in [0,1]
        rl=np.maximum(L.lo,0)[None,:]/Rr.hi[:,None]*(1-4*U); rh=np.minimum(Rr.hi[None,:]*np.where(np.isfinite(xi),xi,1e300)[:,None]*(1+4*U),1.); rt=hull(np.minimum(rl,rh),rh); xk=x*ka; hk=row(xk)
        KH=col(q)*(hk*(col(p)*2.-R)+rt*col(p*gb*2.+u)*.5-row(u)*.5)
        gd=Iv(np.empty((n,n)),np.empty((n,n))); e=row(gb)-col(g); with_inf=np.where(np.isfinite(xi),.5*xi,0.)[:,None]; hx=hull(.5/x.hi[:,None]*(1-4*U)*np.ones((1,1)),np.maximum(with_inf,.5/x.hi[:,None])); gd=e*hx; pg=(P2*g).sup[0]*x.hi[0]/2*.5*(1+1e-12); gd.m[0],gd.r[0]=0.,pg        # row 0: |gbar-g'|/2x <= sup(g-1)/2x <= p^2 g x/4
        Pp=Ps*p; Kq=hk*(col(Pp)-col(H)*R+R2)+rt*col(Pp*gb+H*u-v)*.5-(col(H)*row(u)-row(v))*.5-row(ka)+gd
        s.B=q[0]*2.; Bp=s.B*p; Bm=s.B*m*.5; wj=s.w[None,:]; lowf=lambda M:np.where(low,M,0.)*wj*(1+1e-12)
        if keep: s.dbg=dict(KH=KH,Kq=Kq,low=low)
        s.KH,s.Kq=lowf(KH.sup),lowf(Kq.sup)                           # |x K| dη'
        # H-row: B Psi K - B kap q'/x = Bp (xK) - (B kap/x) q',  kap/x=m/2
        s.AH=lowf((row(Bp)*KH-row(Bm)*col(q)).sup); s.Aq=lowf((row(Bp)*Kq-row(Bm)*(col(H)-row(Hb))).sup)
        ix=np.where(np.isfinite(xi),xi,0.); ix[0]=1/(q.lo[0]*max(w0[0],w1[0])); s.ix=ix*(1+8*U)                             # row 0: int_0^eta <= (eta/w)*(cell integral), eta/x<=1/min q
        s.Bk=s.B*ka; s.kq=(ka*q).sup; s.kP=(ka*Ps).sup; s.Bq=(s.B*q).sup; s.E=(x*P2*g*.5-ka*3.).sup; s.P2g=(P2*g).sup
    def dkap(s,Wq,WH): return (s.Kq@Wq+s.KH@WH)*s.ix*(1+1e-12)
    def rates(s,Wq,WH,Wz):
        """bounds of the right hand sides (without mu, without diagonal terms) for given majorants on the cells"""
        B=s.B.sup; q,p,x,g=s.q.sup,s.p.sup,s.x.sup,s.g.sup; w=s.w; Dk=s.dkap(Wq,WH); q0=Wq[0]; fq=2*s.kq*q0+s.Bq*Dk; fH=2*s.kP*q0+s.Aq@Wq+s.AH@WH
        Dx=np.cumsum(w*Wq); rx=Dx*np.where(np.isfinite(s.xi),s.xi,0); rx[0]=Wq[0]/s.q.lo[0]; Z=s.Z.sup; osc=np.ptp(s.H.m)+2*s.H.r.max(); xi2=np.where(np.isfinite(s.xi),s.xi,0)**2; a=np.cumsum(w*x*Wz)*xi2; a[0]=Wz[0]*s.a0r/(2*s.q.lo[0])*s.a0r; b=np.cumsum(w*Z*Dx)*xi2; b[0]=Z[0]*rx[0]/(2*s.q.lo[0])*s.a0r**2
        DPH=WH+np.maximum.accumulate(WH)+osc*rx; Dp=np.minimum(a+b+2*p*rx,np.where(s.xl.lo>0,DPH*np.where(np.isfinite(s.xi),s.xi,0)+p*rx,np.inf)); DP=np.minimum(DPH,x*Dp+p*Dx); Dl=np.cumsum(w*(2*p*q*DP+x*p*p*Wq+p*p*q*Dx)); fz=Z*(2*s.ka.sup*q0+B*Dk)+(2*q0*q+B*Wq)*p*s.E+s.Bq*(Dp*s.E+p*(.5*(Dx*s.P2g+2*x*p*Dp*g+x*s.P2g*Dl)+3*Dk)); s.tb=[float(v)*(1+1e-10) for v in (Dx[-1],Dp[-1],Dl[-1],Dk[-1],Wq[-1],Wz[-1],Wq[0])]; return fq*(1+1e-10),fH*(1+1e-10),fz*(1+1e-10),Dp*(1+1e-10)      # tb: errors of x,phi_x,ln g,kappa,q,H_eta at label b and of q at 0 (used by exterior.py)
