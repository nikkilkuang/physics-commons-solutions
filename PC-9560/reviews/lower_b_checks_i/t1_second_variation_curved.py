"""Independent test of (4.6), (4.7) in CURVED axisymmetric metrics (the author's script is flat only).
g = e^{2a}(d rho^2) + e^{2b} dz^2 + rho^2 e^{2c} dtheta^2,  a,b,c arbitrary smooth functions of (rho,z).
W = solution of the minimal surface ODE between two arbitrary curves S (below) and T (above); Omega = side containing the axis.
F(eps) = |W_eps| - cos(gS)*s - cos(gT)*t, W_eps = W moved by eps along the g-unit normal (outward), cut by S and T.
Compare F''(0) with 2 pi chi - 1/2 int(R+|A|^2) + int H_S/sin gS - int H_T/sin gT, chi = 0 (annulus) or 1 (disc from the axis to S)."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from numpy.polynomial import polynomial as Pl
rho,z=sp.symbols('rho z',positive=True)
def geom(a,b,c):
    # full scalar curvature by brute force from the 3-metric
    th=sp.symbols('theta'); X=[rho,z,th]
    g=sp.diag(sp.exp(2*a),sp.exp(2*b),rho**2*sp.exp(2*c)); gi=g.inv()
    G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    def Ric(j,k):
        e=0
        for i in range(3):
            e+=sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])
            for l in range(3): e+=G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i]
        return e
    R=sum(gi[i,i]*Ric(i,i) for i in range(3))
    f=lambda e: sp.lambdify((rho,z),e,'numpy')
    d={'R':f(R)}
    for n,e in (('a',a),('b',b),('c',c)):
        d[n]=f(e+0*rho); d[n+'r']=f(sp.diff(e,rho)+0*rho); d[n+'z']=f(sp.diff(e,z)+0*rho)
    return d
# geometry of a curve (r(u),z(u)) in the 2-metric e^{2a}dr^2+e^{2b}dz^2; orthonormal frame e1=e^{-a}d_r, e2=e^{-b}d_z; tangent=(cos p, sin p)
# geodesic curvature kg (w.r.t. left normal n=(-sin p, cos p)) = dp/ds + omega(T), omega = connection form: de1 terms
def omega(M,r,z_,p):
    # nabla_T e1 = w e2 , w = (e^{-a} b_r) sin p - (e^{-b} a_z) cos p
    return np.exp(-M['a'](r,z_))*M['br'](r,z_)*np.sin(p)-np.exp(-M['b'](r,z_))*M['az'](r,z_)*np.cos(p)
def dlogf_n(M,r,z_,p):  # derivative of log(rho e^c) along left normal
    return -np.sin(p)*np.exp(-M['a'](r,z_))*(1/r+M['cr'](r,z_))+np.cos(p)*np.exp(-M['b'](r,z_))*M['cz'](r,z_)
def rhs(M):
    # H w.r.t. left normal n:  div n = -kg + d_n log f  (n moves; curvature kg toward n) = 0
    def F(s,y):
        r,zz,p=y
        return [np.exp(-M['a'](r,zz))*np.cos(p),np.exp(-M['b'](r,zz))*np.sin(p),dlogf_n(M,r,zz,p)-omega(M,r,zz,p)]
    return F
def H_curve(M,h,hp,hpp,r):   # mean curvature (div of normal) of the surface z=h(r) w.r.t. the UPWARD unit normal
    zz=h(r); a_,b_=M['a'](r,zz),M['b'](r,zz)
    # p = atan2(e^b h', e^a)
    q=np.exp(b_-a_)*hp(r); p=np.arctan(q)
    dq=q*((M['br'](r,zz)-M['ar'](r,zz))+(M['bz'](r,zz)-M['az'](r,zz))*hp(r))+np.exp(b_-a_)*hpp(r)
    ds=np.sqrt(np.exp(2*a_)+np.exp(2*b_)*hp(r)**2)
    kg=dq/(1+q*q)/ds+omega(M,r,zz,p)
    return -kg+dlogf_n(M,r,zz,p)
def area_graph(M,h,hp,r0,r1):
    return quad(lambda r:2*np.pi*r*np.exp(M['c'](r,h(r)))*np.sqrt(np.exp(2*M['a'](r,h(r)))+np.exp(2*M['b'](r,h(r)))*hp(r)**2),r0,r1,epsabs=1e-13,epsrel=1e-13,limit=300)[0]
def test(M,S,T,r0,p0,L,chi,label,tol=2e-6):
    hS,hSp,hSpp=S
    F=rhs(M)
    if chi==0:
        y0=[r0,hS(r0),p0]
        fw=solve_ivp(F,[0,L],y0,method='DOP853',rtol=1e-12,atol=1e-13,dense_output=True)
        bw=solve_ivp(F,[0,-0.15],y0,method='DOP853',rtol=1e-12,atol=1e-13,dense_output=True)
        sol=lambda s: fw.sol(s) if s>=0 else bw.sol(s)
        smin=-0.15
    else:   # start on the axis at height z0=r0, horizontal; series start at small r
        e=1e-4; z0=r0
        # near the axis: p ~ k r e^{..}; minimal: total curvature zero -> z'' from regularity: 2*kg0 = d_n(...) ; use fixed point: p(e)=alpha*e
        al=[0.0]
        for _ in range(3):
            # p' at 0 = d_n log f + ... with  -sin p/r -> -alpha ; p' = alpha => 2 alpha = c_z e^{-b} - omega-part
            A=np.exp(-M['a'](1e-9,z0)); 
            val=np.exp(-M['b'](1e-9,z0))*(M['cz'](1e-9,z0)+M['az'](1e-9,z0))
            al[0]=val/2/A*1.0
        p1=al[0]*e
        y0=[e,z0+np.exp(-M['b'](1e-9,z0))*al[0]*e*e/2*np.exp(M['a'](1e-9,z0)),p1]
        fw=solve_ivp(F,[0,L],y0,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
        s0=e*np.exp(M['a'](1e-9,z0))
        sol=lambda s: fw.sol(s-s0) if s>=s0 else np.array([s*np.exp(-M['a'](1e-9,z0)),z0+0.5*al[0]*np.exp(-M['b'](1e-9,z0)-M['a'](1e-9,z0))*s*s,al[0]*np.exp(-M['a'](1e-9,z0))*s])
        smin=0.0
    def pt(s,eps,sgn):
        r,zz,p=sol(s)
        # outward normal (away from Omega): sgn * left normal ; coordinates displacement
        nr,nz=-np.sin(p)*np.exp(-M['a'](r,zz)),np.cos(p)*np.exp(-M['b'](r,zz))
        return r+eps*sgn*nr, zz+eps*sgn*nz
    if chi==0:
        sgn=-1.0    # W goes upward, left normal points to the axis -> outward = right normal
        sT=brentq(lambda s:sol(s)[1]-T[0](sol(s)[0]),0.02,L)
        sS=0.0
    else:
        sgn=+1.0 if TOP else -1.0
        sS=brentq(lambda s:sol(s)[1]-hS(sol(s)[0]),0.05,L)
    def dA(s,eps):   # area density of W_eps (exact derivative by complex-free central differences of the ODE solution)
        h=1e-4 if s-1e-4>smin else 0
        if h==0: s=smin+1e-4; h=1e-4*0.5
        (r1,z1),(r2,z2)=pt(s-h,eps,sgn),pt(s+h,eps,sgn); (r3,z3),(r4,z4)=pt(s-h/2,eps,sgn),pt(s+h/2,eps,sgn)
        dr=(4*(r4-r3)/h-(r2-r1)/(2*h))/3; dz=(4*(z4-z3)/h-(z2-z1)/(2*h))/3
        r,zz=pt(s,eps,sgn)
        return 2*np.pi*r*np.exp(M['c'](r,zz))*np.sqrt(np.exp(2*M['a'](r,zz))*dr**2+np.exp(2*M['b'](r,zz))*dz**2)
    gl=np.polynomial.legendre.leggauss(60)
    def Aw(eps,s1,s2):
        x=(s2-s1)/2*gl[0]+(s1+s2)/2
        return (s2-s1)/2*sum(w*dA(xx,eps) for w,xx in zip(gl[1],x))
    # angles
    def cosang(s,C,outw):   # conormal of W pointing out of W ; conormal of wetted region pointing out of Omega (=increasing rho) for annulus / disc below
        r,zz,p=sol(s); nu=np.array([np.cos(p),np.sin(p)])*outw
        q=np.arctan(np.exp(M['b'](r,zz)-M['a'](r,zz))*C[1](r)); nb=np.array([np.cos(q),np.sin(q)])
        return nu,nb
    if chi==0:
        nu,nb=cosang(0.0,S,-1.0); cS=nu@nb; nu,nb=cosang(sT,T,+1.0); cT=nu@nb
    else:
        # Omega = region between the disc and S around the axis (wetted part of S = disc around the axis): conormal out of Omega = increasing rho
        nu,nb=cosang(sS,S,+1.0); cS=nu@nb
    def Fe(eps):
        if chi==0:
            s1=brentq(lambda s:(lambda q:q[1]-hS(q[0]))(pt(s,eps,sgn)),-0.12,0.12); s2=brentq(lambda s:(lambda q:q[1]-T[0](q[0]))(pt(s,eps,sgn)),sT-0.1,sT+0.1)
            r1=pt(s1,eps,sgn)[0]; r2=pt(s2,eps,sgn)[0]
            return Aw(eps,s1,s2)-cS*(area_graph(M,S[0],S[1],rS0,r1))-cT*(area_graph(M,T[0],T[1],rT0,r2)), area_graph(M,S[0],S[1],rS0,r1)
        s2=brentq(lambda s:(lambda q:q[1]-hS(q[0]))(pt(s,eps,sgn)),sS-0.1,sS+0.1); r2=pt(s2,eps,sgn)[0]
        return Aw(eps,smin,s2)-cS*area_graph(M,S[0],S[1],rS0,r2), area_graph(M,S[0],S[1],rS0,r2)
    if chi==0: rS0=sol(0.0)[0]; rT0=sol(sT)[0]
    else: rS0=sol(sS)[0]
    hh=0.02; N=9; nodes=hh*np.cos(np.pi*(np.arange(N)+0.5)/N)
    vals=np.array([Fe(e) for e in nodes]); 
    co=np.linalg.solve(np.vander(nodes/hh,N,increasing=True),vals)
    F1,F2=co[1,0]/hh,2*co[2,0]/hh**2; s1dot=co[1,1]/hh
    # formula
    def quadW(fun,s1,s2):
        x=(s2-s1)/2*gl[0]+(s1+s2)/2; return (s2-s1)/2*sum(w*fun(xx) for w,xx in zip(gl[1],x))
    def integrand(s):
        s=max(s,smin+1e-7); r,zz,p=sol(s); k2=dlogf_n(M,r,zz,p)
        return 2*np.pi*r*np.exp(M['c'](r,zz))*(M['R'](r,zz)+2*k2**2)
    if chi==0:
        r_,z_,_p=sol(0.0); lS=2*np.pi*r_*np.exp(M['c'](r_,z_)); HS=H_curve(M,*S,r_)          # normal into Y = upward
        r2,z2,_p=sol(sT); lT=2*np.pi*r2*np.exp(M['c'](r2,z2)); HT=H_curve(M,*T,r2)            # normal out of Y = upward
        Rpart=quadW(lambda s:2*np.pi*max(sol(s)[0],1e-9)*np.exp(M['c'](*sol(s)[:2]))*M['R'](*sol(s)[:2]),0.0,sT)
        Q=-0.5*quadW(integrand,0.0,sT)+lS*HS/np.sqrt(1-cS**2)-lT*HT/np.sqrt(1-cT**2)
        sd=lS/np.sqrt(1-cS**2)
        info=f'cosS={cS:+.3f} cosT={cT:+.3f} HS={HS:+.3f} HT={HT:+.3f} int R={Rpart:+.3f}'
    else:
        r_,z_,_p=sol(sS); lS=2*np.pi*r_*np.exp(M['c'](r_,z_)); HS=H_curve(M,*S,r_)*(+1.0 if TOP else -1.0)
        Q=2*np.pi-0.5*quadW(integrand,smin+1e-6,sS)+lS*HS/np.sqrt(1-cS**2); sd=lS/np.sqrt(1-cS**2)
        info=f'cosS={cS:+.3f} HS={HS:+.3f}'
    ok=abs(F2-Q)<tol*max(1,abs(Q)) and abs(F1)<1e-5 and abs(s1dot-sd)<1e-5*sd
    print(f'{label:34s} {info}\n    F\'={F1:+.1e}  F\'\'(numeric)={F2:+.7f}  Q(4.7)={Q:+.7f}  ds/dtau={s1dot:.6f} vs l/sin={sd:.6f}  {"ok" if ok else "FAIL"}')
    return ok
allok=True
# --- annuli -------------------------------------------------------------------------------------------------
a=sp.Rational(1,5)*sp.sin(rho+2*z)+z**2/10; b=sp.Rational(3,10)*sp.cos(2*rho-z); c=sp.Rational(1,4)*sp.sin(3*z)*rho/2+rho**2/20
M1=geom(a,b,c)
S1=(lambda r:0.1*r*r-0.2*r,lambda r:0.2*r-0.2,lambda r:0.2+0*r); T1=(lambda r:0.6+0.15*np.sin(2*r),lambda r:0.3*np.cos(2*r),lambda r:-0.6*np.sin(2*r))
allok&=test(M1,S1,T1,1.0,1.9,3.0,0,'annulus, metric 1, angle A')
allok&=test(M1,S1,T1,1.4,1.2,3.0,0,'annulus, metric 1, angle B')
f=sp.log(1+sp.Rational(1,2)/sp.sqrt(rho**2+(z-1)**2+sp.Rational(1,3)))*2
M2=geom(f,f,f)            # conformally flat, R != 0
S2=(lambda r:0*r,lambda r:0*r,lambda r:0*r); T2=(lambda r:0.5-0.1*r*r,lambda r:-0.2*r,lambda r:-0.2+0*r)
allok&=test(M2,S2,T2,0.8,2.2,3.0,0,'annulus, conformal metric 2')
a3=sp.Rational(1,2)*sp.exp(-rho**2)*z; b3=-rho*z/4; c3=sp.Rational(1,3)*sp.cos(3*rho)
M3=geom(a3,b3,c3)
allok&=test(M3,S1,T1,0.9,1.5,3.0,0,'annulus, metric 3')
# --- discs: metric regular on the axis: a=c there, even in rho -------------------------------------------------
a4=sp.Rational(1,5)*sp.cos(z)*sp.exp(-rho**2)+z/5; c4=a4+rho**2*sp.Rational(1,7)*sp.sin(z); b4=sp.Rational(1,4)*sp.sin(rho**2+z)
M4=geom(a4,b4,c4)
for TOP,S,z0,lab in ((True,(lambda r:-0.5+0.6*r*r,lambda r:1.2*r,lambda r:1.2+0*r),0.1,'disc above S (Omega below disc)'),
                     (True,(lambda r:-0.6+0.4*r*r+0.05*r**4,lambda r:0.8*r+0.2*r**3,lambda r:0.8+0.6*r*r),0.0,'disc above S, second S')):
    allok&=test(M4,S,None,z0,None,3.0,1,lab,tol=2e-5)
print('ALL OK' if allok else 'SOMETHING FAILED')
