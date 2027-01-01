# small Kerr-AdS5 hole (b=0) at fixed kappa<2, Omega->1 (a->1, r->kappa/2): S_K/S*_K -> 4k/(4+k^2); membrane-like rings tend to the same solution (1412.5680)
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings; warnings.filterwarnings('ignore')
from gg_entropy import kerr,delta,sstar_d
from scipy.optimize import brentq
for kap in (.6,.93,1.5,1.9,1.99):
    row=[]
    for ea in (1e-1,1e-2,1e-3,1e-4,1e-6):
        a=1-ea; f=lambda r:(r*(1+r*r)*(1/(r*r+a*a)+1/(r*r)))-1/r-kap; r=brentq(f,1e-6,3)
        E,J1,J2,S,T,O1,O2=kerr(r,a,0.,ea,1.); d=delta(r,ea,1.); st=sstar_d(np.array([d]),np.array([J1]),np.array([0.]))[0]; row.append('%.4f(E=%.3g,O-1=%.1e)'%(S/st,E,(a-r*r)*ea/(r*r+a*a)))
    print('kappa=%.2f limit %.4f :'%(kap,4*kap/(4+kap**2)),' '.join(row))
