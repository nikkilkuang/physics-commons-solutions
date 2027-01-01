"""First law for the helical rings used in r3_12: dE=TdS+O1 dJ1+O2 dJ2 under variations of (x1,x2,r0) (finite differences), T=|K|/(4 pi r0). Confirms equilibrium and charges."""
import numpy as np
from scipy.optimize import fsolve
from r3_11_helical import eq, FF, charges, solve
def Q(p,z0):
    x1,x2,r0=p; z,i,ok,_=fsolve(eq,z0,args=(x1,x2,1,2),full_output=True,xtol=1e-14); return np.array(charges(x1,x2,*z,1,2,r0)),z
for x in (4.,9.,25.):
    for y in (x,1.7*x):
        s=[q for q in solve(x,y,1,2) if q[1]>0]
        if not s: print(x,y,'no solution'); continue
        z0=s[0]; q0,z=Q((x,y,.01),z0); K2=FF(x,y,*z,1,2)[0]; T=np.sqrt(K2)/(4*np.pi*.01); r=[]
        for d in ((1e-4*x,0,0),(0,1e-4*y,0),(0,0,1e-6)):
            a,_=Q(np.array([x,y,.01])+d,z0); b,_=Q(np.array([x,y,.01])-d,z0); dq=(a-b)/2; r.append((dq[0]-T*dq[3]-z[0]*dq[1]-z[1]*dq[2])/abs(dq[0]))
        print('x1=%g x2=%g O=(%.5f,%.5f) J1/J2=%.4f  first-law residuals:'%(x,y,*z,q0[1]/q0[2]),['%.1e'%v for v in r])
