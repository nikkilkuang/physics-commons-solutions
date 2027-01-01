# correction to the leading order at equal eps: AdS data (M=10, kappa=5 figures) against the exact flat ring
import numpy as np
from scipy.optimize import brentq
def flatA(e): nu=brentq(lambda v:v/(1+v)**3-e,0,.5); return np.sqrt((1+nu)**3*(1-nu))-1
for e,R,c in ((.124,1.913,.235),(.146,1.827,.241)): print('M=10  eps=%.3f R=%.2f: correction %.3f, flat %.3f, quotient %.2f'%(e,R,c,flatA(e),c/flatA(e)))
def flatPhi(e): nu=e/np.sqrt(1+e*e); return 1-(1-nu)*np.sqrt(1+e*e)
for e,R,c in ((.0950,.9074,.1093),(.1440,.5271,.1428),(.1917,.3830,.1799),(.2986,.2403,.2555)): print('k=5   eps=%.3f R=%.2f: correction %.3f, flat %.3f, quotient %.2f'%(e,R,c,flatPhi(e),c/flatPhi(e)))
