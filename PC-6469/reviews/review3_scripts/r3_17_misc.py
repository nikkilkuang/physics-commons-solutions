"""(i) smallest E-|J1|-|J2| of a hole with J2=5 (remark 5.2); (ii) size of one calculable O(r0^2) term that the exchange formula of 5.1 drops (response of M_r,J_r to the change of the hole), relative to the kept 2 S_r;"""
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from r3_09_folds import fam
from r3_02_sstar import kerr, holeSJJ
pi=np.pi
best=9
for J1 in np.concatenate([[0],np.logspace(-3,2,60)]):
    def d(L):
        r,a,b=holeSJJ(np.exp(L),J1,5.); e,j,k,s,t,_,_=kerr(r,a,b); return e-abs(j)-abs(k) if t>=0 else 1e3
    g=[d(L) for L in np.linspace(-6,9,400)]; best=min(best,min(g))
print('(i) min E-|J1|-|J2| over holes with J2=5: %.4f'%best)
def vals(r,x): O,M,J,S,T,lim=[v[0] for v in fam(r,0.,0.,1.,np.array([x]))[1]]; return O,M,J,S,lim
for r in (.03,.1,.2):
    xs=r*r*(1+np.logspace(-1,2,20001)); f=fam(r,0.,0.,1.,xs)[1]; q=f[1]/abs(f[2]); i=np.where(np.diff(np.sign(np.diff(q)))!=0)[0]; i=i[np.isfinite(q[i])][0]+1; x=xs[i]; O,M,J,S,lim=vals(r,x); h=1e-5*r
    dM=(vals(r+h,x)[1]-vals(r-h,x)[1])/(2*h); dE=.75*pi*(r+2*r**3); Tc=(1+2*r*r)/(2*pi*r)
    print('(ii) r+=%.2f fold x/r+^2=%.3f: eps*=%.3f; dropped response term/(2S_r) = %.2f'%(r,x/r/r,M/(2*S*Tc)/lim,-(M*dM/dE)/Tc/(2*S)))
# (iii) removed: the first estimate missed a factor (1+R^2)^(1/4) and the relative velocity of the rings; see r3_22_rings_dilation.py
