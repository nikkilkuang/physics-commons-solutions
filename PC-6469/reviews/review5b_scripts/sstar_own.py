"""Referee's own S*_K(E,J1,J2): best entropy of 'Kerr-AdS5 hole + gas with E_gas>=|J1g|+|J2g|'.  No import from the reviewed code.
G=1, l=1.  Hole: r,a,b with the standard thermodynamics (Gibbons-Perry-Pope energy)."""
import numpy as np
from scipy.optimize import brentq, minimize
pi=np.pi
def hole(r,a,b):
    Xa,Xb=(1-a)*(1+a),(1-b)*(1+b); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    T=(r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))-1/r)/(2*pi); return E,J1,J2,S,T,a*(1+r*r)/(r*r+a*a),b*(1+r*r)/(r*r+b*b)
def dl(r,ea,eb):
    """E-J1-J2 with a=1-ea,b=1-eb; own algebra: (2Xa+2Xb-XaXb-2aXb-2bXa)=ea*eb*(3+a+b-ab) ... used in the form below"""
    a,b=1-ea,1-eb; Xa,Xb=ea*(1+a),eb*(1+b); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    # 2Xa-2bXa=2Xa*eb, 2Xb-2aXb=2Xb*ea
    return pi*m*(2*Xa*eb+2*Xb*ea-Xa*Xb)/(4*Xa**2*Xb**2)
lg=lambda z:1/(1+np.exp(-z))          # a=lg(z), 1-a=lg(-z)
def sstar(d,J1,J2):
    """d=E-|J1|-|J2|; returns S*, phase (2: both Omega=1 with gas, 1: Omega1=1 with gas, 0: bare hole), hole parameters"""
    J1,J2=abs(J1),abs(J2); J1,J2=max(J1,J2),min(J1,J2); Z=34.
    # phase 2:  r^2=a=b
    f=lambda z:np.log(dl(np.sqrt(lg(z)),lg(-z),lg(-z))/d); z=brentq(f,-60,Z,xtol=1e-14,rtol=8.9e-16); a=lg(z); ea=lg(-z); Jh=pi*a*a/(4*ea**3)
    if J2>=Jh: return pi**2*a**1.5/(2*ea**2),2,(np.sqrt(a),a,a)
    # phase 1: r^2=a, J2h=J2
    def bof(za):
        if J2==0: return -np.inf
        a,ea=lg(za),lg(-za); Xa=ea*(1+a); r=np.sqrt(a)
        g=lambda zb:np.log(pi*lg(zb)*((r*r+a*a)*(r*r+lg(zb)**2)*(1+r*r)/(2*r*r))/(2*Xa*(lg(-zb)*(1+lg(zb)))**2)/J2); return brentq(g,-80,Z,xtol=1e-14,rtol=8.9e-16)
    def F(za): zb=bof(za); eb=1.0 if zb==-np.inf else lg(-zb); return np.log(dl(np.sqrt(lg(za)),lg(-za),eb)/d)
    za=brentq(F,-60,Z,xtol=1e-14,rtol=8.9e-16); zb=bof(za); a=lg(za); b=0. if zb==-np.inf else lg(zb); ea=lg(-za); eb=1. if zb==-np.inf else lg(-zb)
    m=(a+a*a)*(a+b*b)*(1+a)/(2*a); Jh=pi*a*m/(2*(ea*(1+a))**2*eb*(1+b))
    if J1>=Jh: return pi**2*(a+a*a)*(a+b*b)/(2*np.sqrt(a)*ea*(1+a)*eb*(1+b)),1,(np.sqrt(a),a,b)
    return np.nan,0,None
def brute(E,J1,J2,n=30,seed=0):
    """direct maximisation of log S over (r,a,b) with E_h+|J1-J1h|+|J2-J2h|<=E, no use of the phase structure (SLSQP, random starts)"""
    rng=np.random.default_rng(seed); best=0
    def un(z): return np.exp(z[0]),lg(z[1]),lg(z[2])
    con=lambda z:(lambda h:(E-h[0]-np.sqrt((J1-h[1])**2+1e-24)-np.sqrt((J2-h[2])**2+1e-24))/E)(hole(*un(z))[:3])
    obj=lambda z:-np.log(hole(*un(z))[3])
    for k in range(n):
        z0=np.array([rng.uniform(-2,1),rng.uniform(-3,5),rng.uniform(-3,5)])
        # shrink until feasible
        for _ in range(60):
            if con(z0)>0: break
            z0=z0-np.array([.15,.15,.15])
        try: s=minimize(obj,z0,constraints=[dict(type='ineq',fun=con)],method='SLSQP',options=dict(maxiter=500,ftol=1e-14))
        except Exception: continue
        if con(s.x)>-1e-9 and np.isfinite(s.fun): best=max(best,np.exp(-s.fun))
    return best
if __name__=='__main__':
    # consistency: dl against hole, first law by finite differences, Omega<=1 holes reproduced
    rng=np.random.default_rng(1)
    for _ in range(3):
        r,a,b=rng.uniform(.3,2),rng.uniform(0,.9),rng.uniform(0,.9); E,J1,J2,S,T,O1,O2=hole(r,a,b); h=1e-6; D=np.array([[(x-y)/(2*h) for x,y in zip(hole(*(np.array([r,a,b])+h*e))[:4],hole(*(np.array([r,a,b])-h*e))[:4])] for e in np.eye(3)])
        print('first law residual',np.abs(D[:,0]-T*D[:,3]-O1*D[:,1]-O2*D[:,2]).max()/abs(D[:,0]).max(),' dl',dl(r,1-a,1-b)/(E-J1-J2)-1)
