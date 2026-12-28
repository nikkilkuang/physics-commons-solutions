# Independent numerical test of identity (3.10) in section 3.6 on local rotationally symmetric solutions g = dt^2 + a^2 gamma, u = b with lambda = 0, mu = 1; xi = rotation field.
# Usage: python3 num_minprinciple.py  (about 20 s). All cases found have Z > 0; the identity for Z < 0 is covered by the exact check check_minprinciple.py.
# Q = u N^{1/2} Z with N = a sin(phi), Z = b b' a'/a. We need Q'(t) = 0 at phi = pi/2: choose the data (a',b') at t = 0 so that this holds.
# Q'' is computed from Taylor coefficients of the ODE solution (series arithmetic), not from the identity.
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(5); K=9
def mul(x,y): return np.convolve(x,y)[:K]
def inv(x):
    r=np.zeros(K); r[0]=1/x[0]
    for k in range(1,K): r[k]=-sum(x[j]*r[k-j] for j in range(1,k+1) if j<len(x))/x[0]
    return r
def series(a0,a1,b1):
    a=np.zeros(K); b=np.zeros(K); a[0]=a0;a[1]=a1;b[0]=1;b[1]=b1
    for k in range(2,K):
        ap=np.append(a[1:]*np.arange(1,K),0); bp=np.append(b[1:]*np.arange(1,K),0); ia,ib=inv(a),inv(b)
        app=mul(a,mul(np.eye(1,K)[0]-mul(ap,ap),mul(ia,ia)))-2*mul(mul(ap,bp),ib)      # a'' = (1-a'^2)/a - 2a'b'/b
        bpp=-mul(mul(app,b),ia)                                                       # b'' = -a'' b/a
        a[k]=app[k-2]/(k*(k-1)); b[k]=bpp[k-2]/(k*(k-1))
    return a,b
def a0_of(a1,b1):   # mu = b b'' + 2 b a'b'/a + b'^2 = 1 at t=0
    c=b1*b1-1; r=np.roots([c,4*a1*b1,-(1-a1*a1)]); r=r[np.isreal(r)].real; return r[r>0.02]
def Qser(a,b):      # Q/W0 as series: b^2 b' a' a^{-1/2}
    ap=np.append(a[1:]*np.arange(1,K),0); bp=np.append(b[1:]*np.arange(1,K),0)
    c=a/a[0]; c[0]=0; s=np.zeros(K); p=np.eye(1,K)[0]; bin_=1.
    for k in range(K): s=s+bin_*p; p=mul(p,c); bin_*=(-0.5-k)/(k+1)
    return mul(mul(mul(b,b),mul(ap,bp)),s)/np.sqrt(a[0])
cnt=neg=0; worst=0
for trial in range(4000):
    b1=rng.uniform(-.98,.98); idx=rng.integers(2)
    def f(a1):
        r=a0_of(a1,b1); 
        if len(r)<=idx: return np.nan
        return Qser(*series(r[idx],a1,b1))[1]
    xs=np.linspace(-1.8,1.8,25)+rng.uniform(-.05,.05); v=[f(x) for x in xs]
    for i in range(24):
        if np.isfinite(v[i]) and np.isfinite(v[i+1]) and v[i]*v[i+1]<0:
            try: a1=brentq(f,xs[i],xs[i+1],xtol=1e-14)
            except Exception: continue
            r=a0_of(a1,b1)
            if len(r)<=idx or abs(f(a1))>1e-8: continue
            a,b=series(r[idx],a1,b1); q=Qser(a,b); Z=b1*a1/a[0]; A=b1*b1; Y=a1*a1/a[0]**2
            lhs=(2*q[2]+(2*a1/a[0]+2*b1)*q[1]-q[0]/(2*a[0]**2))/np.sqrt(a[0])          # Lap_S2 sin^{1/2} = -1/2 at phi=pi/2
            rhs=-(8*Z**2-12*Z**3-9*Y*Z+12*Y*Z**2-.75*Y**2*Z+2*(1-A)*Y)/(Y-4*Z+4*A)
            err=abs(lhs-rhs)/(1+abs(rhs)); worst=max(worst,err); cnt+=1; neg+=Z<0
            if cnt<=12: print('Z=%9.5f A=%8.5f Y=%9.5f  lhs=%14.8f rhs=%14.8f err=%.1e'%(Z,A,Y,lhs,rhs,err))
    if cnt>400: break
print('cases',cnt,'with Z<0:',neg,'worst relative error %.1e'%worst)
