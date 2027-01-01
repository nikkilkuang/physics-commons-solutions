"""Diagonal geometry: sector spectra for (xi,T) list at given N; appends JSON lines.
usage: specd.py N nthreads outfile "xi:T1,T2;..."   x = (N/pi) ln(q0/|q|), circumference l=N sqrt2.
 A1 = K0,P+,q>0 (energy sector), pl = K0,P+,q<0 (plaquette), B1 = K0,P-,q>0 (polarization), sg = K=pi (columnar)"""
import sys,os
nt=int(sys.argv[2]); os.environ["OPENBLAS_NUM_THREADS"]=str(max(1,min(nt,8)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmdlib import *
import json,time
N=int(sys.argv[1]); out=sys.argv[3]; jobs=[]
for part in sys.argv[4].split(';'):
    a,b=part.split(':'); jobs+=[(float(a),float(t)) for t in b.split(',')]
have=set()
if os.path.exists(out):
    for l in open(out):
        d=json.loads(l)
        if d['N']==N: have.add((d['xi'],d['T']))
jobs=[j for j in jobs if j not in have]
if not jobs: sys.exit()
def pos(n,m=0):
    def f(e):
        r=np.where(np.abs(e.imag)<1e-9*np.abs(e).max(),e.real,0); i=np.argsort(-r); a=[k for k in i[:n] if r[k]>0]; b=[k for k in i[::-1][:m] if r[k]<0]; return np.array(a+b)
    return f
res={j:dict(N=N,xi=j[0],T=j[1]) for j in jobs}; c=N/np.pi
def start(vecs):
    v=[x for x in vecs if x is not None]
    if not v: return None
    return sum(x*np.sign(x.sum() if abs(x.sum())>1e-8 else 1) for x in v)
def stage(op,sel,fun,tol):
    v0=None
    for (xi,T) in jobs:
        t0=time.time(); r=arnoldi(op,xi,np.exp(1/T),sel,v0=v0,tol=tol,mmax=100 if N>=20 else 160); v0=start(r['vec']); fun(res[(xi,T)],r); res[(xi,T)]['sec']=res[(xi,T)].get('sec',0)+time.time()-t0; res[(xi,T)]['k']=res[(xi,T)].get('k',[])+[r['k']]
    op.close()
tol=1e-8
def f1(d,r):
    l=np.array([z.real if isinstance(z,complex) else z for z in r['lam']]); p=l[l>0]; m=l[l<0]; p.sort(); p=p[::-1]; d['lnq0']=float(np.log(p[0])); d['A1']=(c*np.log(p[0]/p[1:])).tolist(); d['pl']=(c*np.log(p[0]/np.sort(-m)[::-1])).tolist(); d['resA']=float(r['res'].max())
def f2(d,r):
    l=np.array([z.real if isinstance(z,complex) else z for z in r['lam']]); p=np.sort(l[l>0])[::-1]; d['B1']=(c*(d['lnq0']-np.log(p))).tolist(); d['resB']=float(r['res'].max())
def f3(d,r):
    l=np.array([z.real if isinstance(z,complex) else z for z in r['lam']]); m=np.sort(-l[l<0])[::-1]; d['sg']=(c*(d['lnq0']-0.5*np.log(m))).tolist(); d['resS']=float(r['res'].max())
stage(OpK0(N,1,nt),pos(4 if N>4 else 3,1),f1,tol); stage(OpK0(N,-1,nt),pos(2),f2,tol)
def neg(n):
    def f(e):
        r=np.where(np.abs(e.imag)<1e-9*np.abs(e).max(),e.real,0); i=np.argsort(r); return np.array([k for k in i[:n] if r[k]<0])
    return f
stage(OpKpi(N,nt),neg(2),f3,tol)
with open(out,'a') as f:
    for j in jobs: f.write(json.dumps(res[j])+'\n')
