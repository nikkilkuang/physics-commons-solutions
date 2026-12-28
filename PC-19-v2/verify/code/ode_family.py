"""Independent check of the 3D solver: SO(3)-symmetric, reflection-symmetric closed solutions of the auxiliary family
 Ric = beta dphi^2 + V ghat, Lap phi = V'/(2 beta), V=2(3e^{-4phi}-2e^{-6phi}), beta=24/M, by ODE shooting.  For given phi_tip solve for M.
usage: ode_family.py phi1 phi2 ...   (negative numbers)"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
V=lambda p:2*(3*np.exp(-4*p)-2*np.exp(-6*p)); dV=lambda p:2*(-12*np.exp(-4*p)+12*np.exp(-6*p))
def shoot(p0,M):
    be=24.0/M; t0=1e-4
    p2=dV(p0)/(2*be)/6; a3=-V(p0)/12     # phi''(0)=dV/(6 beta); Ric=V at the pole, a=t-(K/6)t^3 with K=V/2
    def f(t,y):
        a,ap,p,pp=y; ps=dV(p)/(2*be)-2*ap/a*pp; a2=-(be*pp*pp+V(p))*a/2; return [ap,a2,pp,ps]
    ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1
    s=solve_ivp(f,(t0,20),[t0+a3*t0**3,1+3*a3*t0**2,p0+p2*t0**2,2*p2*t0],events=ev,rtol=1e-11,atol=1e-13,method='DOP853')
    a,ap,p,pp=s.y[:,-1]
    con=1/a**2-ap**2/a**2-(be*pp*pp*(-1)+V(p))/2      # hamiltonian constraint: (1-a'^2)/a^2 = (V - beta phi'^2)/2 (error check)
    return pp,p,con
def Mof(p0,lo,hi,n=60):
    Ms=np.linspace(lo,hi,n); v=[shoot(p0,M)[0] for M in Ms]
    return [brentq(lambda M:shoot(p0,M)[0],Ms[i],Ms[i+1],xtol=1e-12) for i in range(n-1) if v[i]*v[i+1]<0]
if __name__=='__main__':
    for x in sys.argv[1:]:
        r=Mof(float(x),2.0,9.0); print('phi_tip',x,'M',['%.7f'%q for q in r],'phi_eq',['%.6f'%shoot(float(x),q)[1] for q in r],'constraint',['%.1e'%shoot(float(x),q)[2] for q in r],flush=True)
