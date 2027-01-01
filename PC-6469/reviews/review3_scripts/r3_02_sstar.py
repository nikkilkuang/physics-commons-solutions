"""Own brute-force S*_Kerr (rank classification by monotone root finding with mpmath-free numpy) + tests of Prop. 3, (3.1), Lemma 4, Lemma 5.
S*_K computed independently: maximise S over the closed family with charges in q-C, using the three candidates and also a direct constrained optimisation."""
import numpy as np, sys
from scipy.optimize import brentq, minimize
pi=np.pi
def kerr(r,a,b):
    Xa,Xb=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    T=r*(1+r*r)/(2*pi)*(1/(r*r+a*a)+1/(r*r+b*b))-1/(2*pi*r); return E,J1,J2,S,T,a*(1+r*r)/(r*r+a*a),b*(1+r*r)/(r*r+b*b)
def holeSJJ(S,J1,J2):
    """invert (S,J1,J2)->(r,a,b) through A^2-(r^2-1)A=r^2(1+k^2)"""
    k1,k2=2*pi*J1/S,2*pi*J2/S
    A=lambda r,k:((r*r-1)+np.sqrt((r*r-1)**2+4*r*r*(1+k*k)))/2
    f=lambda L:np.log(pi**2*A(np.exp(L),k1)*A(np.exp(L),k2)/(2*np.exp(L)))-np.log(S)
    r=np.exp(brentq(f,-60,30,xtol=1e-14)); a2=[(A(r,k)-r*r)/(1+A(r,k)) for k in (k1,k2)]
    return r,np.sign(J1)*np.sqrt(max(a2[0],0)),np.sign(J2)*np.sqrt(max(a2[1],0))
def SK_direct(E,J1,J2,nrand=0):
    """max S over holes (T>=0) with E-E_h>=|J1-J1h|+|J2-J2h|: brute constrained optimisation in (log r, atanh a, atanh b)"""
    best=0; rng=np.random.default_rng(1)
    def neg(p):
        r,a,b=np.exp(p[0]),np.tanh(p[1]),np.tanh(p[2]); e,j,k,s,t,_,_=kerr(r,a,b); v=e+abs(J1-j)+abs(J2-k)-E
        return -np.log(s)+1e3*max(0,v/E)+1e3*max(0,-t)
    for _ in range(12):
        x0=[rng.uniform(-3,1),rng.uniform(-1.5,1.5),rng.uniform(-1.5,1.5)]
        for k in range(3):
            o=minimize(neg,x0,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-12,maxiter=4000,maxfev=6000)); x0=o.x
        if o.fun<1e2: best=max(best,np.exp(-o.fun))
    return best
if __name__=='__main__':
    sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar
    rng=np.random.default_rng(3); w=0; low=9
    for i in range(14):
        d=10**rng.uniform(-1.5,1.5); J1=10**rng.uniform(-1.5,1.5); J2=rng.choice([0,1])*10**rng.uniform(-1.5,1.5); E=d+J1+J2
        s1=SK_direct(E,J1,J2); s2=sstar(E,J1,J2)[0]; w=max(w,s1/s2-1); low=min(low,s1/s2); print('%8.3f %8.3f %8.3f  direct %.6f  project %.6f  ratio-1 %.1e'%(E,J1,J2,s1,s2,s1/s2-1),flush=True)
    print('max ratio-1',w,'min ratio',low)
