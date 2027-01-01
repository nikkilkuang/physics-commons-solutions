"""As specd.py, but at one temperature per xi with exact first derivatives in T (Hellmann-Feynman with left and right eigenvectors).
usage: specd_hf.py N nthreads outfile "xi:T;..." [mmax]     extra keys: dlnq0,dA1,dpl,dB1,dsg = d/dT of lnq0,A1,pl,B1,sg"""
import sys,os
nt=int(sys.argv[2]); os.environ["OPENBLAS_NUM_THREADS"]=str(max(1,min(nt,8)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmdlib import *
import json,time
N=int(sys.argv[1]); out=sys.argv[3]; jobs=[(float(p.split(':')[0]),float(t)) for p in sys.argv[4].split(';') for t in p.split(':')[1].split(',')]; MM=int(sys.argv[5]) if len(sys.argv)>5 else (90 if N>=22 else 120)
have=set()
if os.path.exists(out):
    for l in open(out):
        d=json.loads(l)
        if d['N']==N and d.get('hf'): have.add((d['xi'],d['T']))
jobs=[j for j in jobs if j not in have]
if not jobs: sys.exit()
def sel(npos,nneg):
    def f(e):
        r=np.where(np.abs(e.imag)<1e-9*np.abs(e).max(),e.real,0); i=np.argsort(-r); return np.array([k for k in i[:npos] if r[k]>0]+[k for k in i[::-1][:nneg] if r[k]<0])
    return f
c=N/np.pi; tol=1e-8; dT=1e-5
def dlam(op,xi,T,x,two):
    """(lambda, dlambda/dT) from two-sided quotients"""
    if not two:
        sx=permute(op.m,x,op.nt); n=float(x@sx); q=[float(x@op.v.V(xi,np.exp(1/t),x))/n for t in (T-dT,T,T+dT)]
    else:
        u=op.a.V(xi,np.exp(1/T),x); n=float(u@x); q=[]
        for t in (T-dT,T,T+dT): q.append(float(u@op.apply(xi,np.exp(1/t),x))/n)
    return q[1],(q[2]-q[0])/(2*dT)
def run(op,xi,T,s,two,v0):
    r=arnoldi(op,xi,np.exp(1/T),s,v0=v0,tol=tol,mmax=MM); L=[]
    for x in r['vec']:
        if x is not None: L.append(dlam(op,xi,T,x,two))
    v=[x for x in r['vec'] if x is not None]; return L,float(r['res'].max()),r['k'],sum(x*np.sign(x.sum() if abs(x.sum())>1e-8 else 1) for x in v)
res={j:dict(N=N,xi=j[0],T=j[1],hf=1,k=[],sec=0.) for j in jobs}
for st,(mk,s,two) in enumerate(((lambda:OpK0(N,1,nt),sel(4,1),False),(lambda:OpK0(N,-1,nt),sel(2,0),False),(lambda:OpKpi(N,nt),sel(0,2),True))):
    op=mk(); v0=None
    for (xi,T) in jobs:
        t0=time.time(); L,rs,k,v0=run(op,xi,T,s,two,v0); d=res[(xi,T)]; d['k'].append(k)
        if st==0:
            P=sorted([l for l in L if l[0]>0],reverse=True); M=sorted([l for l in L if l[0]<0]); q0,dq0=P[0]; d['lnq0']=float(np.log(q0)); d['dlnq0']=dq0/q0
            d['A1']=[c*np.log(q0/a) for a,_ in P[1:]]; d['dA1']=[c*(dq0/q0-b/a) for a,b in P[1:]]; d['pl']=[c*np.log(q0/-a) for a,_ in M]; d['dpl']=[c*(dq0/q0-b/a) for a,b in M]; d['resA']=rs
        elif st==1:
            P=sorted([l for l in L if l[0]>0],reverse=True); d['B1']=[c*(d['lnq0']-np.log(a)) for a,_ in P]; d['dB1']=[c*(d['dlnq0']-b/a) for a,b in P]; d['resB']=rs
        else:
            M=sorted([l for l in L if l[0]<0]); d['sg']=[c*(d['lnq0']-.5*np.log(-a)) for a,_ in M]; d['dsg']=[c*(d['dlnq0']-.5*b/a) for a,b in M]; d['resS']=rs
        d['sec']+=time.time()-t0
    op.close()
with open(out,'a') as f:
    for j in jobs: f.write(json.dumps(res[j])+'\n')
