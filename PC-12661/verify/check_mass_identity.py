"""Integrated mass identity on explicit spherically symmetric examples (all boundary terms, slit coordinates).
g = a(r)^2 dr^2 + r^2 dOmega^2 on r>=r0;  K = p(r)(3 nu nu - g) (trace free);  f=f(r), Vb=v(r) arbitrary; gb=g+v^2 df^2.
qb = a^2 C^2 dr^2 + r^2 dtheta^2, C^2=1+S^2, S=v|f'|/a.   Conformal radius: s(r)=log(r/r0)-type:  ds = a C dr/r.
rhobar = N (e^s+e^{-s}) sin(theta) with s(r0)=0 (Neumann at r0), N fixed by rhobar ~ r sin(theta) at infinity.  tip = 2N.
Identity to test:
 16 pi m = int e^phi [V 16pi mu + 16 pi J(xi) + V Q(K') - 2 P(xi,grad phi)] dV_g + 2 int |dU|^2 dx
           - 2 int_S e^phi [V H + xi_nu tr_S K] dS + 4 pi^2 tip ,     phi = U - log Vb, e^U = rhobar/(r sin theta)."""
import numpy as np
from scipy.integrate import quad, solve_ivp
def run(m,A,f1,f0,vfun,dvfun,p0,label):
    # a(r)^{-2} = 1 - 2 m(r)/r with m(r) = m - A/r (so ADM mass m)
    r0=1.0
    M=lambda r: m-A/r; dM=lambda r: A/r**2
    a=lambda r: (1-2*M(r)/r)**-0.5
    da=lambda r: a(r)**3*(dM(r)/r-M(r)/r**2)
    f=lambda r: f0*np.exp(-f1*(r-r0))            # rapidly decaying
    fp=lambda r: -f1*f(r); fpp=lambda r: f1*f1*f(r)
    v=vfun; vp=dvfun
    p=lambda r: p0/r**3*(1+0.3*np.sin(r)); dp=lambda r: -3*p0/r**4*(1+0.3*np.sin(r))+p0/r**3*0.3*np.cos(r)
    # signed S along nu: xi = -v^2 grad f = -v^2 f'/a nu ; xi_nu=-v^2 f'/a
    Sg=lambda r: v(r)*fp(r)/a(r)                 # signed: V̄ f_nu
    C=lambda r: np.sqrt(1+Sg(r)**2)
    # s(r)=int_{r0}^r a C dr/r ; write s = log r - log r0 + int (aC-1)/r
    Rmax=4000.
    sol=solve_ivp(lambda r,y:[(a(r)*C(r)-1)/r],(r0,Rmax),[0.],rtol=1e-12,atol=1e-14,dense_output=True)
    I=lambda r: sol.sol(r)[0]
    # tail: a-1 ~ m/r => int_{Rmax}^inf (a-1)/r
    tail=quad(lambda t:(a(1/t)-1)/t,0,1/Rmax,epsabs=1e-14)[0]
    Iinf=I(Rmax)+tail
    I=lambda r: sol.sol(r)[0] if r<=Rmax else Iinf-quad(lambda t:(a(1/t)-1)/t,0,1/r,epsabs=1e-15)[0]
    s=lambda r: np.log(r/r0)+I(r)
    N=r0*np.exp(-Iinf)                            # rhobar -> N e^s sin = N r/r0 e^{Iinf} sin = r sin
    tip=2*N
    eU=lambda r: N*(np.exp(s(r))+np.exp(-s(r)))/r
    U=lambda r: np.log(eU(r))
    dU=lambda r: np.tanh(s(r))*a(r)*C(r)/r-1/r    # d/dr
    # flat energy: 2pi int rhobar |dU|^2_{conf} ds dtheta, U_s=dU/(ds/dr): int sin =2
    en=lambda r: 2*np.pi*2*N*(np.exp(s(r))+np.exp(-s(r)))*dU(r)**2/(a(r)*C(r)/r)
    def split(F,b=60.):
        return quad(F,r0,3,epsabs=1e-12,epsrel=1e-12,limit=400)[0]+quad(F,3,b,epsabs=1e-12,epsrel=1e-12,limit=800)[0]+quad(lambda t:F(1/t)/t**2,1/Rmax,1/b,epsabs=1e-12,epsrel=1e-12,limit=400)[0]+quad(lambda t:F(1/t)/t**2,1e-9,1/Rmax,epsabs=1e-10,epsrel=1e-9,limit=200)[0]
    E=split(en)
    # g-data: mu, J
    def bulk(r):
        ar=a(r); Rsc=4*dM(r)/r**2                 # scalar curvature of a^2dr^2+r^2dO
        mu16=Rsc-6*p(r)**2                        # |K|^2 = p^2(4+1+1)=6p^2
        # div K (nu component): K = 3p nu nu - p g ; div = 3 nu(p) + 3 p div nu - nu(p) = 2 p'/a + 3p*2/(r a)
        divK=(2*dp(r)+6*p(r)/r)/ar
        xinu=-v(r)**2*fp(r)/ar
        V=v(r)*C(r)
        # h: h_ij=-(sym grad xi)/V ; xi=x nu ; grad xi: nu nu: x'/a ; tangential: x/(r a)
        x=xinu; ap=da(r)
        xp=-(2*v(r)*vp(r)*fp(r)/ar+v(r)**2*fpp(r)/ar-v(r)**2*fp(r)*ap/ar**2)
        h11=-(xp/ar)/V; ht=-(x/(r*ar))/V
        k11=h11-2*p(r); kt=ht+p(r)
        Q=k11**2+2*kt**2-(k11+2*kt)**2
        dphi=(dU(r)-vp(r)/v(r))/ar
        Pxi=x*(k11-(k11+2*kt))*dphi               # P(xi,grad phi)
        ephi=eU(r)/v(r)
        return ephi*(V*mu16+2*divK*x+V*Q-2*Pxi)*4*np.pi*r**2*ar
    B=split(bulk)
    ar=a(r0); H=2/(r0*ar); trS=2*(-p(r0)); xinu=-v(r0)**2*fp(r0)/ar; V=v(r0)*C(r0)
    bd=-2*eU(r0)/v(r0)*(V*H+xinu*trS)*4*np.pi*r0**2
    lhs=16*np.pi*m; rhs=B+2*E+bd+4*np.pi**2*tip
    print(f'{label}: 16 pi m={lhs:.9f}  rhs={rhs:.9f}  diff={lhs-rhs:.2e}   (bulk={B:.5f}, 2E={2*E:.5f}, bd={bd:.5f}, tip={4*np.pi**2*tip:.5f})')
