"""Nonlinear spherically symmetric Einstein-Vlasov evolution around a black hole: Hamiltonian particle-in-cell code in canonical variables (r,q,L).
f = sum_j w_j S((r-r_j)/h) delta(q-q_j) delta(L-L_j);  mass at the cell edges from  m_{k+1}-m_k = sum_j w_j S_jk e(R_k,q_j,L_j;(m_k+m_{k+1})/2),
H = m at the outer edge = ADM mass;  dr_j/dt = (1/w_j) dH/dq_j, dq_j/dt = -(1/w_j) dH/dr_j.  So the ADM mass is an exact invariant of the semi-discrete
system.  (kappa_k = prod of dm_{l+1}/dm_l is the discrete e^{mu+lambda}.)  Particles that reach r_abs<r_b are absorbed: their local energy is added to the
central mass (exact for the region outside, Birkhoff).  Particles that pass the outer edge Rout are removed for good, also bound ones that would return:
Rout has to be so large that this does not happen; s.nout counts them.  Independent of the analysis in solution.md: uses only (1.2) and Hamilton's equations."""
import numpy as np, numba as nb
from numba import njit, prange
@njit(inline='always')
def bspl(d):                                          # cubic B-spline and derivative, d=(R-r)/h, support |d|<2
    a=abs(d); s=1. if d>=0 else -1.
    if a<1.: return 2./3.-a*a+.5*a*a*a, s*(-2.*a+1.5*a*a)
    if a<2.: b=2.-a; return b*b*b/6., -s*.5*b*b
    return 0.,0.
@njit(parallel=True,fastmath=True,cache=True)
def deposit(r,q,L,w,alive,mb,r0,h,K,nt):              # sigma_k, sigma'_k at the cell mass mb
    n=len(r); s=np.zeros((nt,K)); s1=np.zeros((nt,K)); ch=(n+nt-1)//nt
    for t in prange(nt):
        for j in range(t*ch,min(n,(t+1)*ch)):
            if not alive[j]: continue
            c=(r[j]-r0)/h-.5; k0=int(np.floor(c))-1
            for k in range(max(0,k0),min(K,k0+4)):
                S,_=bspl(k-c); R=r0+(k+.5)*h; x=1.-2.*mb[k]/R; N2=1.+L[j]/(R*R); xq=x*q[j]*q[j]; e=np.sqrt(x*(N2+xq))
                s[t,k]+=w[j]*S*e; s1[t,k]-=w[j]*S*(N2+2.*xq)/(R*e)
    return s,s1
def masses(r,q,L,w,alive,m,Mc,r0,h,K,nt,it=2):
    for _ in range(it):
        mb=.5*(m[1:]+m[:-1]); s,s1=deposit(r,q,L,w,alive,mb,r0,h,K,nt); s=s.sum(0); s1=s1.sum(0)
        m=_march(s,s1,mb,Mc)
    return m,s1
@njit(cache=True)
def _march(s,s1,mb,Mc):                               # Newton step for the implicit relation
    K=len(s); m=np.empty(K+1); m[0]=Mc
    for k in range(K): m[k+1]=(m[k]*(1.+.5*s1[k])+s[k]-s1[k]*mb[k])/(1.-.5*s1[k])
    return m
@njit(cache=True)
def _kap(s1):
    K=len(s1); kap=np.empty(K); G=1.
    for k in range(K-1,-1,-1): kap[k]=G/(1.-.5*s1[k]); G*=(1.+.5*s1[k])/(1.-.5*s1[k])
    return kap
