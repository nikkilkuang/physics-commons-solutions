# own first-law tests for the cold ends of Saturns with Omega2>0: Phi(b)-Phi(a) against -int J2 dOmega2, J2/Omega2 polynomial in Omega2^2 (several choices)
import json,numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
D='scratch/review8/solution/data/'
d=json.load(open(D+'rows_saturns.json'))['rows']; A=[(t,r) for t in d for r in d[t] if r['xi2']*min(1.,r['S']**(2/3))<.1]
def line(o1,o2,zc=.01,tol=3e-4):
    q=sorted([(r['kap'],r) for t,r in A if abs(r['O1']-o1)<tol and abs(r['O2']-o2)<2e-3 and r['xi2']*min(1.,r['S']**(2/3))<zc],key=lambda z:z[0]); o=[]
    for k,r in q:
        if not o or k/o[-1]['kap']>1.005: o.append(r)
    return o
for o1 in (1.12,1.2,1.4,2.0,2.8):
    for o2 in sorted({round(r['O2'],2) for t,r in A if abs(r['O1']-o1)<3e-4}):
        L=line(o1,o2)
        if len(L)>1: print('line (%.2f,%.2f): kappa'%(o1,o2),' '.join('%.3f'%r['kap'] for r in L),'| ratio at coldest %.4f'%L[0]['ratio'])
def at(L,k,n):
    x=np.log([r['kap'] for r in L]); y=np.log([r[n] for r in L]); 
    if len(L)>3: return float(np.exp(CubicSpline(x,y)(np.log(k))))
    return float(np.exp(np.interp(np.log(k),x,y)))
def j0(o1,k0):   # shape of J2/Omega2 against Omega2^2 on the spin-up run at kappa=k0
    q=sorted({round(r['O2'],3):r for t,r in A if abs(r['O1']-o1)<3e-4 and abs(r['kap']-k0)<5e-3 and r['O2']>.05}.items()); return np.array([z[0] for z in q]),np.array([z[1]['J2']/z[1]['O2'] for z in q])
gx,gw=np.polynomial.legendre.leggauss(20)
def test(o1,a,b,lines,ks,k0=None):
    """a<b Omega2 values; lines: Omega2 values used for the interpolation (all >0)"""
    LA,LB=line(o1,a),line(o1,b)
    for k in ks:
        pts=[(w,at(line(o1,w),k,'J2')/w) for w in lines if line(o1,w)[0]['kap']<=k*1.001 and line(o1,w)[-1]['kap']>=k*.999]
        if k0:    # correct the shape by the known one at k0: ratio J2/Omega2(k)/J2/Omega2(k0) linear in Omega2^2
            x,y=j0(o1,k0); f=CubicSpline(x*x,y); g=[(w,v/float(f(w*w))) for w,v in pts]
        res=[]
        for m in ('poly','shape'):
            if m=='shape' and not k0: continue
            u=a+(b-a)*(gx+1)/2; P=pts if m=='poly' else g
            if len(P)==1: p=np.full_like(u,P[0][1])
            else: c=np.polyfit([z[0]**2 for z in P],[z[1] for z in P],len(P)-1); p=np.polyval(c,u*u)
            if m=='shape': p=p*f(u*u)
            I=(b-a)/2*np.sum(gw*p*u); dP=at(LB,k,'Phi')-at(LA,k,'Phi'); res.append((dP+I)/at(LB,k,'Phi'))
        ra=at(LB,k,'ratio'); print('  (%.2f,%.2f)-(%.2f,%.2f) k=%.3f lines %s dPhi/Phi=%+.4f defect/Phi: '%(o1,a,o1,b,k,[z[0] for z in pts],dP/at(LB,k,'Phi')),' '.join('%s %+.1e'%(n,v) for n,v in zip(('poly','shape'),res)),' ratio %.3f'%ra)
print('Saturns 1.12'); test(1.12,1.,1.25,(.5,1.,1.25),(.777,.82,.9,1.0,1.137,1.25,1.4,1.7,2.08),2.081); test(1.12,.5,1.,(.5,1.,1.25),(1.137,1.25,1.4,1.7,2.08),2.081); test(1.12,0.,.5,(.5,1.,1.25),(1.35,1.5,1.7,2.08),2.081)
print('1.2'); test(1.2,0.,.5,(.5,1.),(1.283,1.4,1.7,2.0),2.0); test(1.2,.5,1.,(.5,1.),(1.093,1.2,1.4,1.7,2.0),2.0)
print('1.4'); test(1.4,0.,.7,(.7,1.3),(1.546,1.6,1.8,2.0),2.0)
print('2'); test(2.,0.,1.,(1.,1.8),(2.185,2.4,2.8,3.3,4.0),4.0); test(2.,1.,1.8,(1.,1.8),(2.185,2.4,2.8,3.3,4.0),4.0); test(2.,0.,1.8,(1.,1.8),(2.185,2.4,2.8,3.3,4.0),4.0)
