# Is "the deviations come from the rotation of the pair" a correct explanation of item 10?
# Model: linear strip with the drift of curve 2 changed by eps(tau) = finite-gap error of Lambda_2 (0.0205*(d/1e-4)^(1/3), num/out_lambda_finite_gap.txt)
#        + d^(2 al) * beta'(t)   (in a frame turning with angular velocity beta' the upper curve, at height d, gets the extra relative drift beta' d).
# beta(t) is taken from the stored outputs (tangent angle). Compare 1-P/P_lin with the measured tangent-frame values.
import numpy as np
from scipy.special import gamma, kv
from scipy.optimize import brentq
al=1/6; t1=t2=1.; tau1=8.
nu=.5-al; pf=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); qf=lambda x: pf(x)*2**(1-nu)/gamma(nu)*x**nu*kv(nu,x); a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
ks=brentq(lambda x:pf(x)-a,1e-8,1e3); s2=lambda x: t1*t2*qf(x)**2-.25*(t1+t2)**2*(pf(x)-a)**2
eta=.4*ks
while True:
    g=np.linspace(ks-eta,ks+eta,2001); v=s2(g)
    if v.min()>0 and (g*np.sqrt(abs(v))).max()<=1.25*(g*np.sqrt(abs(v))).min(): break
    eta*=.98
gl,gw=np.polynomial.legendre.leggauss(20); e=np.linspace(ks-eta,ks+eta,41); xq=((e[1:]+e[:-1])[:,None]/2+(e[1:]-e[:-1])[:,None]/2*gl).ravel(); xw=((e[1:]-e[:-1])[:,None]/2*gw).ravel()
chi=np.exp(1-1/(1-((xq-ks)/eta)**2))
Xg=np.linspace(-6,6,2**14,endpoint=False)
def phi_un(X):
    Y=np.zeros_like(X); m=np.abs(X)<6; Y[m]=np.exp(1-1/(1-(X[m]/6)**2))*np.cos(.9*X[m]); return Y
kg=2*np.pi*np.fft.fftfreq(Xg.size,Xg[1]-Xg[0]); h=Xg[1]-Xg[0]
c=1/np.sqrt(np.sum(np.fft.ifft(-kg**2*np.fft.fft(phi_un(Xg))).real**2)*h); ph=c*phi_un(Xg)
phh=np.exp(-1j*np.outer(xq,Xg))@ph*h
P,Q=pf(xq),qf(xq); A=np.array([[t1*P,-t2*Q],[t1*Q,-t2*P+(t1+t2)*a]]).transpose(2,0,1).astype(complex)
m0=.5*(A[:,0,0]+A[:,1,1]).real
from scipy.linalg import expm
Psm=-chi*np.conj(phh)*np.exp(1j*xq*m0*tau1)            # Psi_2^(-xi)
def psi_minus(tau):                                     # psi^(-xi,tau)=exp(-i xi A^T (tau1-tau)) (0,Psi_2^(-xi))
    return np.array([expm(-1j*x*M.T*(tau1-tau))@np.array([0,q]) for x,M,q in zip(xq,A,Psm)])
W0=np.stack([0*xq,-xq**2*phh],1).astype(complex)
def pairing(eps_of_tau,taus,n=80):
    W=W0.copy(); out={}; tau=0.
    grid=np.linspace(0,tau1,n+1); st=grid[1]
    for i,t in enumerate(grid):
        for tt in taus:
            if abs(t-tt)<1e-9: out[tt]=np.sum(xw*np.sum(W*psi_minus(t),1)).real/np.pi
        if i<n:
            E=np.zeros((2,2)); E[1,1]=eps_of_tau(t+st/2); W=np.array([expm(-1j*x*(M+E)*st)@w for x,M,w in zip(xq,A,W)])
    return out
taus=(0.,2.,4.,6.,8.)
p0=pairing(lambda t:0.,taus); print('P_lin (b=1):',p0[0.],'  stored 1.307871 (times b=.1); constant in tau:',max(p0.values())-min(p0.values()))
ang={1e-4:[0,.2451,.4743,.6788,.8565],1e-5:[0,.1148,.2278,.3377,.4432],1e-6:[0,.0534,.1066,.1595,.2119]}
meas={1e-4:[.0608,.2810,.7175,1.1377],1e-5:[.0122,.0528,.1424,.3098],1e-6:[.0026,.0103,.0254,.0536]}
from numpy.polynomial import polynomial as pl
for d in ang:
    co=np.polyfit([0,2,4,6,8],ang[d],4); db=np.polyder(co)             # d beta/d tau = d^(2al) beta'(t)
    fg=.0205*(d/1e-4)**(1/3)
    for nm,ep in (('rotation only',lambda t:np.polyval(db,t)),('finite gap only',lambda t:fg),('rotation+finite gap',lambda t:np.polyval(db,t)+fg)):
        r=pairing(ep,taus); print(f'd={d:g} {nm:20s} 1-P/P_lin:',[round(1-r[t]/p0[0.],4) for t in taus[1:]],'  measured (tangent):',meas[d] if nm.startswith('rotation+') else '')
