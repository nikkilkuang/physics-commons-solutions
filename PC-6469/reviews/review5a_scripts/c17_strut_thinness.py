"""(4.1a) in terms of the excess angle: how large a strut does a THIN ring with |Omega1|<=1 need?  excess = e^{-L/2}-1 = 2 Lambda/(kappa+sqrt(kappa^2+O2^2))."""
import numpy as np
from scipy.optimize import minimize_scalar
def Lam(R,O): K2=1+(1-O*O)*R*R; f=lambda R:R*np.sqrt(1+R*R)*np.sqrt(1+(1-O*O)*R*R); h=1e-5*R; return (f(R+h)-f(R-h))/(2*h)/(2*R)
for O in (0.,.5,.9,.955,.99,1.):
    if O<1: m=minimize_scalar(lambda x:Lam(np.exp(x),O),bounds=(-4,6),method='bounded'); R,L=np.exp(m.x),m.fun
    else: R,L=np.inf,1.
    print('Omega1=%.3f: Lambda_min=%.4f at R=%.3g ; least excess angle/2pi for kappa=2.6, 5.6, 20, 100: '%(O,L,R)+', '.join('%.3f'%(L/k) for k in (2.6,5.6,20,100)))
