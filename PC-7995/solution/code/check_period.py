"""Radial periods (time t, M=1) of the orbits in the example shell with delta=1e-4: 2 int dr/(e^{mu0-lam0} w/<v>) between the turning points, in the field of the shell,
for L0<=L<=L_max and energies between the bottom of the well and the cut-off energy E^delta; and the same for the test-particle limit delta->0.  At the bottom of the
well the limit of small oscillations is used: 2 pi/sqrt((ln V)'' e^{2 mu0-2 lam0}), V=e^{mu0} sqrt(1+L/r^2), with derivatives from fourth-order differences."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from numpy.polynomial.legendre import leggauss
from grs_shell import Shell, sL
th,wt=leggauss(400); th=.5*np.pi*th; wt=.5*np.pi*wt
def periods(delta):
    S=Shell(delta); Ec=S.Ed if delta>1e-9 else S.E0
    h=lambda r,L:S.Ed*np.exp(-S.y(np.atleast_1d(r)))*np.sqrt(1+L/np.atleast_1d(r)**2)                      # e^{mu0} sqrt(1+L/r^2)
    def bottom(L): o=minimize_scalar(lambda r:h(r,L)[0],bounds=(sL(L)+1e-6,60.),method='bounded',options=dict(xatol=1e-11)); return o.x,o.fun
    def T(E,L,rb):
        a=brentq(lambda r:h(r,L)[0]-E,sL(L),rb,xtol=1e-14); b=brentq(lambda r:h(r,L)[0]-E,rb,1e3,xtol=1e-14); r=.5*(a+b)+.5*(b-a)*np.sin(th)
        w=np.sqrt(np.clip(E*E/h(r,L)**2*(1+L/r**2)-1-L/r**2,1e-300,None)); v=E/(S.Ed*np.exp(-S.y(r))); x=1-2*S.m0(r)/r
        return 2*np.sum(wt*.5*(b-a)*np.cos(th)*v/(w*S.Ed*np.exp(-S.y(r))*np.sqrt(x)))
    def small(L,rb,d=.05):
        g=lambda r:np.log(h(r,L)[0]); rb=brentq(lambda r:-g(r+2*d)+8*g(r+d)-8*g(r-d)+g(r-2*d),rb-.5,rb+.5,xtol=1e-12)
        k=(-g(rb+2*d)+16*g(rb+d)-30*g(rb)+16*g(rb-d)-g(rb-2*d))/(12*d*d); a=np.atleast_1d(rb); return 2*np.pi/np.sqrt(k*(S.Ed*np.exp(-S.y(a)[0]))**2*(1-2*S.m0(a)[0]/rb))
    Lm=brentq(lambda L:bottom(L)[1]-Ec,S.L0,S.L1+1.,xtol=1e-10); out=[]
    for L in S.L0+(Lm-S.L0)*np.array([0,.01,.03,.1,.2,.35,.5,.65,.8,.9,.97]):
        rb,e0=bottom(L); out.append((small(L,rb),L,e0))
        for s in (1e-3,.01,.03,.1,.2,.4,.6,.8,.9,.97,1.):
            E=e0+s*(Ec-e0)
            if E-e0>1e-6: out.append((T(E,L,rb),L,E))                                        # (rounding errors spoil T for smaller amplitudes)
    return min(out),max(out)
if __name__=='__main__':
    for d,nm in ((1e-4,'shell with delta=1e-4'),(1e-12,'limit delta->0      ')):
        a,b=periods(d); print(f"{nm}: smallest period {a[0]:.1f} at L={a[1]:.2f} E={a[2]:.4f};  largest period {b[0]:.1f} at L={b[1]:.2f} E={b[2]:.4f}")
    r=(15+np.sqrt(15*15-12*15))/2; print(f"small oscillations at the bottom of the well for L0, Schwarzschild field: 2 pi/sqrt((1-6/r)/r^3) = {2*np.pi/np.sqrt((1-6/r)/r**3):.1f}")
