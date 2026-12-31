import numpy as np, time
import nonlinear_own as no
from nonlinear_own import *
R=2.0; phi=np.where(np.abs(X)<R,np.exp(1-1/np.maximum(1e-12,1-np.minimum((X/R)**2,1-1e-12))),0.)
a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); q=lambda x: p(x)*2**(1-(.5-al))/gamma(.5-al)*np.abs(x)**(.5-al)*kv(.5-al,np.abs(x))
def lin(tau):
    W0=-(k**2)*np.fft.fft(phi); o=np.zeros((2,N),complex)
    for m in range(1,N):
        x=k[m]; A=np.array([[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]]); w,V=np.linalg.eig(-1j*x*A*tau); o[:,m]=V@(np.exp(w)*np.linalg.solve(V,np.array([0,W0[m]])))
    return o
drift=.5*(13.4406+10.3616); dl=1e-6
def G(F): v=rhs(F); return v+drift*np.array([D1(F[0]),D1(F[1])])
low=np.abs(k)<6
def nr(Wh,mask): return np.sqrt(np.sum(np.abs(Wh[mask])**2)/N*h)
T=1.75
print("tau=1.75, delta=1e-6. |W_i| over all modes and over |k|<6; linear for comparison")
o=lin(T); print(f"  linear        : |W1|={nr(o[0],k==k):.5f} |W2|={nr(o[1],k==k):.5f}   low modes |W1|={nr(o[0],low):.5f} |W2|={nr(o[1],low):.5f}")
for dt in (0.07,0.035,0.0175):
    t0=time.time(); F=np.array([0*X,1+np.sqrt(dl)*phi]); nst=int(round(T/dt))
    for n in range(nst):
        k1=G(F);k2=G(F+dt/2*k1);k3=G(F+dt/2*k2);k4=G(F+dt*k3);F=F+dt/6*(k1+2*k2+2*k3+k4)
    W=[-(k**2)*np.fft.fft(F[i]-i)/np.sqrt(dl) for i in (0,1)]
    print(f"  nonlin dt={dt:.4f}: |W1|={nr(W[0],k==k):.5f} |W2|={nr(W[1],k==k):.5f}   low modes |W1|={nr(W[0],low):.5f} |W2|={nr(W[1],low):.5f}  ({time.time()-t0:.0f}s)",flush=True)
