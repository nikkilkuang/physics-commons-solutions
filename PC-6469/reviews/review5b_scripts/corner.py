"""Interpolation test in the corner that folddbl.py leaves out (small kappa, Omega1 near 1, Omega2 1.0-1.5)."""
import json,numpy as np
from scipy.interpolate import CubicSpline
D='scratch/review5/solution/data/'; R=json.load(open(D+'rows_rings.json'))['rows']; A=[r for t in R for r in R[t]]
def line(o1,o2):
    L=sorted([r for r in A if abs(r['O1']-o1)<2e-4 and abs(r['O2']-o2)<1e-3],key=lambda r:r['kap']); k=[];q=[]
    for r in L:
        if not k or r['kap']/k[-1]>1.004: k.append(r['kap']); q.append(r['ratio'])
    return np.array(k),np.array(q)
# (a) Omega2=1.2: ratio as polynomial in (log kappa, sqrt(Omega1-1)); one line left out
O=(1.03,1.05,1.07,1.1,1.15,1.2); P={o:line(o,1.2) for o in O}
def des(k,o,n,m): x=np.log(k/.35); e=np.sqrt(o-1)-.25; return np.stack([x**i*e**j for i in range(n+1) for j in range(m+1)],-1)
for lo in O:
    out=[]
    for n,m in ((4,2),(5,2),(5,3)):
        K=np.concatenate([P[o][0][P[o][0]<1.] for o in O if o!=lo]); E=np.concatenate([0*P[o][0][P[o][0]<1.]+o for o in O if o!=lo]); Q=np.concatenate([P[o][1][P[o][0]<1.] for o in O if o!=lo]); c=np.linalg.lstsq(des(K,E,n,m),Q,rcond=None)[0]; k,q=P[lo]; s=k<1.; p=des(k[s],0*k[s]+lo,n,m)@c; i=q.argmax(); out.append((np.abs(p/q[s]-1).max(),p[list(k[s]).index(k[i])]/q[i]-1))
    print('Omega2=1.2, line Omega1=%.2f left out: largest relative error of the ratio (kappa<1) %s; at its maximum %s'%(lo,' '.join('%.3f'%a for a,_ in out),' '.join('%+.3f'%b for _,b in out)))
# (b) interpolation in Omega2 at fixed Omega1, kappa: middle line predicted from its three neighbours
for o1,s in ((1.05,(1.0,1.2,1.3,1.5)),(1.1,(1.0,1.2,1.3,1.6)),(1.2,(1.0,1.2,1.3,1.4))):
    F={o2:line(o1,o2) for o2 in s}; lo=max(F[o][0].min() for o in s); hi=min(F[o][0].max() for o in s)
    for left in s[1:3]:
        ks=np.exp(np.linspace(np.log(lo),np.log(min(hi,.9)),6)); rest=[o for o in s if o!=left]; V={o:CubicSpline(*F[o])(ks) for o in s}; p=[np.polyval(np.polyfit(rest,[V[o][i] for o in rest],2),left) for i in range(len(ks))]; print('Omega1=%.2f: Omega2=%.1f predicted from %s: relative error at kappa=%s: %s'%(o1,left,rest,' '.join('%.2f'%k for k in ks),' '.join('%+.3f'%(a/b-1) for a,b in zip(p,V[left]))))
