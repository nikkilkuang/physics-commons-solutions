"""Sharpness of (8.2), (8.3) for s=-1, m != 0 near H+ (numerical support only): scaled amplitudes from evolve.py at tau = 2^k.
Each scaled amplitude should approach a constant; tau^2 * (near-horizon part of the energy) should grow linearly in log(tau).
usage: test_profile.py m N Nl data kmax      (resolution limits tau to about N^2/40)"""
import sys
from evolve import *
s=-1; m,N,Nl=[int(v) for v in sys.argv[1:4]]; kind=sys.argv[4]; kmax=int(sys.argv[5])
P=build(s,m,N,Nl); X=P['X']; n=P['n']; U0=data(P,kind); E=powers(P['L'],1.0,0)[0]; w=P['w']; H=X<=.5; z=X[H]/(1-X[H]); wH=w[H]
nr=lambda a: np.sqrt((np.abs(a)**2).sum(axis=1))
print('s=%+d m=%d N=%d Nl=%d data=%s'%(s,m,N,Nl,kind)); print('   tau  sup tau z^1.5|Psi|  sup tau z^.5|K Psi|  tau^-.5|Psi|_H+  tau|Psi|(r=2)  tau|Psi|_scri  tau^2 Int_{r<2} z^2|Psi|^2 (increment)')
old=np.nan
for k in range(1,kmax+1):
    E=E@E; U=E@U0; tau=2.0**k; psi,pt=U.reshape(2,n,Nl); a=nr(psi); b=nr(pt+.5j*m*psi)[H]; e=tau**2*(wH*z**2*a[H]**2).sum(); h=z<=.5
    print('%6.0f %15.4e %20.4e %17.4e %14.4e %14.4e %18.4e (%.3f)'%(tau,tau*(z**1.5*a[H])[h].max(),tau*(z**.5*b)[h].max(),tau**-.5*a[0],tau*a[np.argmin(abs(X-.5))],tau*a[-1],e,e-old),flush=True); old=e
