# exploration (floating point only): matched triples of balls in the static limit
import numpy as np, sys
from scipy.special import jv, spherical_jn
from scipy.optimize import fsolve
def b(d,n,s): return jv(n,s) if d==2 else spherical_jn(n,s)
def dn(d,n,s): return n-s*b(d,n+1,s)/b(d,n,s)
def mu(d,n,s,l): return n+(d-2)+l*dn(d,n,s)
def A(d,s,l):
    F=1/mu(d,0,s,l); return np.log(s)-F if d==2 else s*(F-1)
def C(d,s,l): return s**(d-1)*(d*s/mu(d,1,s,l)-s)
def pairs(d,l,S,N=60000):
    s=np.linspace(0.05,S,N); a=A(d,s,l); c=C(d,s,l)
    return s,a,c
def eqs(x,d):
    r1,r2,r3,l=x
    return [A(d,r1,l)-A(d,r2,l),A(d,r1,l)-A(d,r3,l),(C(d,r1,l)-C(d,r2,l))/r1**d,(C(d,r1,l)-C(d,r3,l))/r1**d]
def search(d,S,trials,seed):
    rng=np.random.default_rng(seed); out={}
    for _ in range(trials):
        r=np.sort(rng.uniform(0.3,S,3)); l=np.exp(rng.uniform(np.log(0.05),np.log(20)))
        try:
            x,info,ok,_=fsolve(eqs,[*r,l],args=(d,),full_output=True,xtol=1e-13)
        except Exception: continue
        if ok!=1: continue
        r1,r2,r3,l=x
        if l<=0.01 or l>100 or min(x[:3])<0.05: continue
        q=np.sort(x[:3])
        if q[1]-q[0]<1e-3 or q[2]-q[1]<1e-3 or q[2]>3*S: continue
        if np.max(np.abs(eqs(x,d)))>1e-9: continue
        out[tuple(np.round([*q,l],7))]=(C(d,q[0],l),A(d,q[0],l))
    return out
if __name__=="__main__":
    d=int(sys.argv[1]); S=float(sys.argv[2]); T=int(sys.argv[3]); seed=int(sys.argv[4])
    for k,v in sorted(search(d,S,T,seed).items(),key=lambda t:t[0][2]):
        M=-v[0]; print(d,k,'M=%.6g M/r3^d=%.4g A=%.6g'%(M,M/k[2]**d,v[1]))
