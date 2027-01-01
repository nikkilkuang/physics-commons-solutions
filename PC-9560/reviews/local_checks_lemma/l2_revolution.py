"""Lemma 4.5 on surfaces of revolution (referee script): ds^2 + G(s)^2 dtheta^2, d_1V = {s=0}, f = s, rho_0 = 1.
Part A: the complete construction of the proof (delta, rho', rho_1, rho_2, v_eps from the ODE (eps^2+v'^2) v' G = const, phi = phi_0(v) sqrt(omega)); J(phi) is computed
        directly from |D phi|^2 + K phi^2 and k_g, and compared with (i) the integrated identity (L3), (ii) the final bound 8|V|/rho_0^2.
Part B: adversarial search: maximise  R(G) = min_phi J / (|V|/rho_0^2)  over all profiles G (piecewise linear, i.e. arbitrary cone circles).  Lemma: R <= 8."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np, sys
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize
rng=np.random.default_rng(12345); ok=True
gx,gw=np.polynomial.legendre.leggauss(12)
def comp(a,b,n):                       # composite Gauss nodes
    e=np.linspace(a,b,n+1); h=(e[1:]-e[:-1])/2; m=(e[1:]+e[:-1])/2
    return (m[:,None]+h[:,None]*gx).ravel(),(h[:,None]*gw).ravel()
def solve_t(c,G,eps):                  # t (eps^2+t^2) = c/G   (monotone, solved by Newton from above)
    y=c/G; t=np.cbrt(y)
    t=np.where(y<eps**3,y/eps**2,t)
    for _ in range(60):
        F=t*(eps**2+t*t)-y; t=t-F/(eps**2+3*t*t)
    return t
def chain(name,G,G1,G2,delta,eps,L=1.0,verbose=True):
    """returns J(phi), bound"""
    global ok
    rp=1-2.5*delta; r1=rp-delta; r2=r1-delta
    s,w=comp(0,rp,1500); Gs,G1s,G2s=G(s),G1(s),G2(s)
    fun=lambda lc:np.sum(w*solve_t(np.exp(lc),Gs,eps))-r1
    lc=brentq(fun,-90,60,xtol=1e-14); c=np.exp(lc); t=solve_t(c,Gs,eps); dir_=2*np.pi*np.sum(w*Gs*t*t); area=2*np.pi*np.sum(w*Gs)   # area of {s<rho'} only; |V| is larger
    # align the last element with {v = rho_2} (kink of phi_0): find s2 with v(s2) = rho_2, then integrate over [0,s2] only
    def vto(b): q,wq=comp(0,b,1500); return np.sum(wq*solve_t(c,G(q),eps))
    s2=brentq(lambda b:vto(b)-r2,1e-6,rp,xtol=1e-14); s,w=comp(0,s2,1500); Gs,G1s,G2s=G(s),G1(s),G2(s); t=solve_t(c,Gs,eps); rp_=s2
    # v at the nodes: composite cumulative integral by element + Lagrange integration inside the elements
    n=1500; T=t.reshape(n,-1); W=w.reshape(n,-1); el=np.cumsum(np.r_[0,(T*W).sum(1)])[:-1]; hh=rp_/n/2
    V_=np.polynomial.legendre.legvander(gx,11); C=np.linalg.solve(V_,T.T); I=np.array([np.polynomial.legendre.legval(gx,np.polynomial.legendre.legint(np.eye(12)[k],lbnd=-1)) for k in range(12)])
    v=(el[:,None]+hh*(C.T@I)).ravel()
    tp=-(eps**2+t*t)*t*G1s/((eps**2+3*t*t)*Gs)         # t'
    om=t*t/(eps**2+t*t); omp=2*eps**2*t/(eps**2+t*t)**2; a=np.pi/(2*r2); on=v<r2
    f0=np.cos(a*v)*on; f1=-a*np.sin(a*v)*on; ps1=2*f0*f1; ps2=-2*a*a*np.cos(2*a*v)*on
    phi=f0*np.sqrt(om); dphi=f1*np.sqrt(om)*t+f0*omp/(2*np.sqrt(om))*tp
    t0=solve_t(c,np.array([G(0.0)]),eps)[0]; ph0=t0/np.sqrt(eps**2+t0**2)
    J=2*np.pi*np.sum(w*(dphi**2*Gs-G2s*phi**2))-2*np.pi*G1(0.0)*ph0**2
    m=1+2*om
    I3=2*np.pi*np.sum(w*Gs*(om*t*t*(f1**2-1.5*ps2)-1.5*ps1*omp*t*tp-f0**2*omp/t*tp**2*(m-(1-om)/2)))
    bnd=8*area
    good=abs(J-I3)<1e-6*(1+abs(I3)+area) and J<=bnd and dir_<=(eps**2+1)*area*(1+1e-10); ok&=good
    if verbose or not good: print(f'{name:34s} delta={delta:.3f} eps={eps:.0e}  J={J:+.7f} (L3)int={I3:+.7f}  J/|V|={J/area:+.4f} (<=8)  phi(0)={ph0:.5f}  int|Dv|^2/|V|={dir_/area:.4f} {"ok" if good else "FAIL"}')
    return J,bnd
def gau(cs,base=0.0):                  # analytic profile G = exp(base + sum a exp(-(s-m)^2/(2 q^2)))
    def L(s,k):
        s=np.asarray(s,float); r=np.zeros_like(s)+(base if k==0 else 0.0)
        for a,m,q in cs:
            u=(s-m)/q; e=a*np.exp(-u*u/2); r=r+(e if k==0 else (-u/q*e if k==1 else (u*u-1)/q**2*e))
        return r
    g=lambda s:np.exp(L(s,0)); return g,(lambda s:g(s)*L(s,1)),(lambda s:g(s)*(L(s,2)+L(s,1)**2))
print('Part A: the construction of the proof on surfaces of revolution')
cases={
 'cylinder':(lambda s:1+0*s,lambda s:0*s,lambda s:0*s),
 'flat annulus, outside of disc .05':(lambda s:.05+s,lambda s:1+0*s,lambda s:0*s),
 'flat disc from outside (R=1.001)':(lambda s:1.001-s,lambda s:-1+0*s,lambda s:0*s),
 'cone, angle 0.1*2pi':(lambda s:.1*(1.001-s),lambda s:-.1+0*s,lambda s:0*s),
 'sphere minus small disc':(lambda s:np.sin(.05+3*s)/3,lambda s:np.cos(.05+3*s),lambda s:-3*np.sin(.05+3*s)),
 'hyperbolic flare':(lambda s:.02*np.cosh(6*s),lambda s:.12*np.sinh(6*s),lambda s:.72*np.cosh(6*s)),
 'cylinder, then closing cap':(lambda s:.3*np.sqrt(np.maximum(1-(np.maximum(s-.7,0)/.3003)**4,1e-9)),None,None)}
xs=np.linspace(0,1,9)
cases['neck 1:0.018:1']=gau([(-4.,.5,.12)])
cases['bulge near d_1V (K>>0)']=gau([(3.2,.08,.035)],np.log(.02))
cases['neck near d_1V']=gau([(-4.,.08,.03),(.7,.6,.15)])
del cases['cylinder, then closing cap']
for nm,(g,g1,g2) in cases.items():
    for delta,eps in ((.02,1e-1),(.005,1e-2),(.005,1e-3)): chain(nm,g,g1,g2,delta,eps)
worst=-9; nneg=0; N=300
for k in range(N):
    n=rng.integers(2,10); amp=rng.choice([.5,1.5,3.]); g=gau([(amp*rng.uniform(-1,1),rng.uniform(-.1,1.1),rng.uniform(.03,.3)) for _ in range(n)])
    J,b=chain(f'random {k}',*g,.005,rng.choice([.3,.03,.003]),verbose=False); worst=max(worst,8*J/b); nneg+=J<0
print(f'{N} random profiles: largest J(phi)/|V| = {worst:.4f} (allowed 8; proof gives 7.40); J(phi) < 0 in {nneg} cases;', 'all consistent' if ok else 'FAIL')
print('Part B: adversarial search over profiles')
def ratio(lg,n):
    G=np.exp(lg); h=1/n; dG=np.diff(G)/h; Gm=(G[1:]+G[:-1])/2
    # J/2pi = sum Gm (dphi)^2/h + dG (phi_{i+1}^2-phi_i^2),  phi_0=1, phi_n=0
    d=np.zeros(n+1); d[:-1]+=Gm/h-dG; d[1:]+=Gm/h+dG; e=-Gm/h
    A=np.diag(d[1:-1])+np.diag(e[1:-1],1)+np.diag(e[1:-1],-1)
    try: L=np.linalg.cholesky(A)
    except np.linalg.LinAlgError: return None
    b=np.zeros(n-1); b[0]=-e[0]; ph=np.r_[1,np.linalg.solve(A,b),0.0]
    dp=np.diff(ph); J=np.sum(Gm*dp**2/h+dG*(ph[1:]**2-ph[:-1]**2)); ar=np.sum(Gm)*h
    # gradient with respect to G (envelope theorem)
    gJ=np.zeros(n+1); gJ[:-1]+=dp**2/h/2-(ph[1:]**2-ph[:-1]**2)/h; gJ[1:]+=dp**2/h/2+(ph[1:]**2-ph[:-1]**2)/h
    ga=np.zeros(n+1); ga[:-1]+=h/2; ga[1:]+=h/2
    R=J/ar; return R,(gJ/ar-J*ga/ar**2)*G,ph
for n in (40,80,160):
    best=(-9,)
    for trial in range(6):
        x0=rng.normal(0,.3,n+1) if trial else np.zeros(n+1)
        x0=np.convolve(np.r_[x0[:3],x0,x0[-3:]],np.ones(7)/7,'valid')
        def fg(x):
            r=ratio(x,n)
            if r is None: return 1e3,np.zeros_like(x)
            return -r[0],-r[1]
        res=minimize(fg,x0,jac=True,method='L-BFGS-B',bounds=[(-12,12)]*(n+1),options=dict(maxiter=3000,maxfun=6000)); r=ratio(res.x,n)
        if r is not None and r[0]>best[0]: best=(r[0],res.x)
    G=np.exp(best[1]-best[1].max()); print(f'n={n}: sup over profiles of min_phi J rho_0^2/|V| = {best[0]:.5f}   (pi^2/4 = {np.pi**2/4:.5f}, pi^2/2 = {np.pi**2/2:.5f}, lemma: 8);  optimal G at s=0,.25,.5,.75,1: {np.round(np.interp([0,.25,.5,.75,1],np.linspace(0,1,n+1),G),3)}')
    ok&=best[0]<8
print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
