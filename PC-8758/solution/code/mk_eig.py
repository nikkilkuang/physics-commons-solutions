#!/usr/bin/env python3
"""fixed distribution of the zero-temperature hierarchical polymer E' = min over K branches of (E1+E2) and the leading eigenvalues of the linearised recursion (after removing shift and scale).
 usage: mk_eig.py K,K,... [N] [W left] [W right]      eigenvalue lambda per doubling of the length -> correction exponent in L: omega = -z log2|lambda|"""
import numpy as np,sys
from scipy.signal import fftconvolve
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import LinearOperator,eigs
def maker(K,N,W0,W1):
    x=np.linspace(-W0,W1,N); dx=x[1]-x[0]; xx=np.linspace(-2*W0,2*W1,2*N-1)
    def mom(y,q): d=y[1]-y[0]; n=q.sum()*d; m=(y*q).sum()*d/n; return n,m,np.sqrt(((y-m)**2*q).sum()*d/n)
    def T(p):
        q=np.convolve(p,p)*dx; n,_,_=mom(xx,q); q=q/n; F=CubicSpline(xx,q).antiderivative()(xx); F=np.clip(F/F[-1],0,1); r=K*q*np.exp((K-1)*np.log(np.maximum(1-F,1e-300))); n,m,s=mom(xx,r); f=CubicSpline(xx,r/n)
        y=m+s*x; o=np.where((y>xx[0])&(y<xx[-1]),f(y)*s,0.); return o/(o.sum()*dx),s
    return x,dx,T
def main(K,N,W0,W1,nev=4):
    x,dx,T=maker(K,N,W0,W1); p=np.exp(-x*x/2); p/=p.sum()*dx
    for i in range(400):
        q,s=T(p); e=np.abs(q-p).max(); p=q
        if e<1e-13: break
    th=np.log2(s); al=2*th/(1+th); z=2-al; sk=(x**3*p).sum()*dx
    eps=1e-5; pm=p.max()
    def J(v): v=np.real(v).ravel(); c=eps*pm/np.abs(v).max(); return (T(p+c*v)[0]-T(p-c*v)[0])/(2*c)
    w=eigs(LinearOperator((N,N),matvec=J,dtype=float),k=nev,which='LM',return_eigenvectors=False,tol=1e-6,v0=np.exp(-x*x/2)*(x**3-3*x),ncv=24); w=w[np.argsort(-abs(w))]
    return th,al,z,sk,i,e,w
if __name__=='__main__':
    N=int(sys.argv[2]) if len(sys.argv)>2 else 4096; W=float(sys.argv[3]) if len(sys.argv)>3 else 30.; W1=float(sys.argv[4]) if len(sys.argv)>4 else 9.
    for K in [float(v) for v in sys.argv[1].split(',')]:
        th,al,z,sk,i,e,w=main(K,N,W,W1); print(f'K={K:g} N={N} W={W}: theta={th:.6f} alpha={al:.4f} skew={sk:+.4f} it={i} res={e:.1e} | eigenvalues '+' '.join(f'{v.real:+.4f}{v.imag:+.4f}i' for v in w)+' | omega=-z log2|ev|: '+' '.join(f'{-z*np.log2(abs(v)):.3f}' for v in w)+f' | 2-2alpha={2-2*al:.3f}',flush=True)
