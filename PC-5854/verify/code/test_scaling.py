"""Scaling of phi(omega, x=0) as kappa_H -> 0, compactly supported f: predicted |phi| ~ |kappa|^(-3/2) for s=-1, m != 0
(principal level), |phi| = O(|kappa|^(1/2)) for s=+1 after no subtraction is needed (f(0)=0), and for m = 0:
s=-1: O(1), s=+1: O(|w|^2) (level l=1)."""
import numpy as np
from resolvent import R_minus
f=lambda x:np.where(np.abs(np.log(x))<1,np.exp(-1/np.clip(1-np.log(x)**2,1e-12,1)),0.0)
for m in (0,1,2):
    for s in (-1,1):
        for sg in (1,-1):
            row=[]
            for e in (1e-2,1e-3,1e-4,1e-5,1e-6):
                w=m/2+sg*e; k=2*w-m; row.append((abs(k),abs(R_minus(s,m,0,w,f)[2])))
            p=[np.log(row[i+1][1]/row[i][1])/np.log(row[i+1][0]/row[i][0]) for i in range(4)]
            print('m=%d s=%+d sign %+d  |phi(0)|:'%(m,s,sg),' '.join('%.3e'%r[1] for r in row),'  local exponents:',' '.join('%.3f'%q for q in p))