one=lambda r:1.0+0*r; zero=lambda r:0.0*r
run(0.3,0.05,2.0,0.0,one,zero,0.0,'no deformation      ')
run(0.3,0.05,2.0,1.5,one,zero,0.7,'V=1, f, K           ')
run(0.3,0.1,1.5,3.0,lambda r:1-0.6*np.exp(-(r-1)),lambda r:0.6*np.exp(-(r-1)),0.4,'V(r), f, K          ')
run(0.4,-0.05,1.0,-2.0,lambda r:1+0.8*np.exp(-0.7*(r-1)),lambda r:-0.56*np.exp(-0.7*(r-1)),-0.5,'V(r), f<0, K        ')

# ---- second test: deformation cut off at finite R0 with f'(R0)!=0 (corner term at the outer boundary) -------------------------------------
def corner(m,A,R0,f1,f0,p0,label):
    r0=1.0; M=lambda r:m-A/r; dM=lambda r:A/r**2; a=lambda r:(1-2*M(r)/r)**-0.5
    fp=lambda r:-f1*f0*np.exp(-f1*(r-r0)) if r<R0 else 0.; fpp=lambda r:f1*f1*f0*np.exp(-f1*(r-r0)) if r<R0 else 0.
    p=lambda r:p0/r**3; dp=lambda r:-3*p0/r**4
    v=lambda r:1+0.3/r; vp=lambda r:-0.3/r**2
    C=lambda r:np.sqrt(1+(v(r)*fp(r)/a(r))**2)
    def seg(F,lo,hi): return quad(F,lo,hi,epsabs=1e-13,epsrel=1e-12,limit=500)[0]
    Iinf=seg(lambda r:(a(r)*C(r)-1)/r,r0,R0)+quad(lambda t:(a(1/t)-1)/t,0,1/R0,epsabs=1e-14)[0]
    s=lambda r: np.log(r/r0)+(seg(lambda x:(a(x)*C(x)-1)/x,r0,r) if r<=R0 else Iinf-quad(lambda t:(a(1/t)-1)/t,0,1/r,epsabs=1e-14)[0])
    N0=r0*np.exp(-Iinf); eU=lambda r:2*N0*np.cosh(s(r))/r
    dU=lambda r:np.tanh(s(r))*a(r)*C(r)/r-1/r
    en=lambda r:2*np.pi*4*N0*np.cosh(s(r))*dU(r)**2/(a(r)*C(r)/r)
    def bulk(r):
        ar=a(r); da=ar**3*(dM(r)/r-M(r)/r**2); mu=4*dM(r)/r**2-6*p(r)**2; divK=(2*dp(r)+6*p(r)/r)/ar; x=-v(r)**2*fp(r)/ar; V=v(r)*C(r)
        xp=-(2*v(r)*vp(r)*fp(r)/ar+v(r)**2*fpp(r)/ar-v(r)**2*fp(r)*da/ar**2); k11=-(xp/ar)/V-2*p(r); kt=-(x/(r*ar))/V+p(r)
        Q=k11**2+2*kt**2-(k11+2*kt)**2; dphi=(dU(r)-vp(r)/v(r))/ar
        return eU(r)/v(r)*(V*mu+2*divK*x+V*Q-2*x*(-2*kt)*dphi)*4*np.pi*r**2*ar
    out=lambda r:eU(r)*(4*dM(r)/r**2)*4*np.pi*r**2*a(r)
    E=seg(en,r0,R0)+quad(lambda t:en(1/t)/t**2,1e-9,1/R0,epsabs=1e-11,limit=400)[0]
    B=seg(bulk,r0,R0)+quad(lambda t:out(1/t)/t**2,1e-9,1/R0,epsabs=1e-11,limit=400)[0]
    H=2/(r0*a(r0)); x=-v(r0)**2*fp(r0)/a(r0); bd=-2*eU(r0)/v(r0)*(v(r0)*C(r0)*H+x*(-2*p(r0)))*4*np.pi*r0**2
    Rm=R0*(1-1e-13); H=2/(R0*a(R0)); x=-v(Rm)**2*fp(Rm)/a(Rm); V=v(Rm)*C(Rm)
    co=2*eU(R0)/v(Rm)*(v(Rm)*H/C(Rm)-v(Rm)*H+x*x*H/V+x*(-2*p(R0)))*4*np.pi*R0**2
    tot=B+2*E+bd+co+4*np.pi**2*2*N0
    print(f'{label}: 16 pi m={16*np.pi*m:.8f} rhs={tot:.8f} diff={16*np.pi*m-tot:.1e} (corner term={co:.5f})')
corner(0.3,0.05,3.0,0.6,2.0,0.5,'corner at R0=3, K!=0')
corner(0.4,0.1,2.0,0.4,-3.0,0.6,'corner at R0=2, f<0  ')
