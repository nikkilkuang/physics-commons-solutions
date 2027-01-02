"""Diagnostic high-area search under the necessary systole gates for a competing minimizer."""
import argparse
import json
from functools import lru_cache
from time import perf_counter

import numpy as np
from scipy.optimize import minimize

from ewald import PAIRS,charges,compound
from flat_support import DATA
from optimize import integer_reduce


def canonical(rows):
    idx=np.argmax(rows!=0,axis=1)
    return np.unique(rows*np.sign(rows[np.arange(len(rows)),idx])[:,None],axis=0)


def tensors(m,rc,vc):
    v,p,_=charges(m,rc,vc)
    v=canonical(v);p=canonical(p)
    lower=np.linalg.cholesky(m).T
    a,b=PAIRS.T
    q=np.zeros((len(p),5,5));q[:,a,b]=p;q[:,b,a]=-p
    return v,lower@q@lower.T


class Candidate:
    def __init__(self,h,rng):
        self.base=np.linalg.cholesky(h).T;self.pools=[]
        for i,m in enumerate((h,np.linalg.inv(h))):
            v,p,_=charges(m,2.15,2.8);v=canonical(v);p=canonical(p)
            V=self.base if not i else np.linalg.inv(self.base.T)
            x=v@V.T;z=p@compound(V).T
            a,b=PAIRS.T
            Z=np.zeros((len(z),5,5));Z[:,a,b]=z;Z[:,b,a]=-z
            q=(x*x).sum(axis=1)
            choices=np.flatnonzero(q<=max(q.min()+.02,1.47))
            self.pools.append((x,Z,int(rng.choice(choices))))
        self.last=None

    def scale(self,x):
        log=np.r_[x[:4],-x[:4].sum()]
        di=np.exp(log);a,b=PAIRS.T
        U=np.eye(5);U[a,b]=x[4:14]
        return di[:,None]*U

    def values(self,x):
        if self.last is not None and np.array_equal(x,self.last):return self.cache
        C=self.scale(x);iv=np.linalg.inv(C);D=np.zeros((14,5,5))
        for k in range(4):D[k,k,k]=1;D[k,-1,-1]=-1
        for k,(i,j) in enumerate(PAIRS):
            D[4+k,i,:]=C[i,i]*iv[j]
        D=D.reshape(14,-1).T
        vals=[];jacs=[];marked=[];mder=[]
        for i,(v,z,im) in enumerate(self.pools):
            V=C if not i else iv.T;sg=1-2*i
            w=v@V.T;W=V@z@V.T
            a=np.einsum('ni,nj->nij',w,w);b=W@W.transpose(0,2,1)
            length=np.trace(a,axis1=1,axis2=2)
            ar=np.trace(b,axis1=1,axis2=2)/2
            da=2*sg*a.reshape(len(a),-1)@D
            db=2*sg*b.reshape(len(b),-1)@D
            vals.extend([length-39/32,ar-x[14],np.array([1.414125-length[im]])])
            jacs.extend([np.c_[da,np.zeros(len(a))],np.c_[db,-np.ones(len(b))],np.r_[-da[im],0.][None,:]])
            marked.append(length[im]);mder.append(da[im])
        vals.append(np.array([1.96-np.prod(marked)]))
        jacs.append(np.r_[-marked[1]*mder[0]-marked[0]*mder[1],0.][None,:])
        self.last=x.copy();self.cache=np.concatenate(vals),np.vstack(jacs)
        return self.cache


def search(h0,seed):
    rng=np.random.default_rng(seed);h,_=integer_reduce(h0)
    results=[]
    for _ in range(2):
        c=Candidate(h,rng)
        x=np.r_[np.zeros(14),1.6];obj=np.r_[np.zeros(14),-1]
        res=minimize(lambda z:obj@z,x,jac=lambda z:obj,method='SLSQP',
                     bounds=[(-.26,.26)]*14+[(1.1,1.8)],
                     constraints=[dict(type='ineq',fun=lambda z:c.values(z)[0],jac=lambda z:c.values(z)[1])],
                     options=dict(ftol=1.e-10,maxiter=100))
        if not res.success:break
        v=c.scale(res.x)@c.base;h=v.T@v
        ar=[];vs=[]
        for m in [h,np.linalg.inv(h)]:
            v,p,_=charges(m,1.65,2.)
            vs.append(float(((v@m)*v).sum(axis=1).min()))
            ar.append(float(np.sqrt(((p@compound(m))*p).sum(axis=1).min())))
        results.append(dict(area=min(ar),side_areas=ar,qs=vs,H=h.tolist(),steps=res.nit))
    return results


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--count',type=int,default=45)
    a=ap.parse_args();r=[v for v in map(json.loads,(DATA/'stratum_hessians.jsonl').read_text().splitlines()) if v['objective']=='Wilson']
    r.sort(key=lambda v:v['value'])
    out=[]
    for i in range(a.count):
        rr=r[i%len(r)];res=search(np.array(rr['H']),3690+i)
        if res:out.append(dict(start=rr['tag'],seed=3690+i,best=max(res,key=lambda v:v['area'])))
    (DATA/'candidate_area_pilot.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    for v in sorted(out,key=lambda v:-v['best']['area'])[:6]:print(v['start'],v['best']['area'],v['best']['qs'])
