"""Row geometry at one temperature per xi with exact T-derivatives (T symmetric: dLam/dT = x.T'x).
usage: spec_hf.py L nthreads outfile "xi:T;..."   keys as spec.py plus dlnL0,dp0,dn0,dpp,dnp"""
import sys,os
nt=int(sys.argv[2]); os.environ["OPENBLAS_NUM_THREADS"]=str(max(1,min(nt,8)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmlib import *
import json,time
NP0=int(os.environ.get("NP0","6"))
L=int(sys.argv[1]); out=sys.argv[3]; jobs=[(float(p.split(':')[0]),float(t)) for p in sys.argv[4].split(';') for t in p.split(':')[1].split(',')]
have=set()
if os.path.exists(out):
    for l in open(out):
        d=json.loads(l)
        if d['L']==L and d.get('hf'): have.add((d['xi'],d['T']))
jobs=[j for j in jobs if j not in have]
if not jobs: sys.exit()
res={j:dict(L=L,xi=j[0],T=j[1],hf=1) for j in jobs}; c=L/(2*np.pi); dT=1e-5
for K in (0,1):
    t=TM(L,K,1,nt); v0=None
    for (xi,T) in jobs:
        t0=time.time(); r=lanczos(t,xi,np.exp(1/T),NP0 if K==0 else 1,1,v0=v0,vectors=True,mmax=75 if L>=24 else 100); v0=r['vec'].sum(0); d=res[(xi,T)]
        dl=[(float(x@t.apply(xi,np.exp(1/(T+dT)),x))-float(x@t.apply(xi,np.exp(1/(T-dT)),x)))/(2*dT) for x in r['vec']]; lam=list(r['pos'])+list(r['neg']); rl=[a/b for a,b in zip(dl,lam)]; np_=len(r['pos'])
        if K==0:
            l0=float(np.log(lam[0])); d['lnL0']=l0; d['dlnL0']=rl[0]; d['p0']=[c*(l0-np.log(a)) for a in lam[1:np_]]; d['dp0']=[c*(rl[0]-a) for a in rl[1:np_]]; d['n0']=[c*(l0-np.log(-a)) for a in lam[np_:]]; d['dn0']=[c*(rl[0]-a) for a in rl[np_:]]; d['res0']=float(r['res'].max()); d['k0']=r['k']; d['sec']=time.time()-t0
        else:
            l0=d['lnL0']; r0=d['dlnL0']; d['pp']=[c*(l0-np.log(a)) for a in lam[:np_]]; d['dpp']=[c*(r0-a) for a in rl[:np_]]; d['np']=[c*(l0-np.log(-a)) for a in lam[np_:]]; d['dnp']=[c*(r0-a) for a in rl[np_:]]; d['res1']=float(r['res'].max()); d['k1']=r['k']; d['sec']+=time.time()-t0
            with open(out,'a') as f: f.write(json.dumps(d)+'\n')
    t.close()
