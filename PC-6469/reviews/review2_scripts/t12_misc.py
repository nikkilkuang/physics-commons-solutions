"""T12: rank-4 counterexample (11,5,5); folded radial string with Omega=(1,1): force imbalance ~1/ln; (3.4) on the author's ring data not needed; slope of J_min"""
import numpy as np
from mykerr import *; from fastmax import smax
s,ph=sstar(1.,5.,5.); print('S*(11,5,5)=%.4f phase %s ; phase-agnostic max %.4f'%(s,ph,smax(1.,5.,5.,n=61)[0]))
# min delta of Kerr-AdS5 holes with J2=5 (any J1, T>=0)
rng=np.random.default_rng(0); L=np.linspace(-3,8,1201)[:,None]; J1=np.concatenate([[0],10**np.linspace(-6,3,400)])[None,:]; S,J=np.broadcast_arrays(np.exp(L),J1); h=hole(*hole_SJ(S,J,np.full(S.shape,5.))); d=np.where(h['T']>=0,h['d'],np.inf); i=np.unravel_index(np.argmin(d),d.shape); print('min E-|J1|-|J2| over holes with J2=5: %.4f at J1=%.3g T=%.2e'%(d[i],J[i],h['T'][i]))
for r0 in (1,10,100,1e4): print('folded radial string |z|<=%g, Omega=(1,1): dlnF/dln lambda = %.3f'%(r0,r0/(np.sqrt(1+r0*r0)*np.arcsinh(r0))))
