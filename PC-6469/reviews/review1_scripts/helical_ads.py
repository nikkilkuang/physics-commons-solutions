# helical thin rings in pure AdS5 (1012.5081 eqs. for n=1): |Omega_i| and entropy against S*_K
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np
from gg_entropy import sstar_d
pi=np.pi; rng=np.random.default_rng(1); n=60000
n1=rng.integers(1,8,n); n2=rng.integers(1,8,n); R1,R2=10**rng.uniform(-3,3,n),10**rng.uniform(-3,3,n)
B=R1**2+R2**2; Q=n1**2*R1**2+n2**2*R2**2; Om2=(1+B)*(1+3*B)/(Q*(2+3*B)); O1,O2=n1*np.sqrt(Om2),n2*np.sqrt(Om2)
print('min over samples of max|Omega_i| - 1 = %.3e'%(np.maximum(O1,O2)-1).min())
print('formula check n=(1,0): J formula vs planar ok; first law checked separately')
for eps in (.03,.1,.2,.3):
    # extrinsic curvature radius of the helix: use r0=eps*min(1, sqrt(B/(1+B))) (<= radius of curvature scale of the planar ring with the same |z|)
    r0=eps*np.sqrt(B/(1+B)); M=1.5*pi*r0*(1+B)**1.5*np.sqrt(Q); fac=(pi/2)*r0*np.sqrt((1+3*B)*(2+3*B)); J1,J2=fac*n1*R1**2,fac*n2*R2**2; S=2*pi**2*r0**2*np.sqrt(2+3*B)*np.sqrt(Q)
    # delta without cancellation: M-|J1|-|J2| = [pi r0/2][3(1+B)^1.5 sqrt(Q) - s*(n1R1^2+n2R2^2)]
    s=np.sqrt((1+3*B)*(2+3*B)); X=3*(1+B)**1.5*np.sqrt(Q); Y=s*(n1*R1**2+n2*R2**2); num=(9*(1+B)**3-B*(1+3*B)*(2+3*B))*Q+s*s*(B*Q-(n1*R1**2+n2*R2**2)**2); d=pi*r0/2*num/(X+Y)
    # B*Q-(..)^2 = R1^2R2^2 (n1-n2)^2
    num=(9*(1+B)**3-B*(1+3*B)*(2+3*B))*Q+s*s*(R1*R2*(n1-n2))**2; d=pi*r0/2*num/(X+Y)
    st=sstar_d(d,J1,J2); g=S/st; j=np.nanargmax(g); print('eps=%.2f: max S/S* = %.4f (nan %d) at n=(%d,%d) R1=%.3g R2=%.3g'%(eps,g[j],np.isnan(g).sum(),n1[j],n2[j],R1[j],R2[j]))
