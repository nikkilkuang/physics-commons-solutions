# Branch description of compatible radii for 0<lambda<1, C>0: on each interval (z_{m-1},z_m) between zeros of b_1 there is exactly one s with C(s)=C.
# d_1(s) = delta(s,C,l) := (s^d-(d-1)C)/(l(s^d+C)). Potential psi (d=2: =A, d=3: H=-1/A) is algebraic in (s,C,l).
import numpy as np
from scipy.special import j0,j1,jn_zeros
from scipy.optimize import brentq, fsolve
def zeros(d,M):
    if d==2: return [0.]+list(jn_zeros(1,M))
    f=lambda s: np.sin(s)-s*np.cos(s); return [0.]+[brentq(f,np.pi*m,np.pi*(m+.5)-1e-12) for m in range(1,M+1)]
def b01(d,s): return (j0(s),j1(s)) if d==2 else (np.sin(s)/s,(np.sin(s)-s*np.cos(s))/s**2)
def sigma(d,Z,m,C,l):
    # root of  l(s b0-(d-1)b1)(s^d+C) - (s^d-(d-1)C) b1 = 0 inside (z_{m-1},z_m)
    def f(s): b0,b1=b01(d,s); return l*(s*b0-(d-1)*b1)*(s**d+C)-(s**d-(d-1)*C)*b1
    a,b=Z[m-1],Z[m]; e=1e-9
    return brentq(f,a+(e if m>1 else 1e-7),b-e,xtol=1e-14,rtol=1e-14)
def psi(d,s,C,l):
    if d==2: x=s*s; return .5*np.log(x)+(2/(x+C)-(1-l)/x)/l**2
    return 1/s-(3/(s**3+C)-2*(1-l)/s**3)/l**2
