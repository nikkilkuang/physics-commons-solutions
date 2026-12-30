"""Theorem B(a) for m != 0, numerical support only: |Psi_+| on H+ (that is |r^2 alpha| there, up to a constant) from the independent time evolution evolve.py.
The theorem gives <= C tau^(-3/2) with logarithms; printed: tau^(3/2)|Psi_+| and the local power between tau/2 and tau, at doubling times.
usage: test_alpha_rate.py m N Nl [doublings, default 10]      (data: smooth, reaching H+)"""
import sys
from evolve import *
m,N,Nl=[int(v) for v in sys.argv[1:4]]; J=int(sys.argv[4]) if len(sys.argv)>4 else 10
P=build(1,m,N,Nl); n=P['n']; U0=data(P,'horizon'); E=powers(P['L'],1.0,0)[0]; old=None
print('s=+1 m=%d N=%d Nl=%d'%(m,N,Nl))
for k in range(1,J+1):
    E=E@E; a=np.sqrt((np.abs((E@U0).reshape(2,n,Nl)[0,0])**2).sum())
    if k>=4: print('tau=%5d  |Psi_+|_H+ = %.5e  tau^1.5*|Psi_+| = %8.4f  local power %s'%(2**k,a,a*2**(1.5*k),'' if old is None else '%.3f'%np.log2(a/old)),flush=True)
    old=a
