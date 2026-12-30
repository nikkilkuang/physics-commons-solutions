"""Pointwise bound (1.6') on r >= 2 up to null infinity (numerical support only), from the time evolution evolve.py, at tau = 2^k.
s=+1: sup_{r>=2} tau |z Psi_+| / min(1/z,1+tau)^(1/2), z = 1/(r-1)  (|r^2 alpha| is comparable to |z Psi_+| there);  s=-1: sup_{r>=2} tau |Psi_-|.
Both should stay bounded; for m = 0 they decay.  | | is the norm over the angular modes.
usage: test_pointwise.py s m N Nl data kmax      (resolution limits tau to about N^2/40)"""
import sys
from evolve import *
s,m,N,Nl=[int(v) for v in sys.argv[1:5]]; kind=sys.argv[5]; kmax=int(sys.argv[6])
P=build(s,m,N,Nl); X=P['X']; n=P['n']; U0=data(P,kind); E=powers(P['L'],1.0,0)[0]; I=X>=.5; z=(1-X[I])/X[I]
print('s=%+d m=%d N=%d Nl=%d data=%s'%(s,m,N,Nl,kind)); print('   tau   scaled sup over r>=2   tau |Psi| at r=2'); sup=[]
for k in range(1,kmax+1):
    E=E@E; U=E@U0; tau=2.0**k; a=np.sqrt((np.abs(U.reshape(2,n,Nl)[0])**2).sum(axis=1))[I]
    q=tau*a if s==-1 else tau*z*a/np.sqrt(1/np.maximum(z,1/(1+tau)))
    sup.append(q.max()); print('%6.0f %20.4e %18.4e'%(tau,q.max(),tau*a[np.argmin(abs(X[I]-.5))]),flush=True)
print('largest scaled sup %.3e; last/largest %.3f'%(max(sup),sup[-1]/max(sup)))
