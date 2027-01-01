"""Independent test of (3f): along families Omega_eta of critical walls (cos gT = 1/2, cos gS = -(1/2-eta)), G' = s and
G''(eta) = ds/deta >= x^2/Q(1) >= x/4,  x = l/sin gS,  Q(1) from (4.7) with chi = 0.
Example A (flat): S = unit sphere (H_S=2), T = tangent plane at q (H_T = 0): a genuine contact point.
Example B (curved, R of both signs): conformal metric phi^4 delta, S = sphere-like surface, T = surface tangent to S at q.
In B, T is not minimal, so only the general inequality s' >= x^2/Q(1) and G' = s are tested."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
def run(phi,phir,phiz,R,S,T,etas,label,HS,HT,rmin,rmax):
    # S: z=hS(r), T: z=hT(r) >= hS, tangent at r=0.   metric phi^4 delta: weight for the area of curves: r phi^4 dl
    hS,dS=S; hT,dT=T
    def rhs(s,y):       # Euclidean arclength s; minimal for phi^4 delta:  -kappa + d_n log(r phi^4) = 0  (kappa Euclidean curvature toward left normal n)
        r,z,p=y; f=phi(r,z)
        return [np.cos(p),np.sin(p),-np.sin(p)/r+4*(-np.sin(p)*phir(r,z)+np.cos(p)*phiz(r,z))/f]
    def shoot(r0,eta):
        a=np.arctan(dS(r0)); c=0.5-eta; sg=np.sqrt(1-c*c)
        nb=np.array([np.cos(a),np.sin(a)]); n=np.array([-np.sin(a),np.cos(a)]); d=c*nb+sg*n
        ev=lambda s,y:y[1]-hT(y[0]); ev.terminal=True; ev.direction=1
        gap=hT(r0)-hS(r0)
        sol=solve_ivp(rhs,[0,20*gap+1e-9],[r0,hS(r0),np.arctan2(d[1],d[0])],events=ev,method='DOP853',rtol=1e-12,atol=1e-15,dense_output=True)
        sT=sol.t[-1]; r,z,p=sol.y[:,-1]; b=np.arctan(dT(r))
        return np.cos(p-b)-0.5,sol,sT,r
    def fam(eta):
        f=lambda r0:shoot(r0,eta)[0]
        # bracket the first sign change
        rs=np.geomspace(rmin,rmax,400); v=[f(rs[0])]
        for i in range(1,len(rs)):
            v.append(f(rs[i]))
            if v[-1]*v[-2]<0: return brentq(f,rs[i-1],rs[i],xtol=1e-14)
        return None
    def data(eta,r0):
        _,sol,sT,r1=shoot(r0,eta)
        gl=np.polynomial.legendre.leggauss(40); x=sT/2*(gl[0]+1); Y=sol.sol(x); r,z,p=Y
        f=phi(r,z); W=np.sum(gl[1]*2*np.pi*r*f**4)*sT/2
        k2=(-np.sin(p)/r+2*(-np.sin(p)*phir(r,z)+np.cos(p)*phiz(r,z))/f)/f**2     # rotational principal curvature in g
        A2=np.sum(gl[1]*2*np.pi*r*f**4*(R(r,z)+2*k2**2))*sT/2
        s=quad(lambda q:2*np.pi*q*phi(q,hS(q))**4*np.sqrt(1+dS(q)**2),0,r0,epsabs=1e-15,epsrel=1e-13)[0]
        t=quad(lambda q:2*np.pi*q*phi(q,hT(q))**4*np.sqrt(1+dT(q)**2),0,r1,epsabs=1e-15,epsrel=1e-13)[0]
        lS=2*np.pi*r0*phi(r0,hS(r0))**2; lT=2*np.pi*r1*phi(r1,hT(r1))**2; sg=np.sqrt(1-(0.5-eta)**2)
        Q=-0.5*A2+lS*HS(r0)/sg-lT*HT(r1)/np.sqrt(0.75)
        return W,s,t,lS/sg,Q
    print(label); ok=True
    for eta in etas:
        h=eta*2e-3; ev=[]
        for e in (eta-h,eta,eta+h):
            r0=fam(e); ev.append((e,)+data(e,r0))
        G=[-(W-0.5*t+(0.5-e)*s) for e,W,s,t,x,Q in ev]
        s=ev[1][2]; x=ev[1][4]; Q=ev[1][5]; ds=(ev[2][2]-ev[0][2])/(2*h); dG=(G[2]-G[0])/(2*h)
        good=abs(dG-s)<1e-4*s and ds>=x*x/Q*(1-1e-3); ok&=good
        print(f'  eta={eta:.4f} s={s:.3e} |W|/s={ev[1][1]/s:.4f} (<=2eta={2*eta:.4f}) t/s={ev[1][3]/s:.5f} G\'/s={dG/s:.5f} Q/x={Q/x:.3f}  s\'/(x^2/Q)={ds*Q/x/x:.4f}  s\'/x={ds/x:.3f} d(sqrt s)={ds/2/np.sqrt(s):.3f} {"ok" if good else "CHECK"}')
    return ok
one=lambda r,z:1.0+0*r; zero=lambda r,z:0.0*r
okA=run(one,zero,zero,zero,(lambda r:np.sqrt(1-r*r)-1,lambda r:-r/np.sqrt(1-r*r)),(lambda r:0*r,lambda r:0*r),[0.001,0.005,0.02,0.05,0.1,0.15],
   'A: flat, S unit sphere, T tangent plane',lambda r:2.0,lambda r:0.0,1e-4,0.95)
# B: phi = 1+0.3 exp(-(r^2+(z-0.1)^2)/0.4) : R = -8 phi^{-5} Lap phi changes sign
A_,w=0.3,0.4
g=lambda r,z:A_*np.exp(-(r*r+(z-0.1)**2)/w)
phi=lambda r,z:1+g(r,z); phir=lambda r,z:-2*r/w*g(r,z); phiz=lambda r,z:-2*(z-0.1)/w*g(r,z)
lap=lambda r,z:g(r,z)*(4*(r*r+(z-0.1)**2)/w**2-6/w)
Rf=lambda r,z:-8*lap(r,z)/phi(r,z)**5
kS,kT=0.9,0.25
def Hgr(k):   # surface z=-k r^2 : mean curvature w.r.t. upward normal in phi^4 delta
    def H(r):
        z=-k*r*r; q=1+4*k*k*r*r; He=2*k/q**1.5+2*k/np.sqrt(q)     # Euclidean H w.r.t. the upward normal (sphere-like: positive)
        dn=(2*k*r*phir(r,z)+phiz(r,z))/np.sqrt(q)
        return (He+4*dn/phi(r,z))/phi(r,z)**2
    return H
okB=run(phi,phir,phiz,Rf,(lambda r:-kS*r*r,lambda r:-2*kS*r),(lambda r:-kT*r*r,lambda r:-2*kT*r),[0.002,0.01,0.05,0.1],
   'B: conformal metric with R of both signs, S and T tangent at q',Hgr(kS),Hgr(kT),1e-4,0.9)
print('ALL OK' if okA and okB else 'SOMETHING TO CHECK')
