# helical thin rings in pure AdS5 (1012.5081, one-brane case): max S/S*_K with r0 <= eps*min(1, curvature radius, distance between strands)
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings; warnings.filterwarnings('ignore')
from math import gcd
from gg_entropy import sstar_d
pi=np.pi; rng=np.random.default_rng(1); n=80000
n1=rng.integers(1,8,n); n2=rng.integers(1,8,n); k=np.array([gcd(int(p),int(q))==1 for p,q in zip(n1,n2)]); n1,n2=n1[k],n2[k]; n=len(n1)
R1,R2=10**rng.uniform(-3,3,n),10**rng.uniform(-3,3,n)
B=R1**2+R2**2; Q=n1**2*R1**2+n2**2*R2**2; Om2=(1+B)*(1+3*B)/(Q*(2+3*B)); O1,O2=n1*np.sqrt(Om2),n2*np.sqrt(Om2)
print('coprime samples %d; min of max|Omega_i|-1 = %.3e; sum Om^2R^2 - sum R^2 in [%.3f,%.3f]'%(n,(np.maximum(O1,O2)-1).min(),(Om2*Q-B)[B<100].min(),(Om2*Q-B)[B<100].max()))
rc=Q/np.sqrt(n1**4*R1**2+n2**4*R2**2); s1=np.where(n1>1,2*R2*np.sin(pi/np.maximum(n1,2)),np.inf); s2=np.where(n2>1,2*R1*np.sin(pi/np.maximum(n2,2)),np.inf)
L=np.minimum(np.minimum(rc/np.sqrt(1+rc**2),1),np.minimum(s1,s2))
s=np.sqrt((1+3*B)*(2+3*B)); X=3*(1+B)**1.5*np.sqrt(Q); Y=s*(n1*R1**2+n2*R2**2); num=(9+25*B+18*B*B)*Q+s*s*(R1*R2*(n1-n2))**2
for eps in (.03,.1,.2,.3):
    r0=eps*L; J1,J2=(pi/2)*r0*s*n1*R1**2,(pi/2)*r0*s*n2*R2**2; S=2*pi**2*r0**2*np.sqrt(2+3*B)*np.sqrt(Q); d=pi*r0/2*num/(X+Y)
    g=S/sstar_d(d,J1,J2); j=np.nanargmax(g); h=(n1!=n2); jj=np.nanargmax(np.where(h,g,-1)); print('eps=%.2f: max S/S* = %.4f at n=(%d,%d) R=(%.3g,%.3g); genuinely helical (n1!=n2): %.4f at n=(%d,%d) R=(%.3g,%.3g); nan %d'%(eps,g[j],n1[j],n2[j],R1[j],R2[j],g[jj],n1[jj],n2[jj],R1[jj],R2[jj],np.isnan(g).sum()))
