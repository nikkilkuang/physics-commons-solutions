# Proposition 6.1(c), d=2, floating point illustration: T=(T_0,T_1), T_i kappa = eta[Lambda_s(kappa dE_i)-div_t(kappa grad_t E_i)]-(lam-eps^2) kappa E_i, E_0+iE_1=U total field of the disc B_s, plane wave, eps>0.
# prints min|U|, min|d_rho U^+| on |x|=s and the smallest singular value of T from L^2 to H^{-1}xH^{-1} (weights (1+n^2)^{-1/2}) for truncations K=40,...,320; for lam=1: min |U| only is needed.
import os, sys
os.environ.setdefault('OMP_NUM_THREADS','2'); os.environ.setdefault('OPENBLAS_NUM_THREADS','2')      # small matrices: more threads only slow the program down
import numpy as np
from scipy.special import jv,jvp,hankel1,h1vp
def dlog(n,s):                                   # d_n(s)=s J_n'(s)/J_n(s) for all integers n, from u_n=s^2/(2n+2-u_{n+1})
    m=int(np.max(np.abs(n)))+60; u=np.zeros(m+2)
    for j in range(m,-1,-1): u[j]=s*s/(2*j+2-u[j+1])
    a=np.abs(n); return a-u[a]
def field(s,eps,lam,th,N=40):
    U=np.zeros_like(th,complex); dU=U.copy(); Ut=U.copy()
    for n in range(-N,N+1):
        d=dlog(np.array([n]),s)[0]; x=eps*s; al=-(lam*d*jv(n,x)-x*jvp(n,x))/(lam*d*hankel1(n,x)-x*h1vp(n,x))
        c=1j**n*np.exp(1j*n*th); u=jv(n,x)+al*hankel1(n,x); du=(x*jvp(n,x)+al*x*h1vp(n,x))/s
        U+=c*u; dU+=c*du; Ut+=c*u*1j*n/s
    return U,dU,Ut
def sigma_min(s,eps,lam,K):
    M=6*K+64; th=2*np.pi*np.arange(M)/M; U,dU,Ut=field(s,eps,lam,th); k=np.arange(-K,K+1); eta=lam-1
    n=np.arange(-2*K-8,2*K+9); dn=dlog(n,s)
    E=np.exp(1j*np.outer(th,k)); P=np.exp(-1j*np.outer(n,th))/M; rows=[]
    for f,g,h in ((U.real,dU.real,Ut.real),(U.imag,dU.imag,Ut.imag)):
        A=eta*((dn/s)[:,None]*(P@(g[:,None]*E))-(1j*n/s)[:,None]*(P@(h[:,None]*E)))-(lam-eps**2)*(P@(f[:,None]*E)); rows.append(A/np.sqrt(1+n**2)[:,None])
    return np.linalg.svd(np.vstack(rows),compute_uv=False)[-1]
th=np.linspace(0,2*np.pi,2001)
CASES=((2.0,4.,1.),(3.1,2.,1.),(5.,9.,1.),(2.0,4.,.4),(3.1,2.,2.5),(5.,9.,.7),(1.3,.5,3.),(2.7,1.,.5))
for s,q,lam in ([CASES[int(i)] for i in sys.argv[1].split(',')] if len(sys.argv)>1 else CASES):      # optional argument: list of cases, e.g. 0,1,2
    eps=q**-.5; U,dU,_=field(s,eps,lam,th)
    print('s=%.2f q=%.2f lam=%.2f  min|U| %.4f  min|dU| %.4f'%(s,q,lam,abs(U).min(),abs(dU).min()),'' if lam==1 else ' sigma_min(T), K=40,80,160,320: '+' '.join('%.5f'%sigma_min(s,eps,lam,K) for K in (40,80,160,320)))