@njit(parallel=True,fastmath=True,cache=True)
def force(r,q,L,alive,mb,kap,r0,h,K):
    n=len(r); rd=np.zeros(n); qd=np.zeros(n)
    for j in prange(n):
        if not alive[j]: continue
        c=(r[j]-r0)/h-.5; k0=int(np.floor(c))-1; a=0.; b=0.
        for k in range(max(0,k0),min(K,k0+4)):
            S,dS=bspl(k-c); R=r0+(k+.5)*h; x=1.-2.*mb[k]/R; e=np.sqrt(x*(1.+L[j]/(R*R)+x*q[j]*q[j]))
            a+=kap[k]*S*x*x*q[j]/e; b+=kap[k]*dS*e/h      # d S((R-r)/h)/dr = -S'/h ; qdot = -dH/dr = + sum kap S' e/h
        rd[j]=a; qd[j]=b
    return rd,qd
class Sim:
    def __init__(s,r,q,L,w,Mc=1.,r_abs=2.3,Rout=70.,h=.1,nt=4,rb=2.5):
        nb.set_num_threads(nt); s.nt=nt; s.r,s.q,s.L,s.w=[np.array(v,float) for v in (r,q,L,w)]; s.alive=np.ones(len(r),np.bool_)
        s.Mc,s.rabs,s.h,s.rb=Mc,r_abs,h,rb; s.r0=r_abs-3*h; s.K=int((Rout-s.r0)/h); s.Rout=s.r0+(s.K-12)*h
        s.t=0.; s.m=np.full(s.K+1,Mc); s.m,_=masses(s.r,s.q,s.L,s.w,s.alive,s.m,s.Mc,s.r0,h,s.K,nt,6); s.Eout=0.; s.nout=0
        s.edges=s.r0+h*np.arange(s.K+1); s.cr={}                       # crossings of r_b: j -> (t, eps)
    def eps(s,j=None):                               # local energy as deposited: sum_k S_jk e(R_k,q_j,L_j;m_k)  (so that sums of eps are exact mass differences)
        j=np.arange(len(s.r)) if j is None else np.asarray(j); mb=.5*(s.m[1:]+s.m[:-1]); r,q,L=s.r[j],s.q[j],s.L[j]
        c=(r-s.r0)/s.h-.5; k0=np.floor(c).astype(int)-1; o=np.zeros(len(j))
        for i in range(4):
            k=np.clip(k0+i,0,s.K-1); a=np.abs(k0+i-c); S=np.where(a<1,2/3-a*a+.5*a**3,np.where(a<2,(2-a)**3/6,0.)); R=s.r0+(k+.5)*s.h; x=1-2*mb[k]/R
            o+=S*np.sqrt(np.clip(x*(1+L/R**2+x*q*q),0,None))
        return o
    def rhs(s,r,q):
        s.m,s1=masses(r,q,s.L,s.w,s.alive,s.m,s.Mc,s.r0,s.h,s.K,s.nt); return force(r,q,s.L,s.alive,.5*(s.m[1:]+s.m[:-1]),_kap(s1),s.r0,s.h,s.K)
    def step(s,dt):
        r,q=s.r,s.q; a1,b1=s.rhs(r,q); a2,b2=s.rhs(r+.5*dt*a1,q+.5*dt*b1); a3,b3=s.rhs(r+.5*dt*a2,q+.5*dt*b2); a4,b4=s.rhs(r+dt*a3,q+dt*b3)
        rn=r+dt/6*(a1+2*a2+2*a3+a4); qn=q+dt/6*(b1+2*b2+2*b3+b4); s.t+=dt
        new=np.nonzero(s.alive&(r>s.rb)&(rn<=s.rb))[0]; s.outw=np.nonzero(s.alive&(r<=s.rb)&(rn>s.rb))[0]
        s.r,s.q=rn,qn; s.m,_=masses(s.r,s.q,s.L,s.w,s.alive,s.m,s.Mc,s.r0,s.h,s.K,s.nt,3)
        for j,e in zip(new,s.eps(new)): s.cr[int(j)]=(s.t,float(e))
        ab=np.nonzero(s.alive&(s.r<s.rabs))[0]; ou=np.nonzero(s.alive&(s.r>s.Rout))[0]; s.nout+=len(ou)
        if len(ab)+len(ou):
            M0=s.m[-1]; s.alive[ab]=False; s.alive[ou]=False
            if len(ab):                                                # choose the new central mass so that the mass outside is unchanged
                eo=np.sum(s.w[ou]*s.eps(ou)) if len(ou) else 0.; s.Mc+=np.sum(s.w[ab]*s.eps(ab))
                for _ in range(3):
                    s.m,_=masses(s.r,s.q,s.L,s.w,s.alive,s.m,s.Mc,s.r0,s.h,s.K,s.nt,3); s.Mc+=(M0-eo)-s.m[-1]
                s.m,_=masses(s.r,s.q,s.L,s.w,s.alive,s.m,s.Mc,s.r0,s.h,s.K,s.nt,3)
                s.Eout+=eo
            else:
                s.m,_=masses(s.r,s.q,s.L,s.w,s.alive,s.m,s.Mc,s.r0,s.h,s.K,s.nt,3); s.Eout+=M0-s.m[-1]
        return s
    def Madm(s): return s.m[-1]+s.Eout
