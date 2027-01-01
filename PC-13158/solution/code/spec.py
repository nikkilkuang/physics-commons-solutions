"""Compute the sector spectra for a list of (xi,T) at given L and append to a JSON-lines database.
usage: spec.py L nthreads outfile "xi:T1,T2,...;xi2:T1,..."   (T given as decimal; exact float stored)
Stored: lnL0 and scaling-dimension estimates x=(L/2pi) ln(L0/|Lam|) for
 p0 = K=0,Lam>0 (excited levels), n0 = K=0,Lam<0, pp = K=pi,Lam>0, np_ = K=pi,Lam<0."""
import sys,os
nt=int(sys.argv[2]); os.environ["OPENBLAS_NUM_THREADS"]=str(max(1,min(nt,8)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmlib import *
import json,time
L=int(sys.argv[1]); out=sys.argv[3]; jobs=[]
for part in sys.argv[4].split(';'):
    a,b=part.split(':'); jobs+= [(float(a),float(t)) for t in b.split(',')]
have=set()
if os.path.exists(out):
    for l in open(out):
        d=json.loads(l)
        if d['L']==L: have.add((d['xi'],d['T']))
jobs=[j for j in jobs if j not in have]
if not jobs: sys.exit()
res={j:dict(L=L,xi=j[0],T=j[1]) for j in jobs}; c=L/(2*np.pi)
for K in (0,1):
    t=TM(L,K,1,nt); v0=None
    for (xi,T) in jobs:
        t0=time.time(); r=lanczos(t,xi,np.exp(1/T),4 if K==0 else 2,2,v0=v0,vectors=True,mmax=90 if L>=22 else 200)
        v0=r['vec'].sum(0)            # start vector for the next temperature
        d=res[(xi,T)]
        if K==0: l0=float(np.log(r['pos'][0])); d['lnL0']=l0; d['p0']=(c*(l0-np.log(r['pos'][1:]))).tolist(); d['n0']=(c*(l0-np.log(-r['neg']))).tolist(); d['res0']=float(r['res'].max()); d['k0']=r['k']
        else: d['pp']=(c*(d['lnL0']-np.log(r['pos']))).tolist(); d['np']=(c*(d['lnL0']-np.log(-r['neg']))).tolist(); d['res1']=float(r['res'].max()); d['k1']=r['k']; d['sec']=time.time()-t0
        if K==1:
            with open(out,'a') as f: f.write(json.dumps(d)+'\n')
    t.close()
