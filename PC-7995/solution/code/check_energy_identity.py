"""Independent numerical test of solution.md Sec. 6: identity (6.4), Taylor remainder, coercivity (6.7),(6.8), and comparison of the
quadratic part with the second variation of the energy-Casimir functional published in arXiv:2305.02098 (label qecdef).
f = f_0 (1+a psi) + b1 B1 + b2 B2 : a deformation of the shell, infalling matter at the barrier, and matter far outside; black hole mass M'!=M."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from grs_shell import Shell, sL
rb=2.5; P4=4*np.pi**2
xq,wq=leggauss(48); xl,wl=leggauss(48); xb,wb=leggauss(20); xs,ws=leggauss(8); xs=.5*(1+xs); ws=.5*ws
def e_(r,q,L,m): x=1-2*m/r; return np.sqrt(x*(1+L/r**2)+x*x*q*q)
def em(r,q,L,m): x=1-2*m/r; return -((1+L/r**2)+2*x*q*q)/(r*e_(r,q,L,m))
def emm(r,q,L,m): return -(1+L/r**2)**2/(r**2*e_(r,q,L,m)**3)
def f0nodes(S,r):                       # quadrature nodes adapted to the support of f_0(r,.,.)
    if not(S.Rmin<r<S.Rmax): return None
    y=float(S.y(np.array([r]))[0]); x=1-2*float(S.m0(np.array([r]))[0])/r
    Lm=r*r*(np.exp(2*y)-1)
    if Lm<=S.L0: return None
    s=.5*(1+xl); L=S.L0+(Lm-S.L0)*(1-(1-s)**2)                      # resolves the sqrt end point at Lm
    wL=wl*.5*(Lm-S.L0)*2*(1-s); qm=np.sqrt(np.clip(np.exp(2*y)-1-L/r**2,0,None)/x)
    q=qm[:,None]*xq[None,:]; w=wL[:,None]*qm[:,None]*wq[None,:]; L=np.repeat(L[:,None],len(xq),1)
    f0=S.delta*np.clip(1-np.exp(-y)*np.sqrt(1+x*q*q+L/r**2),0,None)*(L-S.L0)
    return q,L,w,f0
psi=lambda r,q,L:np.sin(r/3.)*np.tanh(3*q)+.6*np.cos(r/5.)*np.exp(-q*q)+.3*np.cos(L/3.)
class Bump:
    def __init__(s,b,r,q,L): s.b,s.r,s.q,s.L=b,r,q,L
    def nodes(s,r):
        z=(2*r-s.r[0]-s.r[1])/(s.r[1]-s.r[0])
        if abs(z)>=1: return None
        q=.5*(s.q[0]+s.q[1])+.5*(s.q[1]-s.q[0])*xb[:,None]; L=.5*(s.L[0]+s.L[1])+.5*(s.L[1]-s.L[0])*xb[None,:]
        q,L=np.broadcast_arrays(q,L); w=np.outer(wb,wb)*.25*(s.q[1]-s.q[0])*(s.L[1]-s.L[0])
        return q,L,w,s.b*((1-z*z)*np.outer(1-xb**2,1-xb**2))**4
def test(delta,a,b1,b2,Mp,verbose=True):
    S=Shell(delta); f0n=lambda r:f0nodes(S,r)
    bumps=[Bump(b1,(2.6,3.7),(-1.2,-.1),(12.,22.)),Bump(b2,(50.,70.),(-.5,.6),(5.,40.))]
    # mass function of the perturbed state; some matter (b1/3) also sits inside r_b, represented by m(r_b)=Mp+dm
    dm=.2*S.Mshell*a
    def rhs(r,Y):
        o=0.
        n=f0n(r)
        if n: q,L,w,f=n; o+=P4*np.sum(w*f*(1+a*psi(r,q,L))*e_(r,q,L,Y[0]))
        for B in bumps:
            n=B.nodes(r)
            if n: q,L,w,f=n; o+=P4*np.sum(w*f*e_(r,q,L,Y[0]))
        return [o]
    br=[rb,2.6,3.7,S.Rmin,.5*(S.Rmin+S.Rmax),S.Rmax,50.,70.]
    pieces=[]; y0=[Mp+dm]
    for A,Bb in zip(br[:-1],br[1:]):
        sol=solve_ivp(rhs,(A,Bb),y0,method='DOP853',rtol=1e-11,atol=1e-15,dense_output=True,max_step=1.); y0=[sol.y[0,-1]]; pieces.append((A,Bb,sol.sol))
    Dinf=y0[0]-S.mt; xr,wr=leggauss(120)
    I=dict(lin=0.,remex=0.,remT=0.,D=0.,low=0.,N=0.,Q1=0.)
    A_=lambda L:delta*2/S.E0*np.maximum(1.,L-S.L0)
    def add(r,wr_,m,m0,kap,q,L,w,f,f0,phip):
        D_=m-m0; h0=kap*e_(r,q,L,m0); W=wr_*P4*w
        I['lin']+=np.sum(W*h0*(f-f0))
        I['remex']+=np.sum(W*kap*((e_(r,q,L,m)-e_(r,q,L,m0))*f-D_*em(r,q,L,m0)*f0))
        T=sum(wi*(1-si)*emm(r,q,L,m0+si*D_) for si,wi in zip(xs,ws))
        I['remT']+=np.sum(W*kap*(D_*(f-f0)*em(r,q,L,m0)+D_**2*T*f))
        I['N']+=np.sum(W*h0*np.abs(f-f0))
        # Casimir for Phi(alpha)=alpha_+ : C(f)= -E^d f + E^d f^2/(2 delta (L-L0)), all f here stay below f_max except the bumps (f_0=0 there)
        inK=(L>S.L0)&(L<S.L1); good=inK&(r>sL(np.maximum(L,12.0001))-.25)|(inK&(f0>0))
        c=lambda F:np.where(L>S.L0,-S.Ed*F+S.Ed*F**2/(2*delta*np.maximum(L-S.L0,1e-300)),0.)
        d=np.where(good,c(f)-c(f0),0.)+h0*(f-f0)
        I['D']+=np.sum(W*d); I['low']+=np.sum(W*(np.where(good,(f-f0)**2/(2*A_(L))+np.clip(h0-S.Ed,0,None)*np.where(f0>0,0,f),h0*f)))
    for A,Bb,ms in pieces:
        for xi,wi in zip(xr,wr):
            r=.5*(A+Bb)+.5*(Bb-A)*xi; wi=wi*.5*(Bb-A); ra=np.array([r])
            m=float(ms(r)[0]); m0=float(S.m0(ra)[0]); kap=float(S.kappa(ra)[0])
            n=f0n(r)
            if n: q,L,w,f0=n; add(r,wi,m,m0,kap,q,L,w,f0*(1+a*psi(r,q,L)),f0,1)
            for B in bumps:
                n=B.nodes(r)
                if n: q,L,w,f=n; add(r,wi,m,m0,kap,q,L,w,f,0*f,1)
    kb=float(S.kappa(np.array([rb]))[0]); lhs=Dinf-kb*(Mp+dm-S.M)
    print(f"delta={delta:.0e} a={a} M'={Mp}: LHS={lhs:+.10e} lin={I['lin']:+.10e} Rem={I['remT']:+.4e}  LHS-lin-Rem(Taylor)={lhs-I['lin']-I['remT']:+.1e}  (exact form {lhs-I['lin']-I['remex']:+.1e})")
    print(f"     D={I['D']:.6e} >= lower bound {I['low']:.6e}: {I['D']>=I['low']}   N={I['N']:.4e}  N/(sqrt(delta D)+D)={I['N']/(np.sqrt(delta*I['D'])+I['D']):.3f}  |Rem|/(|D_inf|+N)^2={abs(I['remT'])/(abs(Dinf)+I['N'])**2:.4f}")
def second_variation(delta):
    """Q1 = 1/2 int g^2/|phi'| dz + int kappa[Delta g e_m + 1/2 Delta^2 f_0 e_mm]dz  (quadratic part of D+Rem, fixed (r,q,L))
       Q2 = formula qecdef of arXiv:2305.02098 with delta f|_w = g + w d_w f_0 dlam, dlam = e^{2 lam0} Delta/r"""
    S=Shell(delta); xr,wr=leggauss(400); r=.5*(S.Rmin+S.Rmax)+.5*(S.Rmax-S.Rmin)*xr; wr=wr*.5*(S.Rmax-S.Rmin)
    g=lambda r,q,L,f0:f0*psi(r,q,L)
    def F(rr,Y):                                     # (kappa Delta)' = 4pi^2 int h_0 g dq dL
        n=f0nodes(S,rr)
        if not n: return [0.]
        q,L,w,f0=n; ra=np.array([rr]); return [P4*np.sum(w*float(S.kappa(ra)[0])*e_(rr,q,L,float(S.m0(ra)[0]))*g(rr,q,L,f0))]
    sol=solve_ivp(F,(S.Rmin,S.Rmax),[0.],method='DOP853',rtol=1e-11,atol=1e-16,dense_output=True,max_step=.5)
    Q1=Q2=pos=0.
    for ri,wi in zip(r,wr):
        n=f0nodes(S,ri)
        ra=np.array([ri]); m0=float(S.m0(ra)[0]); kap=float(S.kappa(ra)[0]); x=1-2*m0/ri; D=float(sol.sol(ri)[0])/kap; dl=D/(ri*x)
        y=float(S.y(ra)[0]); rho,p=[delta*v for v in S.GH(ri,y)]; mup=(m0/ri**2+4*np.pi*ri*p)/x
        Q2-=.5*wi*kap*x*(2*ri*mup+1)*dl*dl
        if n:
            q,L,w,f0=n; G=g(ri,q,L,f0); ph=delta/S.Ed*(L-S.L0); W=wi*P4*w; v=np.sqrt(1+x*q*q+L/ri**2); ww=np.sqrt(x)*q
            t=.5*np.sum(W*G*G/ph); pos+=t
            Q1+=t+np.sum(W*kap*(D*G*em(ri,q,L,m0)+.5*D*D*f0*emm(ri,q,L,m0)))
            dfw=G-ph*kap*np.sqrt(x)*ww**2/v*dl                         # e^{mu0}=kappa e^{-lam0}=kappa sqrt(x)
            Q2+=.5*np.sum(W*dfw**2/ph)
    mt=S.mt; Dinf=float(sol.sol(S.Rmax)[0]); Q2-=.5*Dinf**2/(S.Rmax-2*mt)     # exact exterior tail of the last integral
    print(f"delta={delta:.0e}: Q(this work)={Q1:.10e}  Q(2305.02098)={Q2:.10e}  rel.diff={Q1/Q2-1:+.1e};  Q/positive part={Q1/pos:.6f}")
if __name__=='__main__':
    for d in (1e-3,1e-4): second_variation(d)
    test(1e-3,.1,2e-4,1e-5,1.)
    test(1e-3,-.3,5e-4,3e-5,1.004)
    test(1e-4,.2,1e-5,1e-6,.9995)
