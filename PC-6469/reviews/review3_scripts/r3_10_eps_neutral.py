"""Minimise the neutral thickness eps* over holes with |Omega_c1|,|Omega_c2|<=1 at the folds (Nelder-Mead on r+, a/min(r+^2,1), b/min(r+^2,1)); and value at the text's own example r+=0.1, a=b=0."""
import numpy as np
from scipy.optimize import minimize
from r3_09_folds import fam
np.seterr(all='ignore'); pi=np.pi
def eps_star(r,a,b):
    ea=1-abs(a); y0=r*r; Tc=(r*(1+y0)*(1/(y0+a*a)+1/(y0+b*b))-1/r)/(2*pi); Oc=a*(1+y0)/(y0+a*a); x=y0*(1+np.logspace(-2,6,40001)); best=9e9
    for O,M1,J1,S1,T1,lim in fam(r,a,b,ea,x):
        f=M1/abs(J1); d=np.diff(f); i=np.where((d[1:]*d[:-1]<0)&(abs(d[1:])>1e-13*abs(f[1:-1])))[0]+1
        for j in i:
            v=(M1[j]-Oc*J1[j])/(2*S1[j]*Tc)/lim[j]
            if v<best: best=v; X=(x[j]/y0,O[j])
    return (best,)+(X if best<9e9 else (0,0))
if __name__=='__main__':
    print('text example r+=0.1 a=b=0: eps*=%.4f at x/r+^2=%.3f Omega_r=%.3f'%eps_star(.1,0.,0.))
    for r in (1e-4,1e-3,.01,.03,.1,.2,.3,.5,1,2,5): print('  a=b=0 r+=%g: eps*=%.4f x/r+^2=%.3f Omega_r=%.3f'%((r,)+eps_star(r,0.,0.)))
    for s in (-1,1):
        for sb in (0,1):
            g=lambda p:eps_star(np.exp(p[0]),s*np.clip(p[1],0,1-1e-9)*min(np.exp(2*p[0]),1),sb*np.clip(p[2],0,1-1e-9)*min(np.exp(2*p[0]),1))[0]
            o=min((minimize(g,x0,method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-7,maxiter=150)) for x0 in ([-3.5,.9,.5],[-2,.5,.9])),key=lambda o:o.fun); print('  sign a %d, b used %d: min eps*=%.4f at r+=%.4f a/r+^2=%.4f b/r+^2=%.4f'%(s,sb,o.fun,np.exp(o.x[0]),o.x[1],o.x[2]))
