# attack on (3g)/(4g): solve the extremal ODE / extremal profile with the weakest allowed inequalities and look for a surviving state
import numpy as np
from math import *
# (4g): extremal s^+ : g(0.7)=(0.7+0.0092v)s, s^+ <= (lam+0.0092v)/lam, decay rate (1.385 v)/(1-lam^2) off I_0 (I_0 placed at the end, where 1/(1-lam^2) is largest), no decay on [lam_1,1)
def upper(v,n=400000):
    l1=1-0.01*v; m=1e-4*v*v
    lam=np.linspace(0.7,l1,n); rate=1.385*v/(1-lam**2); rate[lam>l1-m]=0
    S=np.concatenate([[0],np.cumsum((rate[1:]+rate[:-1])/2*np.diff(lam))])
    s0=(0.7+0.0092*v)/0.7
    f=np.minimum(s0*np.exp(-S),(lam+0.0092*v)/lam)
    return np.trapezoid(f,lam)+0.01*v*min(s0*exp(-S[-1]),1+0.0092*v)
for v in [1,0.5,0.2,0.1,0.03,0.01,0.001]:
    up=upper(v); lo=0.3-0.0415*v
    print("v=%g upper %.6f needed %.6f margin/v %.4f"%(v,up,lo,(lo-up)/v))
# which decay constant c (instead of 1.385) would be needed?  (robustness)
def upc(c,v):
    p=c*v/2; 
    lam=np.linspace(0.7,1-0.01*v,200001); f=(1+0.0132*v)*np.exp(0.007*v)*((1.7/0.3)*(1-lam)/(1+lam))**p
    return np.trapezoid(f,lam)+0.01*v*(1+0.0132*v)
for v in [1,0.1,0.01]:
    lo,hi=0.0,1.4
    for _ in range(50):
        mid=(lo+hi)/2
        if upc(mid,v)<0.3-0.0415*v: hi=mid
        else: lo=mid
    print("v=%g: contradiction needs rate c>=%.3f (text has 1.385)"%(v,hi))
