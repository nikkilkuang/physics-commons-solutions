"""Independent nonlinear check of the mechanism of Prop. 2.1 on the periodic flat strip: f1=0, f2=d+b d^{3/2} phi((x-pi)/d), phi=C^inf bump.
Compares ||f_i''||_2/b with the linear prediction exp(-i xi A tau) summed over the periodic modes. The flat strip is an exact steady state."""
import numpy as np, sys, time, numba
from cd_periodic import CD
from sec5_linear_fun import Amat
from scipy.linalg import expm
al=float(eval(sys.argv[1])); th=eval(sys.argv[2]); d=float(sys.argv[3]); b=float(sys.argv[4]); N=int(sys.argv[5]); numba.set_num_threads(int(sys.argv[6])); taum=float(sys.argv[7])
S=CD(N,al,th,nl=8); X=(S.x-np.pi)/d; phi=np.zeros(N); I=np.abs(X)<1; phi[I]=np.exp(1-1/(1-X[I]**2))
f=np.array([np.zeros(N), d+b*d**1.5*phi]); L2=lambda g: np.sqrt((g**2).sum(-1)*S.h)
n0=L2(S.d(f,2)); k=np.abs(S.k); W0=np.fft.fft(S.d(f,2)[1])/N
def lin(tau):
    out=np.zeros(2)
    for j in range(1,N//2):
        if abs(W0[j])<1e-18: continue
        w,V=np.linalg.eig(Amat(j*d,al,*th)); E=(V*np.exp(-1j*j*d*w*tau))@np.linalg.inv(V); v=E[:,1]*W0[j]; out+=2*np.abs(v)**2
    return np.sqrt(out*2*np.pi)
a=1.3*6*al; km=N/2; dt=1.6/(km*(abs(th[0])+abs(th[1]))/2*a*d**(1-2*al)+1.5*max(map(abs,th))*2*km**(2*al)); T=taum*d**(2*al); ns=int(np.ceil(T/dt)); dt=T/ns
print(f"al={al:.4f} th={th} d={d} b={b} N={N} steps={ns}  ||f2''||(0)/b={n0[1]/b:.4f}"); t0=time.time(); every=max(1,ns//6)
for m in range(1,ns+1):
    f=S.step(f,dt)
    if m%every==0:
        tau=m*dt/d**(2*al); r=L2(S.d(f,2)); l=lin(tau)
        print(f"  tau={tau:6.2f}  nonlinear/(b||phi''||): {r[0]/n0[1]:.4f} {r[1]/n0[1]:.4f}   linear: {l[0]/n0[1]:.4f} {l[1]/n0[1]:.4f}   min gap/d={(f[1]-f[0]).min()/d:.3f}  [{time.time()-t0:.0f}s]",flush=True)
    if time.time()-t0>95: print("time limit"); break
