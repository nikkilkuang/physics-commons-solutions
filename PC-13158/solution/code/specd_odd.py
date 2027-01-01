"""Diagonal geometry with an odd number N of sites (twisted sector: the columnar order parameter changes sign around the cylinder).  K=0, both reflection parities.
usage: specd_odd.py N nthreads outfile "xi:T;..." [mmax]
output per (xi,T): lnq = ln q of the leading positive level with P=+ (key 'pb', partner of the polarization), with P=- ('tb', partner of the thermal level), ln|q| of the leading negative
level with P=+ ('plb', partner of D_x D_y); second levels ('pb2','tb2'); d... = exact temperature derivatives (Hellmann-Feynman)"""
import sys,os
nt=int(sys.argv[2]); os.environ["OPENBLAS_NUM_THREADS"]=str(max(1,min(nt,8)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmdlib import *
import json,time
N=int(sys.argv[1]); assert N%2==1
out=sys.argv[3]; jobs=[(float(p.split(':')[0]),float(p.split(':')[1])) for p in sys.argv[4].split(';')]; MM=int(sys.argv[5]) if len(sys.argv)>5 else 120
have=set()
if os.path.exists(out):
    for l in open(out): d=json.loads(l); have.add((d['N'],d['xi'],d['T']))
jobs=[j for j in jobs if (N,*j) not in have]
def sel(npos,nneg):
    def f(e):
        r=np.where(np.abs(e.imag)<1e-9*np.abs(e).max(),e.real,0); i=np.argsort(-r); return np.array([k for k in i[:npos] if r[k]>0]+[k for k in i[::-1][:nneg] if r[k]<0])
    return f
dT=1e-5
def dlam(op,xi,T,x):
    sx=permute(op.m,x,op.nt); n=float(x@sx); q=[float(x@op.v.V(xi,np.exp(1/t),x))/n for t in (T-dT,T,T+dT)]; return q[1],(q[2]-q[0])/(2*dT)
res={j:dict(N=N,xi=j[0],T=j[1],k=[],res=[],sec=0.) for j in jobs}
for P,s in ((1,sel(2,1)),(-1,sel(2,0))):
    if not jobs: break
    op=OpK0(N,P,nt); v0=None
    for (xi,T) in jobs:
        t0=time.time(); r=arnoldi(op,xi,np.exp(1/T),s,v0=v0,tol=1e-8,mmax=MM); V=[x for x in r['vec'] if x is not None]; L=[dlam(op,xi,T,x) for x in V]; d=res[xi,T]; d['k'].append(r['k']); d['res'].append(float(r['res'].max()))
        v0=sum(x*np.sign(x.sum() if abs(x.sum())>1e-8 else 1) for x in V)
        pos=sorted([l for l in L if l[0]>0],reverse=True); neg=sorted([l for l in L if l[0]<0])
        for i,q in enumerate(pos): n=('pb' if P==1 else 'tb')+('' if i==0 else str(i+1)); d[n]=float(np.log(q[0])); d['d'+n]=q[1]/q[0]
        for q in neg: d['plb']=float(np.log(-q[0])); d['dplb']=q[1]/q[0]
        d['sec']+=time.time()-t0
    op.close()
with open(out,'a') as f:
    for j in jobs: f.write(json.dumps(res[j])+'\n')
