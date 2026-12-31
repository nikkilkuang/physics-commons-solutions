"""Referee D: Step A. Own implementation (matrix exponentials by eigen-decomposition/expm in xi, no use of the closed form in the text).
 - (8.4) with psi_2(.,0) evaluated in X-space;  (8.2) through the symbol; conservation of int W psi for W solving dW^/dtau=-i xi A W^
 - (8.3): ratio N(tau)/((1+tau1)^3 exp(rho1 (tau1-tau))) for growing tau1
 - (8.1): exp(rho1 tau1)<=C M^(5/2) for |b|>=1/M"""
import numpy as np
from scipy.special import gamma, kv
from scipy.optimize import brentq
from scipy.linalg import expm
gl,gw=np.polynomial.legendre.leggauss(16)
def comp(e):
    a=e[:-1,None]; b=e[1:,None]; return ((a+b)/2+(b-a)/2*gl).ravel(), ((b-a)/2*gw).ravel()
for al,th in ((1/6,(1.,2.)),(1/6,(-1.,-1.)),(.1,(1.,3.)),(.05,(1.,1.))):
    nu=.5-al
    p=lambda x:2*gamma(1-2*al)*np.sin(np.pi*al)*np.abs(x)**(2*al-1)
    q=lambda x:2*np.sqrt(np.pi)/gamma(al)*(np.abs(x)/2)**(al-.5)*kv(.5-al,np.abs(x))
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); ks=brentq(lambda x:p(x)-a,1e-6,1e3)
    Am=lambda x:np.array([[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]])
    s2=lambda x:th[0]*th[1]*q(x)**2-.25*(th[0]+th[1])**2*(p(x)-a)**2
    eta=.3*ks
    while True:
        g=np.linspace(ks-eta,ks+eta,3001); v=s2(g)
        if v.min()>0 and (g*np.sqrt(np.abs(v))).max()<=1.25*(g*np.sqrt(np.abs(v))).min(): break
        eta*=.97
    rho=lambda x:x*np.sqrt(s2(x)); rho0,rho1=rho(g).min(),rho(g).max()
    xi,xw=comp(np.linspace(ks-eta,ks+eta,161)); chi=np.exp(1-1/(1-((xi-ks)/eta)**2))
    # phi real, supported in (-1,1), complex-valued phi^ (not even)
    Y,wY=comp(np.linspace(-1,1,17)); phi=(1-Y**2)**7*(1+.8*Y-.5*Y**2)
    P=np.polynomial.Polynomial([1,0,-1])**7*np.polynomial.Polynomial([1,.8,-.5]); phi2=P.deriv(2)(Y)
    fh=np.array([np.sum(wY*phi*np.exp(-1j*x*Y)) for x in xi])
    m0=np.array([.5*np.trace(Am(x)) for x in xi]); c1=np.sum(xw*xi**2*abs(fh)**2*chi)/np.pi; c2=np.sqrt(np.sum(xw*abs(fh)**2*chi**2)/np.pi)
    out=[]
    for tau1 in (0.,3.,10.,30.,60.):
        Pm=np.array([0*xi,-chi*np.conj(fh)*np.exp(1j*xi*m0*tau1)])            # Psi^(-xi)
        # psi^(-xi,tau)=expm(-i xi A^T (tau1-tau)) Psi^(-xi)
        def ph(tau): return np.array([expm(-1j*x*Am(x).T*(tau1-tau))@Pm[:,j] for j,x in enumerate(xi)]).T   # at -xi
        z=ph(0.)
        ev=lambda X,h,m=0:np.array([np.sum(xw*h*(-1j*xi)**m*np.exp(-1j*xi*x)) for x in X]).real/np.pi       # from values at -xi
        lhs=np.sum(wY*phi2*ev(Y,z[1])); rhs=np.sum(xw*xi**2*abs(fh)**2*chi*np.cosh(rho(xi)*tau1))/np.pi
        # W^(xi,tau): expm(-i xi A tau)(0,-xi^2 fh): conservation of the pairing
        def pair(tau):
            Wh=np.array([expm(-1j*x*Am(x)*tau)@np.array([0,-x*x*fh[j]]) for j,x in enumerate(xi)]).T; return np.sum(xw*np.sum(Wh*ph(tau),axis=0)).real/np.pi
        pr=[pair(t) for t in (0.,tau1/3,tau1)]
        # weighted norms: L2 norms on a grid, step resolves 2 k*
        Lx=60/eta+8*tau1; X=np.arange(-Lx,Lx,np.pi/(3*(ks+eta))); dx=X[1]-X[0]; w3=(1+X*X)**1.5
        E=np.exp(-1j*np.outer(X,xi)); f=lambda h:np.sqrt(np.sum((w3*(E@(xw*h)).real/np.pi)**2)*dx)
        def NN(tau):
            y=ph(tau); s=0
            for i in (0,1):
                s+=f(y[i])+f(-1j*xi*y[i])
                for k in (0,1): s+=f(-1j*xi*(p(xi) if i==k else q(xi))*y[i])
            return s
        rat=[NN(t)/((1+tau1)**3*np.exp(rho1*(tau1-t))) for t in (0.,tau1/2,tau1)]
        out.append((tau1,lhs/rhs-1,rhs/(c1*np.cosh(rho0*tau1)),max(abs(np.array(pr)/pr[0]-1)),rat))
    print(f"alpha={al:.4f} th={th} k*={ks:.4f} eta={eta:.4f} rho0={rho0:.4f} rho1={rho1:.4f} (ratio {rho1/rho0:.3f})")
    for o in out: print("   tau1=%5.1f (8.4) rel.err %+.1e  rhs/(c1 cosh rho0 tau1)=%.4g  pairing drift %.1e  N/((1+tau1)^3 e^{rho1(tau1-tau)}) at tau=0,tau1/2,tau1: %.3g %.3g %.3g"%(o[0],o[1],o[2],o[3],*o[4]))
