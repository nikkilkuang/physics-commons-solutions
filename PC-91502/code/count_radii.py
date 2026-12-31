# brute force: for random lambda and random reference radius s0, find ALL s in (0,S] with (A,C)(s)=(A,C)(s0).
# vectorized: C(s)=C0 <=> g(s)=(p+1)(...)... solved on a fixed grid by sign changes + bisection. usage: d seed regime trials
import numpy as np, sys, time
from scipy.special import jv, spherical_jn
d=int(sys.argv[1]); seed=int(sys.argv[2]); regime=sys.argv[3]; T=int(sys.argv[4]); rng=np.random.default_rng(seed); S=60.; t0=time.time()
b=(lambda n,s: jv(n,s)) if d==2 else (lambda n,s: spherical_jn(n,s))
def AC(s,l):
    b0,b1=b(0,s),b(1,s); d0=-s*b1/b0; F=1/(d-2+l*d0)
    X=d*s*b1/((d-1)*b1+l*(s*b0-(d-1)*b1)); return (np.log(s)-F if d==2 else s*(F-1)), s**(d-1)*(X-s)
def g(s,l,C0):  # entire in s: [ (d-1) b1 + l (s b0-(d-1) b1) ] (s^d+C0) - d s^d b1
    b0,b1=b(0,s),b(1,s); return ((d-1)*b1+l*(s*b0-(d-1)*b1))*(s**d+C0)-d*s**d*b1
gr=np.linspace(1e-3,S,24001); B0,B1=b(0,gr),b(1,gr); cnt={}
for _ in range(T):
    l=float(np.exp(rng.uniform(np.log(0.03),0))) if regime=='small' else float(np.exp(rng.uniform(0,np.log(30))))
    s0=rng.uniform(0.05,S*0.8); A0,C0=AC(s0,l)
    if not np.isfinite(A0+C0): continue
    v=((d-1)*B1+l*(gr*B0-(d-1)*B1))*(gr**d+C0)-d*gr**d*B1
    i=np.flatnonzero(v[:-1]*v[1:]<0); a,e=gr[i].copy(),gr[i+1].copy(); fa=v[i]
    for _k in range(45):
        m=(a+e)/2; fm=g(m,l,C0); L=fa*fm>0; a=np.where(L,m,a); fa=np.where(L,fm,fa); e=np.where(L,e,m)
    r=(a+e)/2; Ar=AC(r,l)[0]; k=int(np.sum(np.abs(Ar-A0)<1e-6*(1+abs(A0)))); key=(k,'C>0' if C0>0 else 'C<0'); cnt[key]=cnt.get(key,0)+1
print('d=%d %s seed=%d'%(d,regime,seed),{str(k):v for k,v in sorted(cnt.items())},'%.0fs'%(time.time()-t0),flush=True)
