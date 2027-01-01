"""tau_alpha(T) without elasticity (off-site coupling 0) by one-dimensional quadrature, against the squares of Fig. 1(b) of arXiv:2209.08861 (solution.md, 1.3)"""
import numpy as np
from scipy.optimize import brentq
ref={0.3:6.046,0.2:34.46,0.15:190.9,0.13:550.6,0.10:5616,0.09:1.738e4,0.08:6.972e4,0.07:4.175e5}
def tau(T,a=1.5,zmax=60,trunc=None):
    # stationary density P(s) ~ y(s)/r(s) with s = (1-z), z~Exp(1) (sign irrelevant); time-average persistence = int P e^{-r t}
    z=np.concatenate([np.linspace(0,2,400001)[1:]-2.5e-6,2+np.linspace(0,20,20001)[1:]]); w=np.concatenate([np.full(400000,5e-6),np.full(20000,1e-3)])*np.exp(-z)
    x=np.clip(1-np.abs(1-z),0,None); r=np.exp(-x**a/T)
    if trunc=='nounstable': w=w*(z<2)
    P=w/r; P/=P.sum(); f=lambda lt:(P*np.exp(-r*np.exp(lt))).sum()-0.5
    return np.exp(brentq(f,-5,40))
for T in ref: print('T=%.2f tau=%.4g ref=%.4g ratio=%.4f'%(T,tau(T),ref[T],tau(T)/ref[T]))
