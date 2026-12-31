"""Finite-gap value of the coefficient Lambda_2 of Section 8 for two unit discs at distance d (no bump): Lambda_2 = d^(2al-1) (u_1(contact point of curve 2) - u_1(contact point of curve 1)),
limit (th1+th2) a (kappa_0=1). By quadrature on the circles (graded panels), no time stepping. Expected: difference ~ C d^(2al). A difference D shifts the unstable wave by the phase k_* D tau."""
import numpy as np
from scipy.special import gamma
gl,gw=np.polynomial.legendre.leggauss(24)
def u1(px,py,cy,sgn,al):
    """x-component of oint K(p-z) dz over the unit circle with centre (0,cy), counterclockwise; graded at the point of the circle nearest to p (angle s=0 at top (sgn=-1) or bottom (sgn=+1))"""
    e=np.pi*3.**-np.arange(0,34); e=np.concatenate((-e,[0.],e[::-1])); a,b=e[:-1,None],e[1:,None]; s=((a+b)/2+(b-a)/2*gl).ravel(); w=((b-a)/2*gw).ravel()
    x=-np.sin(s) if sgn<0 else np.sin(s); dy=2*np.sin(s/2)**2; y=(cy+1-dy) if sgn<0 else (cy-1+dy); dx=(-np.cos(s) if sgn<0 else np.cos(s))
    return np.sum(w*((px-x)**2+(py-y)**2)**(-al)*dx)
for al in (.05,.1,1/6):
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    for th in ((1.,1.),(1.,2.)):
        lim=(th[0]+th[1])*a; out=[]
        for d in (1e-2,1e-3,1e-4,1e-5,1e-6,1e-8,1e-10):
            U=[sum(th[k]*u1(0.,p,(-1.,1.+d)[k],(-1,1)[k],al) for k in (0,1)) for p in (0.,d)]     # lower disc centre (0,-1), top at 0; upper disc centre (0,1+d), bottom at d
            out.append((d,d**(2*al-1)*(U[1]-U[0])-lim))
        print(f'alpha={al:.4f} theta={th} limit={lim:.4f}  difference:',' '.join(f'{d:.0e}:{x:+.4f}' for d,x in out),' exponent(1e-4..1e-6)=%.3f (2 alpha=%.3f)'%(np.log(out[2][1]/out[4][1])/np.log(100),2*al))
