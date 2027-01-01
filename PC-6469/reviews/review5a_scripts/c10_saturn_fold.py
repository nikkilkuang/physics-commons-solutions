"""Saturns with Omega2=0: fold at fixed E by own line-to-line interpolation; how far the cold side is covered."""
import json,numpy as np,collections
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from sstar_own import sstar
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_saturns.json'))['rows']; G=collections.defaultdict(list)
for t in R:
    for r in R[t]:
        if r['O2']<1e-9: G[round(r['O1'],4)].append(r)
S_={}
for o in sorted(G):
    L=sorted(G[o],key=lambda r:r['kap']); x=np.array([r['kap'] for r in L]); u=np.r_[True,np.diff(x)>2e-3*x[:-1]]; L=[r for r,k in zip(L,u) if k]
    if len(L)>=6 and L[-1]['kap']/L[0]['kap']>1.5:
        e=o-1; w=np.log([r['kap']/r['O1'] for r in L]); f=lambda q:CubicSpline(w,np.log(q)); S_[o]=(w[0],w[-1],f([e*e*r['J1'] for r in L]),f([e*r['delta'] for r in L]),f([e*r['S'] for r in L]))
print({o:(round(np.exp(v[0]),3),round(np.exp(v[1]),2)) for o,v in S_.items()}); os_=sorted(S_)
def at(w,o,n=4):
    c=[q for q in os_ if S_[q][0]-1e-9<=w<=S_[q][1]+1e-9]; c=sorted(c,key=lambda q:abs(np.log((q-1)/(o-1))))[:n]; lo=[q for q in c if q<=o]; hi=[q for q in c if q>=o]
    if not lo or not hi: return None
    x=np.log(np.array(c)-1); X=np.log(o-1); W=[np.prod([(X-x[j])/(x[i]-x[j]) for j in range(len(c)) if j!=i]) for i in range(len(c))]; v=[float(np.exp(sum(a*float(S_[q][k](w)) for a,q in zip(W,c)))) for k in (2,3,4)]; e=o-1; return v[0]/e**2,v[1]/e,v[2]/e
for E0 in (.06,.1,.2,.35,.5,.75,1,2,3.5,5,8,10,15,20):
    row=[]
    for W_ in np.r_[np.arange(.86,1.5,.05),1.6,1.8,2.0,2.4]:
        w=np.log(W_); g=lambda lo:(lambda v:np.nan if v is None else np.log((v[0]+v[1])/E0))(at(w,1+np.exp(lo)))
        xs=np.linspace(np.log(.0551),np.log(2.79),160); ys=np.array([g(x) for x in xs]); k=[i for i in range(len(xs)-1) if np.isfinite(ys[i]) and np.isfinite(ys[i+1]) and ys[i]*ys[i+1]<0]
        if not k: row.append((W_,None)); continue
        lo=brentq(g,xs[k[0]],xs[k[0]+1],xtol=1e-12); v=at(w,1+np.exp(lo)); s,_=sstar(v[1],v[0],0.); row.append((W_,1+np.exp(lo),v[0],v[1],v[2],v[2]/s))
    ok=[r for r in row if r[1]]; 
    if not ok: print('E=%g: no data'%E0); continue
    i=min(range(len(ok)),key=lambda i:ok[i][2]); tag='interior minimum of J1' if 0<i<len(ok)-1 else 'J1 STILL FALLING at the coldest point (fold not reached)' if i==0 else '?'
    print('E=%-5g coldest kappa/O1 with data %.2f; smallest J1=%.5g at kappa/O1=%.2f, S/S*=%.4f : %s | '%(E0,ok[0][0],ok[i][2],ok[i][0],ok[i][5],tag)+' '.join('%.2f:%.4f'%(r[0],r[5]) for r in ok[:9]))
