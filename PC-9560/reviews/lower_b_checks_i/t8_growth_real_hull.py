r"""Step 3 on a REAL hull: psi^4 delta with psi of t5 (R=0), S={z=0}, T = the minimal sphere that touches S at q (h=h*(c)).
Critical walls Omega_eta between S and T: cos gT=1/2, cos gS=-(1/2-eta).  Checks: hull inequality (4.5) t <= s+|W|, (4.8), G'=s, G'' >= x^2/Q(1), and
Q(1) <= x max H_S (chi=0, R=0, H_T=0)."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np, sys
sys.path.insert(0,'reviews/lower_b_checks_i')
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from t5_contact_search import setup, contact
GL=np.polynomial.legendre.leggauss(60)
def Tcurve(c,h):
    psi,dpsi=setup(c,h)
    def rhs(s,y):
        r,z,p=y; f=psi(r,z); fr,fz=dpsi(r,z)
        return [np.cos(p),np.sin(p),-np.sin(p)/r+4*(-np.sin(p)*fr+np.cos(p)*fz)/f]
    f=psi(0,0.); al=2*dpsi(0,0.)[1]/f; e=1e-6*h
    vert=lambda s,y:y[2]-1.45; vert.terminal=True
    sol=solve_ivp(rhs,[0,50],[e,al*e*e/2,al*e],events=[vert],method='DOP853',rtol=1e-12,atol=1e-15,dense_output=True)
    return sol,al
def run(c,etas):
    h=contact(c); psi,dpsi=setup(c,h); T,al=Tcurve(c,h); rmax=T.y[0,-1]
    sT=lambda r: brentq(lambda s:T.sol(s)[0]-r,0,T.t[-1],xtol=1e-15) if r>2e-6*h else 0.0
    # tabulate u(r), slope
    ss=np.linspace(0,T.t[-1],6001); Y=T.sol(ss); from scipy.interpolate import CubicSpline
    u=CubicSpline(Y[0],Y[1]); du=CubicSpline(Y[0],np.tan(Y[2]))
    U=lambda r: np.where(r<3e-3*h,0.5*al*r*r,u(np.maximum(r,1e-6*h)))
    def rhs(s,y):
        r,z,p=y; f=psi(r,z); fr,fz=dpsi(r,z)
        return [np.cos(p),np.sin(p),-np.sin(p)/r+4*(-np.sin(p)*fr+np.cos(p)*fz)/f]
    def wall(r0,eta):
        cs=0.5-eta; ev=lambda s,y:y[1]-float(U(y[0])); ev.terminal=True; ev.direction=1
        far=lambda s,y:y[0]-0.999*rmax; far.terminal=True
        sol=solve_ivp(rhs,[0,30*float(U(r0))+1e-3*h],[r0,0.0,np.arccos(cs)],events=[ev,far],method='DOP853',rtol=1e-12,atol=1e-16,dense_output=True)
        if len(sol.t_events[0])==0: return None
        r,z,p=sol.y[:,-1]; b=np.arctan(du(r)) if r>3e-3*h else al*r
        return np.cos(p-b)-0.5,sol,r
    def solve(eta):
        rs=np.geomspace(1e-3*h,0.97*rmax,160); prev=None
        for r0 in rs:
            w=wall(r0,eta)
            if w is None: return None
            if prev is not None and w[0]*prev[1]<0:
                return brentq(lambda q:wall(q,eta)[0],prev[0],r0,xtol=1e-15)
            prev=(r0,w[0])
        return None
    def area(fun,r0):   # surface z=fun(r), 0..r0
        x=r0/2*(GL[0]+1); z=fun[0](x); return r0/2*np.sum(GL[1]*2*np.pi*x*psi(x,z)**4*np.sqrt(1+fun[1](x)**2))
    def data(eta):
        r0=solve(eta)
        if r0 is None: return None
        _,sol,r1=wall(r0,eta); L=sol.t[-1]; x=L/2*(GL[0]+1); r,z,p=sol.sol(x); f=psi(r,z); fr,fz=dpsi(r,z)
        W=L/2*np.sum(GL[1]*2*np.pi*r*f**4); k2=(-np.sin(p)/r+2*(-np.sin(p)*fr+np.cos(p)*fz)/f)/f**2; A2=L/2*np.sum(GL[1]*2*np.pi*r*f**4*2*k2**2)
        s=area((lambda q:0*q,lambda q:0*q),r0); t=area((U,lambda q:np.where(q<3e-3*h,al*q,du(np.maximum(q,1e-6*h)))),r1)
        sg=np.sqrt(1-(0.5-eta)**2); f0=psi(r0,0.0); l=2*np.pi*r0*f0**2; H=4*dpsi(r0,0.0)[1]/f0**3
        return W,s,t,l/sg,-0.5*A2+l*H/sg,H,l
    print(f'c={c}: h*={h:.5f}, rho_max of the lower side of T = {rmax:.4f}'); ok=True
    for eta in etas:
        d=1e-3*eta; D=[data(e) for e in (eta-d,eta,eta+d)]
        if any(x is None for x in D): print(f'  eta={eta:.3f}: no critical annular wall below the equator of T'); continue
        G=[-(W-0.5*t+(0.5-e)*s) for e,(W,s,t,*_) in zip((eta-d,eta,eta+d),D)]
        W,s,t,x,Q,H,l=D[1]; dG=(G[2]-G[0])/(2*d); ds=(D[2][1]-D[0][1])/(2*d)
        good=abs(dG/s-1)<1e-4 and ds>=x*x/Q*(1-1e-3) and t<=s+W+1e-9*s and W<=2*eta*s and t>=(1-2*eta)*s and Q<=x*H*(1+1e-9); ok&=good
        print(f'  eta={eta:.3f}: s={s:.4e} |W|/(2 eta s)={W/(2*eta*s):.3f}  (s+|W|-t)/s={(s+W-t)/s:.4f}  G\'/s={dG/s:.6f}  G\'\'/(x^2/Q)={ds*Q/x**2:.3f}  Q/(x H_S)={Q/(x*H):.3f}  l/sqrt(s)={l/np.sqrt(s):.3f} {"ok" if good else "CHECK"}')
    return ok
r=[run(c,(0.01,0.05,0.1,0.2,0.3,0.4)) for c in (-1.0,0.0,0.6,0.9)]
print('ALL OK' if all(r) else 'SOMETHING TO CHECK')
