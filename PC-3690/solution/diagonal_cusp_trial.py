"""Pilot for a shear-uniform radial derivative using a diagonal value and constant terms."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
import argparse,gzip,json
from time import perf_counter
import numpy as np
from scipy.special import kve
from flint import arb
from ewald import energy
from certify import CFP,XI2DER,X2,X4,X5,xi
from cover_frequency import branch,domain,faces,log_bounds,systoles
from flat_support import DATA
from uniform_faces import Face,average,lin

@lru_cache(1)
def cut_data():
    out=[]
    for k,f in enumerate(faces(),1):
        es=[]
        for p in (1,3):
            es.append([j*(5-k-p+j) for j in range(max(0,p-5+k),min(k,p)+1) if j*(5-k-p+j)])
        l=5-k
        ct1=0 if l==1 else (-arb(1)/l-CFP)/X5
        ct3=[X2/X5*(-arb(1)/4-CFP)/X4,arb(0),
             X2/(X5*X4)*(-arb(1)/3-CFP),(-X2*(arb(1)/4+CFP)-XI2DER-arb(2)/3)/(X5*X4)][k-1]
        logs=[k/(5*float(X5)),[3,6,4,2][k-1]*float(X2)/(5*float(X4*X5))]
        out.append((f,es,[float(ct1),float(ct3)],np.array(logs)))
    return out

def targets(k,gs):
    f,ee,cc,logs=cut_data()[k-1]
    low=[]
    for terms in f.lower:
        c,lam,u,lin=terms
        low.append(np.maximum(c*np.exp(lam@gs),u*np.exp(lin@gs)))
    return low

def evaluate(g,k,scales):
    pp=log_bounds(g,g)[0]
    logr=(pp[k:].mean()-pp[:k].mean())/2
    f,ee,cc,logs=cut_data()[k-1]
    low=targets(k,g)
    deriv=np.array([sum(x) for x in low])-logs
    best=np.full(2,-1.e60)
    for t in scales:
        dt=np.log(t);shift=np.r_[np.full(k,-2*(5-k)/5),np.full(5-k,2*k/5)]*dt
        ds=np.diag(np.exp(pp+shift))
        z=energy(ds,2.4,6)[:2]
        ct=[cc[o]-logs[o]*(logr+dt)+sum(v*t**e/e for v,e in zip(low[o],ee[o])) for o in (0,1)]
        C=[]
        for obj in (0,1):
            e=0 if obj==0 or k in (1,4) else k-1
            a=1-t*t
            C.append(2/(a*np.e)*t**(-e)*np.exp(-e*a/2))
        best=np.maximum(best,deriv-np.array(C)*np.maximum(0,z-ct))
    return best

def run(n,threshold,seed):
    rng=np.random.default_rng(seed);out=[]
    folder=DATA/'frequency_cover'/'0.09375'
    cells=[]
    for f in folder.glob('*.json.gz'):
        with gzip.open(f,'rt') as fi:r=json.load(fi)
        for path,idx,*_ in r['complete']:
            if idx!=-1:continue
            l,h=domain(r['prefix']+path);x=systoles(l,h)
            if min(x)<=threshold:cells.append((l,h))
    timer=perf_counter();attempts=0
    while len(out)<n and attempts<100*n:
        attempts+=1;l,h=cells[rng.integers(len(cells))];g=rng.uniform(l,h)
        q=systoles(g,g)
        if min(q)>threshold:continue
        old=[f.evaluate(g,g)[2] for f in faces()]
        if min(np.max(old,axis=0))>0:continue
        tests=[]
        for k in np.argsort(-g)+1:
            tests.append((int(k),evaluate(g,int(k),[.55,.7,.8])))
            if min(np.max([v for j,v in tests],axis=0))>0:break
        out.append(dict(gaps=g.tolist(),systoles=q,old=np.max(old,axis=0).tolist(),new=np.max([v for j,v in tests],axis=0).tolist()))
        if len(out)%10==0:print(len(out),min(out[-1]['new']),perf_counter()-timer,flush=True)
    (DATA/f'diagonal_cusp_trial_{seed}.json').write_text(json.dumps(out)+'\n')
    if out:print(len(out),sum(min(r['new'])>0 for r in out),min(min(r['new']) for r in out),perf_counter()-timer,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--samples',type=int,default=80);p.add_argument('--limit',type=float,default=.315)
    p.add_argument('--seed',type=int,default=369052);a=p.parse_args();run(a.samples,a.limit,a.seed)
