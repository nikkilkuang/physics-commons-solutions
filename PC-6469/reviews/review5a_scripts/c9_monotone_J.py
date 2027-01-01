"""Is J1 at fixed E monotone on the cold side of the one-spin fold?  Own interpolation between neighbouring Omega1 lines of the scaled quantities e^2 J1, e*delta, e*S (smooth in e)."""
import json,numpy as np,collections
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.optimize import brentq
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; G=collections.defaultdict(list)
for t in R:
    for r in R[t]:
        if r['O2']<1e-9: G[round(r['O1'],4)].append(r)
ln={}
for o in sorted(G):
    L=sorted(G[o],key=lambda r:r['kap']); x=np.array([r['kap'] for r in L]); u=np.r_[True,np.diff(x)>2e-3*x[:-1]]; L=[r for r,k in zip(L,u) if k]
    if len(L)>=10 and L[-1]['kap']/L[0]['kap']>1.5: ln[o]=L
print('lines:',{o:(round(L[0]['kap'],3),round(L[-1]['kap'],3),len(L)) for o,L in ln.items()})
S_={}
for o,L in ln.items():
    e=o-1; w=np.log([r['kap']/r['O1'] for r in L]); f=lambda q:CubicSpline(w,np.log(q)); S_[o]=(w[0],w[-1],f([e*e*r['J1'] for r in L]),f([e*r['delta'] for r in L]),f([e*r['S'] for r in L]),f([r['ratio'] for r in L]))
os_=sorted(S_)
def at(w,o,n=4):
    """Lagrange interpolation in log e over the n nearest lines that contain w"""
    c=[q for q in os_ if S_[q][0]-1e-9<=w<=S_[q][1]+1e-9]; c=sorted(c,key=lambda q:abs(np.log((q-1)/(o-1))))[:n]
    lo=[q for q in c if q<=o]; hi=[q for q in c if q>=o]
    if not lo or not hi: return None
    x=np.log(np.array(c)-1); X=np.log(o-1); W=[np.prod([(X-x[j])/(x[i]-x[j]) for j in range(len(c)) if j!=i]) for i in range(len(c))]
    v=[float(np.exp(sum(a*float(S_[q][k](w)) for a,q in zip(W,c)))) for k in (2,3,4)]; e=o-1; return v[0]/e**2,v[1]/e,v[2]/e
from sstar_own import sstar
for E0 in (1,2,5,10,20,40,50,58):
    row=[]
    for w in np.log(np.r_[np.arange(.56,1.0,.03),1.1,1.3,1.6,1.9]):
        g=lambda lo:(lambda v:np.nan if v is None else np.log((v[0]+v[1])/E0))(at(w,1+np.exp(lo)))
        xs=np.linspace(np.log(.021),np.log(2.4),120); ys=np.array([g(x) for x in xs]); k=[i for i in range(len(xs)-1) if np.isfinite(ys[i]) and np.isfinite(ys[i+1]) and ys[i]*ys[i+1]<0]
        if not k: row.append((np.exp(w),None)); continue
        lo=brentq(g,xs[k[0]],xs[k[0]+1],xtol=1e-12); v=at(w,1+np.exp(lo)); s,_=sstar(v[1],v[0],0.); row.append((np.exp(w),1+np.exp(lo),v[0],v[1],v[2],v[2]/s))
    print('\nE=%g: kappa/Omega1: J1 (S/S*)  '%E0+'  '.join('%.2f: %s'%(r[0],'-' if r[1] is None else '%.5g (%.3f)'%(r[2],r[5])) for r in row))
