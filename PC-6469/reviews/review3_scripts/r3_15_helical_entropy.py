"""Extra: entropy comparison (B) for helical thin rings (not treated in the text). S_ring/S*_K for n=(1,2),(1,3),(2,3),(1,-2) over (R1,R2), all equilibria, at r0=eps*min(1,1/k), k = extrinsic curvature scale (max of 1, 1/Rmin)."""
import numpy as np, sys, time
from r3_11_helical import solve, charges, FF
sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar
rng=np.random.default_rng(2); t0=time.time(); best={}; cnt=0; mn=9; both=0; one=0
while time.time()-t0<95:
    n1,n2=[(1,2),(1,3),(2,3),(1,5)][rng.integers(4)]; x1,x2=10**rng.uniform(-2,4,2)
    for z in solve(x1,x2,n1,n2):
        cnt+=1; o=np.abs(z); both+=(o<=1).all(); one+=(o.min()<1)&(o.max()>1)
        K2,g,kc,_=FF(x1,x2,*z,n1,n2); rm=np.sqrt(min(x1,x2)); 
        for eps in (.03,.1):
            r0=eps*min(1,np.sqrt(max(x1,x2))/n2); E,J1,J2,S=charges(x1,x2,*z,n1,n2,r0); d=E-abs(J1)-abs(J2)
            if d<=0: print('delta<=0',x1,x2,z,E,J1,J2); continue
            q=S/sstar(E,J1,J2)[0]
            if q>best.get(eps,(0,))[0]: best[eps]=(q,n1,n2,x1,x2,*z)
print('equilibria %d; both |Omega|<=1: %d; one |Omega_i|<1 and the other >1: %d'%(cnt,both,one)); 
for e in best: print('eps=%.2f largest S/S*_K %.4f  n=(%d,%d) x1=%.3g x2=%.3g Omega=(%.4f,%.4f)'%(e,*best[e]))
