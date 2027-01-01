"""Independent Kerr-AdS5 / Grey-Galaxy entropy (referee 2).  G=1, L=1.  Written from the formulas, no import of gg_entropy.py.
hole(r,a,b)          : charges
hole_SJ(S,J1,J2)     : hole from (S,J1,J2) by bisection in r
S_of(E,J1,J2)        : entropy of the bare hole with given charges on the T>=0 branch (nan if none)
sstar(d,J1,J2)       : S* via the three phases (scalar, brentq)          d=E-|J1|-|J2|
sstar_max(d,J1,J2)   : S* by direct maximisation over the gas charges (no phase input), scalar
"""
import numpy as np
from scipy.optimize import brentq, minimize
pi=np.pi
def hole(r,a,b,ea=None,eb=None):
    ea=1-abs(a) if ea is None else ea; eb=1-abs(b) if eb is None else eb
    X,Y=ea*(1+np.abs(a)),eb*(1+np.abs(b)); y=r*r
    m=(y+a*a)*(y+b*b)*(1+y)/(2*y)
    d=pi*m*(3+np.abs(a)+np.abs(b)-np.abs(a*b))/(4*X*Y*(1+np.abs(a))*(1+np.abs(b)))
    J1=pi*a*m/(2*X*X*Y); J2=pi*b*m/(2*X*Y*Y); S=pi**2*(y+a*a)*(y+b*b)/(2*r*X*Y)
    T=(r*(1+y)*(1/(y+a*a)+1/(y+b*b))-1/r)/(2*pi)
    return dict(d=d,J1=J1,J2=J2,S=S,T=T,O1=a*(1+y)/(y+a*a),O2=b*(1+y)/(y+b*b),E=d+np.abs(J1)+np.abs(J2),m=m)
def _a_of(r,k):                       # a/(1-a^2)=k r/(1+r^2)=c ;   1-a = ...
    c=k*r/(1+r*r); q=np.sqrt(1+4*c*c); a=2*c/(1+q); e=2/(1+2*c+q)      # 1-a = (1+q-2c)/(1+q) = 2/(1+2c+q)  [ (1+q)^2-4c^2 = 2(1+q) ]
    return a,e
def hole_SJ(S,J1,J2):
    k1,k2=2*pi*np.abs(J1)/S,2*pi*np.abs(J2)/S
    lo=np.full(np.shape(S),-60.); hi=np.full(np.shape(S),60.)
    for _ in range(75):
        mid=.5*(lo+hi); r=np.exp(mid); a,ea=_a_of(r,k1); b,eb=_a_of(r,k2)
        s=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*ea*(1+a)*eb*(1+b)); up=s>S
        hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    r=np.exp(.5*(lo+hi)); a,ea=_a_of(r,k1); b,eb=_a_of(r,k2)
    return r,a,b,ea,eb
def bare(d,J1,J2):
    """bare hole on the T>=0 branch with E-|J1|-|J2|=d. returns S (nan if none), vectorised"""
    d,J1,J2=np.broadcast_arrays(np.asarray(d,float),np.abs(np.asarray(J1,float)),np.abs(np.asarray(J2,float)))
    lo=np.full(d.shape,-60.); hi=np.full(d.shape,70.)
    for _ in range(80):
        mid=.5*(lo+hi); h=hole(*hole_SJ(np.exp(mid),J1,J2)); up=(h['T']>0)&(h['d']>d); hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    S=np.exp(.5*(lo+hi)); h=hole(*hole_SJ(S,J1,J2)); return np.where(np.abs(h['d']/d-1)<1e-6,S,np.nan)
def seed2(d):   # b=0, r^2=a
    f=lambda L:np.log(pi*(1-np.exp(L))*(4-np.exp(L))/(8*np.exp(L)))-np.log(d); L=brentq(f,-600,-1e-300) if d<1e250 else np.nan; e=np.exp(L); a=1-e if e<.999 else -np.expm1(L)
    return a,e
def SS(d):      # script-S(delta), closed quadratic
    k=8*np.asarray(d,float)/pi; q=np.sqrt((3+k)**2+4*k); a=2*k/(3+k+q); e=8/(5+k+q); return pi**2*a**1.5/(2*e),a,e
def seed4(d):   # a=b=r^2:  a(3-a)=k(1-a)^2
    k=8*np.asarray(d,float)/pi; q=np.sqrt(9+8*k); a=2*k/(3+2*k+q); e=(q-1)/(2*(1+k)); return a,e
def sstar(d,J1,J2):
    j1,j2=max(abs(J1),abs(J2)),min(abs(J1),abs(J2)); a,e=seed4(d)
    if j2>=pi*a*a/(4*e**3): return pi**2*a**1.5/(2*e*e),'r4'
    if j2==0: s,a,e=SS(d); b=0.; eb=1.; jh=pi*a*a/(4*e*e)
    else:
        def ebof(La):                                        # hole r^2=a, given a -> 1-b from J2
            e=np.exp(La); a=-np.expm1(La)
            g=lambda Lb:(lambda eb:np.log(pi*(-np.expm1(Lb))*(1+a)*(a+np.expm1(Lb)**2)/(4*e*(eb*(2-eb))**2))-np.log(j2))(np.exp(Lb))
            return np.exp(brentq(g,-200,-1e-280,xtol=1e-15,rtol=1e-14,maxiter=500))
        def f(La):
            e=np.exp(La); a=-np.expm1(La); eb=ebof(La); return np.log(hole(np.sqrt(a),a,1-eb,e,eb)['d'])-np.log(d)
        La=brentq(f,-60,-1e-13,xtol=1e-15,rtol=1e-14,maxiter=500); e=np.exp(La); a=-np.expm1(La); eb=ebof(La); h=hole(np.sqrt(a),a,1-eb,e,eb); s=h['S']; jh=h['J1']
    if j1>=jh*(1-1e-13): return s,'r2'
    return float(bare(d,j1,j2)),'BH'
def sstar_max(d,J1,J2,n=61,rounds=14):
    """max over hole charges (h1,h2) of S_bare( d_h , h1,h2 ),  d_h = d+|J1|-|h1|-|J1-h1| + (same 2); grid refinement; holes may also have |h|>|J| or opposite sign"""
    J1,J2=abs(J1),abs(J2); L1=J1+d; L2=J2+d; c1,c2=J1/2,J2/2; w1,w2=L1*1.0,L2*1.0; best=-1
    for k in range(rounds):
        h1=np.linspace(c1-w1,c1+w1,n)[:,None]; h2=np.linspace(c2-w2,c2+w2,n)[None,:]
        dh=d+J1+J2-np.abs(h1)-np.abs(h2)-np.abs(J1-h1)-np.abs(J2-h2)
        H1,H2=np.broadcast_arrays(h1,h2); s=np.full(H1.shape,-1.); ok=dh>0
        s[ok]=np.nan_to_num(bare(dh[ok],H1[ok],H2[ok]),nan=-1.)
        i=np.unravel_index(np.argmax(s),s.shape)
        if s[i]>best: best=s[i]; c1,c2=H1[i],H2[i]
        w1*=.35; w2*=.35
    return best,c1,c2