def quiet_shell(S,nE=24,nL=12,ntheta=96,seed=1):
    """Shell sampled uniformly in time-angle along orbits: weights f_0 4 pi^2 dE dL dt, f-values and orbit energies returned."""
    from scipy.optimize import brentq, minimize_scalar
    from numpy.polynomial.legendre import leggauss
    rng=np.random.default_rng(seed); xl,wl=leggauss(nL); xe,we=leggauss(nE)
    h=lambda r,L:float(S.Ed*np.exp(-S.y(np.array([r]))[0])*np.sqrt(1+L/r**2))
    from grs_shell import sL
    bot=lambda L:minimize_scalar(lambda r:h(r,L),bounds=(sL(L)+1e-6,60.),method='bounded',options=dict(xatol=1e-10))
    Lm=brentq(lambda L:bot(L).fun-S.Ed,S.L0,S.L1+1.,xtol=1e-9); out=[]
    for Li,wi in zip(S.L0+.5*(Lm-S.L0)*(1+xl),wl*.5*(Lm-S.L0)):
        o=bot(Li); r0,Em=o.x,o.fun
        for E,wE in zip(Em+.5*(S.Ed-Em)*(1+xe),we*.5*(S.Ed-Em)):
            lo=brentq(lambda r:h(r,Li)-E,sL(Li),r0,xtol=1e-13); hi=brentq(lambda r:h(r,Li)-E,r0,80.,xtol=1e-13)
            th=np.linspace(0,np.pi,2001); r=.5*(lo+hi)-.5*(hi-lo)*np.cos(th); th_=.5*(th[1:]+th[:-1]); rm=.5*(lo+hi)-.5*(hi-lo)*np.cos(th_)
            x=1-2*S.m0(rm)/rm; em2=np.exp(-2*S.y(rm))*S.Ed**2; q=np.sqrt(np.clip((E*E/em2-1-Li/rm**2)/x,1e-300,None))
            rdot=em2*x*q/E                                          # dH/dq = e^{2mu} e^{-2lam} q/E
            T=np.concatenate([[0.],np.cumsum((th[1]-th[0])*.5*(hi-lo)*np.sin(th_)/rdot)]); Th=T[-1]        # half period
            tt=(np.arange(ntheta)+rng.random())/ntheta*2*Th; sg=np.where(tt<Th,1.,-1.); ta=np.where(tt<Th,tt,2*Th-tt)
            ri=.5*(lo+hi)-.5*(hi-lo)*np.cos(np.interp(ta,T,th)); x=1-2*S.m0(ri)/ri
            qi=sg*np.sqrt(np.clip((E*E*np.exp(2*S.y(ri))/S.Ed**2-1-Li/ri**2)/x,0,None)); f=S.delta*(1-E/S.Ed)**S.k*(Li-S.L0)**S.l
            out.append(np.stack([ri,qi,np.full(ntheta,Li),np.full(ntheta,4*np.pi**2*f*wi*wE*2*Th/ntheta),np.full(ntheta,f)]))
    return np.concatenate(out,1)
