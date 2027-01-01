"""traces of the transfer operator against Gutzwiller-Voros periodic-orbit sums, sector by sector"""
import sys, numpy as np, time
import tetra, po
from semiop import SemiOp
d=float(sys.argv[1]); nmax=5; ks=[10.0-0.3j, 100.0-0.4j, 1000.0-0.4j]
R=po.orbits(d,nmax)
def potrace(k,irr,n):
    s=0
    for m in range(1,n+1):
        if n%m: continue
        r=n//m; o=R[m]; D=tetra.IRREPS[irr]
        for i in range(len(o['L'])):
            p=tetra.PERMS[o['h'][i]]; h=(0,1,2,3)
            for _ in range(r): h=tetra.mul(p,h)
            l1,l2=o['lam'][i]; 
            pref=m*(-1.0)**n*np.exp(1j*k*r*o['L'][i])
            if m==1 and i==0:
                # boundary orbit: both h and h*sigma, sigma=(2 3) acts as -1 on the transverse direction normal to the mirror plane
                x=9.0; lam=abs(l1); base=lam**(-r)
                w1=np.trace(D[tetra.PIDX[h]])*base/(1-lam**(-r))**2
                hs=tetra.mul(h,(0,1,3,2)); w2=np.trace(D[tetra.PIDX[hs]])*base/((1-lam**(-r))*(1+lam**(-r)))
                s+=pref*(w1+w2)/2
            else:
                w=abs(l1*l2)**(-r/2)/abs((1-l1**(-r))*(1-l2**(-r)))
                s+=pref*w*np.trace(D[tetra.PIDX[h]])
    return s
for (m,q,n) in [(2,1,6),(3,1,6),(4,1,6)]:
    t=time.time(); S=SemiOp(d,m,q,n,verbose=True)
    for k in ks:
        for irr in ['A1','A2','E','T1','T2']:
            M=S.dense(k,irr); P=M.copy(); out=[]
            for j in range(1,nmax+1):
                out.append(abs(np.trace(P)-potrace(k,irr,j))/max(abs(potrace(k,irr,j)),1e-3)); P=P@M
            print("  k=",k,irr,"rel.err of tr L^n, n=1..5:",' '.join('%.1e'%x for x in out))
    print("   time",round(time.time()-t,1),flush=True)
