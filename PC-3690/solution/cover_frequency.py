"""Propose and verify a four-gap cover using the Fourier-mode lattice bound."""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from itertools import product
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np
from flint import arb, ctx
from numba import njit

from ambient import bounds
from compact_stationary import HIGH, LOG_D2, LOW, extreme, subdivide
from certify import PI, X2, X4, X5
from flat_support import DATA
from frequency_faces import FrequencyFace, mode_sum, supports

TH = ['.65','.77','.48','.86','.93','.35']
ZE = [8,3,1]
FOLDER = DATA / 'frequency_cover'


@njit(cache=True)
def fast_loss(ratios, maskset, amplitudes):
    best = 1.e300
    choice=0
    tlist=np.array([.65,.77,.48,.86,.93,.35])
    for row in range(len(amplitudes)):
        rr=ratios*amplitudes[row]
        agg=np.zeros(len(tlist))
        for s in range(len(maskset)):
            sq=rr[maskset[s]]
            d=sqrt(np.sum(sq*sq))
            u=2*pi*tlist*d
            v=2**len(sq)*np.exp(-u)
            for x in sq:
                v/=(-np.expm1(-2*pi*tlist*x*x/d))
            agg+=v
        for j,t in enumerate(tlist):
            z=3*(1+t*t)/(1-t*t)**4*agg[j]
            if z<best:
                best=z;choice=6*row+j
    return best,choice


def arrays(group):
    ids=[];cs=[];ls=[]
    for i,(c,es) in enumerate(group):
        cs.append(float(c.upper()))
        for e in es:
            ids.append(i);ls.append([float(t) for t in e])
    return np.array(cs),np.array(ids),np.array(ls)


class FastFace:
    def __init__(self,k):
        self.f=FrequencyFace(k)
        self.upper=[arrays(g) for g in self.f.positive]
        self.lower=[]
        for gs,us in zip(self.f.target,self.f.uniform):
            self.lower.append(([float(c.lower()) for c,es in gs],np.array([list(map(float,es[0])) for c,es in gs]),
                               [float(c.lower()) for c,es in us],np.array([list(map(float,es)) for c,es in us])))
        self.alpha=max(abs(2*k*p/5-2*j) for p in range(1,5) for j in range(max(0,p-5+k),min(k,p)+1))
        self.k=k
        self.mask=np.array([[x in s for x in range(k*(5-k))] for s in supports(k*(5-k))])
        self.amplitudes=np.array([[1.]*(k*(5-k))] if k in (1,4) else
                                 [[sqrt((z if (i==0 if k==2 else j==4) else 16-z)/16)
                                   for i in range(k) for j in range(k,5)] for z in ZE])
        self.fr=np.array([[int(i<=m<j) for m in range(4)] for i in range(k) for j in range(k,5)])
        self.vfac=float((2*arb(6).zeta()/PI**3).mid())
        self.pfac=float((48*arb(6).zeta()*arb(5).zeta()/(2*PI)**5).mid())
        self.x4,self.x5,self.x2=map(float,(X4.mid(),X5.mid(),X2.mid()))
    def evaluate(self,l,h):
        up=[]
        for c,ix,lin in self.upper:
            z=np.maximum(l*lin,h*lin).sum(axis=1)
            v=np.full(len(c),-10000.)
            np.maximum.at(v,ix,z)
            up.append(c@np.exp(v))
        lbs=[]
        for c,mat,u,lin in self.lower:
            lbs.append(np.maximum(c*np.exp(np.minimum(l*mat,h*mat).sum(axis=1)),
                                  u*np.exp(np.minimum(l*lin,h*lin).sum(axis=1))).sum())
        vm=self.vfac*(up[0]+up[1]);pm=self.pfac*(up[2]+up[3])
        loss,choice=fast_loss(np.exp(self.fr@l),self.mask,self.amplitudes)
        loss*=self.alpha
        e1=lbs[0]-(self.k/5+loss*vm)/self.x5
        e3=lbs[1]-([3,6,4,2][self.k-1]*self.x2/5+loss*(1.25*vm+pm))/(self.x4*self.x5)
        return min(e1,e3),choice,[e1,e3]


@lru_cache(1)
def faces():
    return [FastFace(k) for k in range(1,5)]


def log_bounds(l,h):
    v=np.array(LOG_D2,dtype=float)
    return np.array([np.min([v*l,v*h],axis=0).sum(axis=1),
                     np.max([v*l,v*h],axis=0).sum(axis=1)])


def systoles(l,h):
    lo,hi=log_bounds(l,h)
    return np.exp(lo[0]),np.exp(-hi.max())


def branch(l,h):
    j=int(np.argmax(h-l));m=(h[j]+l[j])/2
    b=h.copy();b[j]=m;a=l.copy();a[j]=m
    return (l,b),(a,h)


