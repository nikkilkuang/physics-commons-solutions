"""End-to-end test of Step 6 / (3.17): alpha=1/6, theta=(1,1.5), kappa0=1. phi = C^inf bump on (-1,1) (peak normalised to 1), b=1.
(i) exact solution of the limit equation by FFT vs. the lower bound b^2 c_phi cosh^2(sigma0 tau);
(ii) nonlinear contour dynamics (class Strip of num/strip_cd.py, periodic, gap 1) from F1=0, F2=1+b sqrt(delta) phi,  W=delta^(-1/2)F''."""
import sys; sys.path.insert(0,'num')
import numpy as np, time
from strip_cd import Strip
from scipy.special import gamma,kv
from scipy.optimize import brentq
al=1/6; th=(1.0,1.5); b=1.0
p=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*np.abs(x)**(2*al-1)
nu=.5-al
q=lambda x: p(x)*2**(1-nu)/gamma(nu)*np.abs(x)**nu*kv(nu,np.abs(x))
a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
s2=lambda x: th[0]*th[1]*q(x)**2-.25*(th[0]+th[1])**2*(p(x)-a)**2
L=80.; N=1024; S=Strip(N,L,al,*th); X=S.x-L/2; k=S.k
phi=np.where(np.abs(X)<1,np.exp(1-1/np.maximum(1e-300,1-np.minimum(X**2,1-1e-12))),0.)
phi=np.real(phi); ph_hat=lambda xi: np.sum(phi*np.exp(-1j*xi*X))*L/N
ks=brentq(lambda x:p(x)-a,1e-6,50); eta=0.25; B=np.linspace(ks-eta,ks+eta,401); assert s2(B).min()>0
sig0=(B*np.sqrt(s2(B))).min(); c_phi=np.trapezoid(B**4*np.array([abs(ph_hat(x))**2 for x in B]),B)/(2*np.pi)
norm0=np.sqrt(np.sum(np.fft.ifft(-(k**2)*np.fft.fft(phi)).real**2)*L/N)
M=1.2*norm0; tau1=np.arccosh(np.sqrt(5*M*M/(b*b*c_phi)))/sig0
print(f"k*={ks:.4f}, B=[{B[0]:.3f},{B[-1]:.3f}], sigma0={sig0:.4f}, c_phi={c_phi:.4e}, |b phi''|_L2={norm0:.4f}, M:={M:.4f}, tau1 from (3.17)={tau1:.3f}")
# exact linear solution on the periodic grid (k=0 mode of W is zero)
def lin(tau):
    W0=-(k**2)*np.fft.fft(phi)*b; out=np.zeros((2,N),complex)
    for m in range(1,N):
        x=k[m]; A=np.array([[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]])
        w,V=np.linalg.eig(-1j*x*A*tau); out[:,m]=V@(np.exp(w)*np.linalg.solve(V,np.array([0,W0[m]])))
    f=np.fft.ifft(out,axis=1).real; return f
for t in (0,.25*tau1,.5*tau1,.75*tau1,tau1):
    W=lin(t); n2=np.sum(W[1]**2)*L/N; print(f"  tau={t:7.3f}: |W2|^2 linear={n2:.5e}  lower bound b^2 c_phi cosh^2={b*b*c_phi*np.cosh(sig0*t)**2:.5e}   (4M^2={4*M*M:.3e})")
t0=time.time()
for dl in (1e-6,1e-8):
    f=np.array([np.zeros(N),1+b*np.sqrt(dl)*phi]); 
    # frame: subtract nothing (norms are translation invariant); integrate F_t = rhs; damp only round-off by 2/3 filter
    filt=np.abs(k)<(2/3)*np.abs(k).max(); F=lambda g: np.fft.ifft(np.fft.fft(S.rhs(g),axis=1)*filt,axis=1).real
    nst=int(np.ceil(tau1/0.15)); h=tau1/nst
    for n in range(nst):
        k1=F(f);k2=F(f+h/2*k1);k3=F(f+h/2*k2);k4=F(f+h*k3); f=f+h/6*(k1+2*k2+2*k3+k4)
        if time.time()-t0>85: print("time cap"); break
    W2=np.fft.ifft(-(k**2)*np.fft.fft(f[1]-1)).real/np.sqrt(dl); print(f"  nonlinear, delta={dl:.0e}: |W2(tau1)|^2={np.sum(W2**2)*L/N:.5e} at tau={h*(n+1):.3f}, min gap={(f[1]-f[0]).min():.4f}, {time.time()-t0:.0f}s")
