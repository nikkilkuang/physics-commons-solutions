"""Checks of the dual function of Section 8, Step A (kappa0=1):
 (1) (8.4): int phi'' psi_2(.,0) dX (quadrature in X) against (1/pi) int xi^2 |phi^|^2 chi_B cosh(xi s tau1) d xi;
 (2) (8.2): d_tau psi_k (difference quotient in tau) against sigma_k theta_k sum_i K_ik*psi_i' - lambda_k psi_k' with the convolution done by quadrature in PHYSICAL space;
 (3) sum_i int W_i psi_i dX is constant in tau when W solves the linear strip system from W(0)=(0,phi'');  (4) norm of Psi_2 equals c_2 and does not depend on tau1."""
import numpy as np
from scipy.special import gamma, kv
from scipy.optimize import brentq
gl,gw=np.polynomial.legendre.leggauss(20)
def nodes(e):
    a=e[:-1,None]; b=e[1:,None]; return ((a+b)/2+(b-a)/2*gl).ravel(), ((b-a)/2*gw).ravel()
for al,th in ((1/6,(1.,2.)),(.1,(1.,1.)),(.05,(2.,1.))):
    nu=.5-al; p=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); q=lambda x: p(x)*2**(1-nu)/gamma(nu)*x**nu*kv(nu,x); a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    ks=brentq(lambda x:p(x)-a,1e-8,1e3); s2=lambda x: th[0]*th[1]*q(x)**2-.25*(th[0]+th[1])**2*(p(x)-a)**2
    eta=.4*ks
    while True:                                         # largest band of the form (1-+c) k* with rho1<=5/4 rho0
        g=np.linspace(ks-eta,ks+eta,2001); v=s2(g)
        if v.min()>0 and (g*np.sqrt(np.abs(v))).max()<=1.25*(g*np.sqrt(np.abs(v))).min(): break
        eta*=.98
    xi,xw=nodes(np.linspace(ks-eta,ks+eta,41)); chi=np.exp(1-1/(1-((xi-ks)/eta)**2)); s=np.sqrt(s2(xi)); rho=xi*s
    P,Q=p(xi),q(xi); A=np.array([[th[0]*P,-th[1]*Q],[th[0]*Q,-th[1]*P+(th[0]+th[1])*a]]); m0=.5*(A[0,0]+A[1,1]); n0=A[0,0]-m0
    ph=np.polynomial.Polynomial([1,0,-1])**8*np.polynomial.Polynomial([1,.6]); ph2=ph.deriv(2); Y,wY=nodes(np.linspace(-1,1,13))
    phh=np.exp(-1j*np.outer(xi,Y))@(wY*ph(Y)); tau1=6.0
    Ex=lambda B,t: np.exp(1j*xi*m0*t)*np.array([[np.cosh(rho*t)+1j*np.sinh(rho*t)/s*B[0][0],1j*np.sinh(rho*t)/s*B[0][1]],[1j*np.sinh(rho*t)/s*B[1][0],np.cosh(rho*t)+1j*np.sinh(rho*t)/s*B[1][1]]])  # exp(i xi (m0+B) t), B^2=-s^2
    N=np.array([[n0,-th[1]*Q],[th[0]*Q,-n0]]); NT=N.transpose(1,0,2)
    Psm=np.array([0*xi,-chi*np.conj(phh)*np.exp(1j*xi*m0*tau1)]); Psp=np.conj(Psm)                               # Psi^(-xi), Psi^(xi), xi>0
    ph_psi=lambda t: np.einsum('ikx,kx->ix',Ex(NT,tau1-t),Psp)                                                    # psi^(xi,t), xi>0
    ev=lambda X,h,m=0: (np.exp(1j*np.outer(X,xi))@(xw*h*(1j*xi)**m)).real/np.pi
    lhs=np.sum(wY*ph2(Y)*ev(Y,ph_psi(0.)[1])); rhs=np.sum(xw*xi**2*np.abs(phh)**2*chi*np.cosh(rho*tau1))/np.pi
    c2=np.sqrt(np.sum(xw*np.abs(phh)**2*chi**2)/np.pi)
    XL=np.linspace(-1500,1500,120001); n2=np.sqrt(np.sum(ev(XL[::8],Psp[1])**2)*(XL[8]-XL[0]))
    t=2.; h=1e-3; dt=(ph_psi(t+h)-ph_psi(t-h))/(2*h); X0=np.array([-3.,0.,1.7,8.]); L=2500.
    gr=np.concatenate((3.**-np.arange(0,26),np.arange(2,L,2.))); z,wz=nodes(np.sort(np.concatenate((gr,[0.])))); err=[]
    for k in (0,1):
        sg=(-1,1)[k]; lam=(0,(th[0]+th[1])*a)[k]; r=-lam*ev(X0,ph_psi(t)[k],1)
        for i in (0,1):
            Kz=(z*z+(0. if i==k else 1.))**(-al); r+=sg*th[k]*np.array([np.sum(wz*Kz*(ev(x-z,ph_psi(t)[i],1)+ev(x+z,ph_psi(t)[i],1))) for x in X0])
        l=ev(X0,dt[k]); err.append(np.max(np.abs(l-r))/np.max(np.abs(l)))
    W0=np.array([0*xi,-xi**2*phh]); W=lambda t: np.einsum('ikx,kx->ix',np.conj(Ex(np.conj(N),t)),W0)              # exp(-i xi A t) W0
    pr=[2*np.real(np.sum(xw*np.sum(W(t)*np.conj(ph_psi(t)),axis=0)))/(2*np.pi) for t in (0.,1.5,3.,6.)]
    print(f'alpha={al:.4f} theta={th} k*={ks:.3f} eta={eta:.3f} rho0={rho.min():.4f} rho1={rho.max():.4f} | (1) {lhs:.10f} {rhs:.10f} | (2) rel. error {err[0]:.1e} {err[1]:.1e} | (3) spread {(max(pr)-min(pr))/abs(pr[0]):.1e} value {pr[0]:.10f} | (4) {n2:.8f} {c2:.8f}',flush=True)
