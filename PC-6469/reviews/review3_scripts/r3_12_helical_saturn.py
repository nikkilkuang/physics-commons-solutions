"""Explicit counterexample to 'In the rank-4 region a single thin ring cannot carry both gas charges, and the approach does not happen' at (E,J1,J2)=(11,5,5):
hole with a=b=r+^2 (Omega_c1=Omega_c2=1) plus ONE thin helical ring n=(1,2) at R1=R2=R. Ring solved in pure AdS5; the neglected field of the hole lowers |K|^2 at the ring by 2m/((R1^2+R2^2)(1+a)^2) (printed relative to |K|^2)."""
import numpy as np
from scipy.optimize import brentq
from r3_11_helical import solve, charges, FF, sstar
pi=np.pi
hole=lambda a:(pi*a*a/(4*(1-a)**3),pi*a*(3-a)/(8*(1-a)**2),pi**2*a**1.5/(2*(1-a)**2))   # J, E-2J, S
aS=brentq(lambda a:hole(a)[1]-1,1e-9,.9); print('S*_K(11,5,5) = %.5f'%hole(aS)[2])
for R in (3,5,10,20,40):
    x=R*R; z=[q for q in solve(x,x,1,2) if q[1]>0][0]; e,j1,j2,s=charges(x,x,*z,1,2,1.)       # linear in r0 (s: quadratic)
    f=lambda a:hole(a)[1]+(e-j1-j2)*(5-hole(a)[0])/j1-1; a=brentq(f,1e-9,aS*(1+1e-12)); r0=(5-hole(a)[0])/j1; m=a*(1+a)**3/2
    print('R1=R2=%4.0f  Omega=(%.6f,%.6f)  r0=%.2e  J1r=%.4f J2r=%.4f  total (E,J1,J2)=(%.6f,%.6f,%.6f)  S_c=%.5f S_r=%.2e  (S_c+S_r)/S*=%.5f   S_c+S_r over S*(actual total charges)=%.5f  hole effect on |K|^2: %.2g'%(R,z[0],z[1],r0,j1*r0,j2*r0,hole(a)[1]+2*hole(a)[0]+e*r0,hole(a)[0]+j1*r0,hole(a)[0]+j2*r0,hole(a)[2],s*r0*r0,(hole(a)[2]+s*r0*r0)/hole(aS)[2],(hole(a)[2]+s*r0*r0)/float(sstar(hole(a)[1]+2*hole(a)[0]+e*r0,hole(a)[0]+j1*r0,hole(a)[0]+j2*r0)[0]),2*m/(2*x)/(1+a)**2/FF(x,x,*z,1,2)[0]))