def domain(prefix):
    l=np.full(4,LOW);h=np.full(4,HIGH)
    for ch in prefix:l,h=branch(l,h)[int(ch)]
    return l,h


def trial(m,seed):
    F=faces();rng=np.random.default_rng(seed)
    worst=[2.,None];n=0
    for g in rng.uniform(-.144,1.5,(m,4)):
        q=systoles(g,g)
        if min(q)>.26:continue
        vals = [z.evaluate(g,g) for z in F]
        if max(v[0] for v in vals)<=0:
            n+=1
            if min(q)<worst[0]:
                worst=[min(q),[g.tolist(),q,[v[-1] for v in vals]]]
    return n,worst


def produce(prefix,target,depth,path):
    F=faces();todo=[('',*domain(prefix))];completed=[];remaining=[]
    while todo:
        code,l,h=todo.pop()
        q=systoles(l,h)
        if min(q)>target+1.e-9:
            completed.append([code,-1]);continue
        order=np.argsort(-(h+l))
        winner=None
        for k in order:
            v,choice,vals=F[k].evaluate(l,h)
            if v>1.e-6:
                winner=[code,int(k),int(choice)];break
        if winner is not None:
            completed.append(winner);continue
        if len(prefix+code)>=depth:
            remaining.append([code,q,[l.tolist(),h.tolist()]]);continue
        # An interior point below the desired systole, with no valid contour
        # derivative, is already an obstruction to this proof on this cell.
        m=(l+h)/2
        if min(systoles(m,m))<target and max(f.evaluate(m,m)[0] for f in F)<=0:
            remaining.append([code,systoles(m,m),m.tolist()]);continue
        for i,(a,b) in enumerate(branch(l,h)):
            todo.append((code+str(i),a,b))
    r=dict(prefix=prefix,target=target,complete=completed,unresolved=remaining)
    with gzip.open(path/f'{prefix}.json.gz','wt') as fp:json.dump(r,fp,separators=(',',':'))
    return prefix,len(completed),len(remaining)


def check_file(path):
    ctx.prec=168
    with gzip.open(path,'rt') as fp:r=json.load(fp)
    assert not r['unresolved']
    p=r['prefix'];target=arb(r['target']);F=faces()
    leaves={s[0]:s[1:] for s in r['complete']};assert len(leaves)==len(r['complete'])
    counts=[0]*5;least=1.e90
    def visit(code,l,h):
        nonlocal least
        if code not in leaves:
            assert len(code)<45
            for i,(a,b) in enumerate(branch(l,h)):visit(code+str(i),a,b)
            return
        pars=leaves.pop(code);k=pars[0];box=list(zip(l,h))
        if k==-1:
            assert extreme(LOG_D2[0],box,False).exp()>target
            assert (-max(extreme(v,box,True).upper() for v in LOG_D2)).exp()>target
        else:
            f=F[k].f;lower,vm,pm=f.quantities(box);row,j=divmod(pars[1],6)
            rad=f.frequencies(box)[row];t=arb(TH[j])
            alpha=max(abs(arb(2*(k+1)*p)/5-2*i).upper() for p in range(1,5)
                      for i in range(max(0,p-5+(k+1)),min(k+1,p)+1))
            loss=3*alpha*(1+t*t)/(1-t*t)**4*mode_sum(rad,t)
            e1=lower[0]-(arb(k+1)/5+loss*vm)/X5
            e3=lower[1]-(arb([3,6,4,2][k])*X2/5+loss*(5*vm/4+pm))/(X4*X5)
            a=min(bounds(e1)[0],bounds(e3)[0]);assert a>0,(p,code,k,pars[1],a,F[k].evaluate(l,h),f.test_frequency(box,False))
            least=min(least,a)
        counts[k+1]+=1
    visit('',*domain(p));assert not leaves
    return p,counts,least


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--sample',type=int,default=0)
    a.add_argument('--target',type=float,default=.15625);a.add_argument('--depth',type=int,default=36)
    a.add_argument('--jobs',type=int,default=4);a.add_argument('--prefix',type=int,default=5)
    a.add_argument('--check',action='store_true');a.add_argument('--only',type=str,nargs='*')
    z=a.parse_args();folder=FOLDER/str(z.target);folder.mkdir(parents=True,exist_ok=True)
    if z.sample:
        print(trial(z.sample,70913))
    else:
        paths=z.only if z.only else [''.join(t) for t in product('01',repeat=z.prefix)]
        with ProcessPoolExecutor(z.jobs) as pool:
            if z.check:tasks=[pool.submit(check_file,folder/f'{p}.json.gz') for p in paths]
            else:tasks=[pool.submit(produce,p,z.target,z.depth,folder) for p in paths]
            rows=[]
            for t in as_completed(tasks):
                y=t.result();print(y,flush=True);rows.append(y)
        if z.check:
            (folder/'replay.json').write_text(json.dumps(sorted(rows))+'\n')
