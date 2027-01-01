# link between the Omega2=0 lines and the Omega2>0 lines: Phi(O1,w1)-Phi(O1,0) against -int_0^w1 J2 dOmega2, J2/Omega2 = polynomial in Omega2^2 through the lowest 3 (2) lines with Omega2>0
import json,numpy as np
from scipy.interpolate import CubicSpline
D='scratch/review8/solution/data/'
gx,gw=np.polynomial.legendre.leggauss(20)
def load(name,zc): 
    d=json.load(open(D+'rows_%s.json'%name))['rows']; return [(t,r) for t in d for r in d[t] if r['xi2']*min(1.,r['S']**(2/3))<zc]
def mk(A,o1,o2,tol=3e-5,tw=3e-4):
    q=sorted([(r['kap'],r) for t,r in A if abs(r['O1']-o1)<tol and abs(r['O2']-o2)<tw],key=lambda z:z[0]); o=[]
    for k,r in q:
        if not o or k/o[-1]['kap']>1.02: o.append(r)
    return o
def at(L,k,n):
    x=np.log([r['kap'] for r in L]); y=np.log([r[n] for r in L]); return float(np.exp(CubicSpline(x,y)(np.log(k)))) if len(L)>3 else float(np.exp(np.interp(np.log(k),x,y)))
def gap(L,k):
    x=np.array([r['kap'] for r in L]); 
    if np.min(np.abs(np.log(x/k)))<2e-3: return 1.
    i=np.searchsorted(x,k); return x[i]/x[i-1]
def run(name,sets,zc=.01,tol=3e-5):
    A=load(name,zc)
    for o1,ws in sets:
        L0=mk(A,o1,0.,tol); Lw=[mk(A,o1,w,tol) for w in ws]; lo=max([L0[0]['kap']]+[L[0]['kap'] for L in Lw[:2]]); hi=min([L0[-1]['kap']]+[L[-1]['kap'] for L in Lw[:2]]); out=[]
        for k in np.exp(np.linspace(np.log(lo*1.0001),np.log(hi*.9999),7)):
            P=[(w,at(L,k,'J2')/w) for w,L in zip(ws,Lw) if L[0]['kap']<=k<=L[-1]['kap']]; u=ws[0]*(gx+1)/2; I=[]
            for n in (len(P),len(P)-1):
                if n<1: continue
                c=np.polyfit([z[0]**2 for z in P[:n]],[z[1] for z in P[:n]],n-1); I.append(ws[0]/2*np.sum(gw*np.polyval(c,u*u)*u))
            p0,p1=at(L0,k,'Phi'),at(Lw[0],k,'Phi'); out.append('%.3f: %+.1e (interp %.0e, gaps %.2f %.2f)'%(k,(p1-p0+I[0])/p1,abs(I[0]-I[-1])/p1,gap(L0,k),gap(Lw[0],k)))
        print(name,'(%.3g,0)-(%.3g,%.3g)'%(o1,o1,ws[0]),' | '.join(out))
run('rings',[(1.03,(.4,.7,1.)),(1.05,(.4,.7,1.)),(1.07,(.4,.7,1.)),(1.1,(.4,.7,1.)),(1.15,(.4,.7,1.)),(1.2,(.4,.7,1.)),(1.3,(.45,.85,1.15)),(1.4,(.5,.9,1.25)),(1.7,(.6,1.1,1.5)),(2.,(.7,1.3,1.8)),(2.8,(1.,1.8))])
