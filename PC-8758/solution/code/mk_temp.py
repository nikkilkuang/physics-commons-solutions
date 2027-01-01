#!/usr/bin/env python3
"""temperature in the hierarchical polymer: F' = -T ln sum_{i=1..K} exp(-(F_i1+F_i2)/T), K = 2^k. One step from the T=0 fixed distribution: change of width and skewness against T.
 expected: proportional to T^2 (probability of a near degeneracy ~ T, effect ~ T), so the relative correction after n steps is (T/s^n)^2 ~ L^(-2 alpha)."""
import numpy as np,sys
sys.path.insert(0,'./src'); from mk_eig import maker
from scipy.interpolate import CubicSpline
def softmin(p,x,T): # density of S=-T ln(e^{-X/T}+e^{-Y/T}), X,Y iid with density p on grid x: twice the part Y>=X; Y=S+u, X=S+a(u), a=-T ln(1-e^{-u/T}), dY/dS dX/du -> du/(1-e^{-u/T}), u>=T ln 2
    f=CubicSpline(x,p); o=np.zeros(len(x)); u0=T*np.log(2); lo,hi=x[0],x[-1]
    g,w=np.polynomial.legendre.leggauss(8); ed=np.concatenate([u0+T*np.array([0,.25,.5,1,2,4,8,16]),np.arange(u0+16*T+.5,24,.5)])
    for a_,b_ in zip(ed[:-1],ed[1:]):
        for q,v in zip(g,w):
            u=(a_+b_)/2+(b_-a_)/2*q; e=-np.expm1(-u/T); a=-T*np.log(e); y1=x+u; y2=x+a; o+=2*v*(b_-a_)/2/e*np.where(y1<hi,f(np.minimum(y1,hi)),0)*np.where(y2<hi,f(np.minimum(y2,hi)),0)
    return o
def mom(x,q): d=x[1]-x[0]; n=q.sum()*d; m=(x*q).sum()*d/n; v=((x-m)**2*q).sum()*d/n; return n,m,np.sqrt(v),((x-m)**3*q).sum()*d/n/v**1.5
if __name__=='__main__':
    for k in ((1,2,3) if len(sys.argv)<2 else [int(v) for v in sys.argv[1].split(",")]):
        K=2**k; x,dx,T0=maker(K,2400,16,9); p=np.exp(-x*x/2); p/=p.sum()*dx
        for i in range(60): p,s=T0(p)
        q=np.convolve(p,p)*dx; xx=np.linspace(-32,18,2*len(x)-1); th=np.log2(s); al=2*th/(1+th); q=q[::2]; xs=xx[::2]; r0=None; out=[]
        for T in (.05,.1,.2,.4):
            r=q.copy()
            for _ in range(k): r=softmin(r,xs,T)
            out.append((T,)+mom(xs,r))
        F=np.cumsum(q)*(xs[1]-xs[0]); F=F-.5*q*(xs[1]-xs[0]); m0=mom(xs,K*q*(1-F)**(K-1)); print(f'K={K} alpha={al:.3f} T=0: norm {m0[0]:.5f} width {m0[2]:.6f} skew {m0[3]:+.5f} (recursion: width {s:.6f})')
        L=[]
        for T,n,m,w,sk in out: L.append((T,m-m0[1],w/m0[2]-1,sk-m0[3])); print(f'   T={T}: norm {n:.5f} shift of mean {m-m0[1]:+.6f}  d ln width {w/m0[2]-1:+.6f}  d skew {sk-m0[3]:+.6f}')
        L=np.array(L); print('   local exponents in T: mean',np.round(np.diff(np.log(abs(L[:,1])))/np.log(2),2),'width',np.round(np.diff(np.log(abs(L[:,2])))/np.log(2),2),'skew',np.round(np.diff(np.log(abs(L[:,3])))/np.log(2),2),flush=True)
