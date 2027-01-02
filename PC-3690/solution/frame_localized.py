"""Bernstein tests weighted by nonnegative simplex coordinates."""
import argparse
from functools import lru_cache
from itertools import combinations_with_replacement,product
import json
from math import comb,factorial
from time import perf_counter

import numpy as np

from frame_bernstein import DEG, OFF, controls, indices, raw_domain, scale_factors, entries
from frame_poly_search import Charges,DATA,REF,geometry,scale_pair,simplex_lp


@lru_cache(2)
def mappings(n,degree,order):
    seq=indices(n,degree)[-1]
    lower={tuple(v):i for i,v in enumerate(indices(n,degree-order)[-1])}
    keys=list(combinations_with_replacement(range(n),order));lookup={t:i for i,t in enumerate(keys)}
    out=[([],[],[]) for k in keys]
    for i,arr in enumerate(seq):
        counts=np.bincount(arr,minlength=n)
        vals=np.flatnonzero(counts)
        for t in combinations_with_replacement(vals,order):
            x=counts.copy();w=1
            for k,j in enumerate(t):
                w*=int(x[j])/(degree-k);x[j]-=1
            if w==0:continue
            r=tuple(np.repeat(np.arange(n),x));rr,cc,ww=out[lookup[t]]
            rr.append(i);cc.append(lower[r]);ww.append(w)
    return {k:(np.array(i),np.array(j),np.array(w)) for k,(i,j,w) in zip(keys,out)}


class Control:
    def __init__(self,V,degree,lo,hi,maxord):
        self.n=len(V);self.m=degree;self.sf=scale_factors(lo,hi);self.count=len(indices(self.n,self.m)[-1])
        self.co=[];self.maps=[None]
        for order in range(maxord+1):
            c,d=controls(V,degree=degree-order)
            self.co.append(c/d)
            if order:self.maps.append(mappings(self.n,degree,order))

    def values(self,feature,key=()):
        order=len(key);c=self.co[order];ncol=c.shape[1]
        assert not np.any(feature[ncol:])
        cur=(c@(self.sf[:,DEG[:ncol]]*feature[:ncol]).T).T
        if not order:return cur.reshape(-1)
        result=np.zeros((6,self.count))
        rr,kk,w=self.maps[order][key];result[:,rr]=cur[:,kk]*w[None,:]
        return result.reshape(-1)

    def averages(self,ids,weights):
        i,s=ids%self.count,ids//self.count
        sparse=np.zeros((6,self.count));sparse[s,i]=weights
        for order,c in enumerate(self.co):
            for key,mapping in ([((),None)] if not order else self.maps[order].items()):
                if order:
                    rr,kk,w=mapping
                    row,non=np.where(sparse[:,rr]!=0)
                    if not len(row):continue
                    ww=sparse[row,rr[non]]*w[non];j=kk[non]
                else:row=s;ww=weights;j=i
                total=ww.sum()
                if total<1.e-8:continue
                x=np.zeros(len(DEG));ncol=c.shape[1]
                x[:ncol]=np.sum(ww[:,None]*c[j]*self.sf[row[:,None],DEG[:ncol]]/total,axis=0)
                yield key,total,x


def run(index,full,scale,degree,rounds,obj,rev,order,subpath=''):
    start=perf_counter();V=raw_domain(index,full)
    if subpath:
        raise ValueError('initial charts only')
    n=Control(V,degree,*scale,order)
    bank=Charges([np.eye(5),V.mean(axis=0)/12],8.5,3.8);gnames,geo=geometry()
    base=geo.copy();names=list(gnames);keyed={((),k) for k in gnames}
    for X in [np.eye(5),scale_pair(V.mean(axis=0)/12)]:
        base=np.vstack([base,bank.tangent(entries(X),rev,obj)]);names.append('energy')
    C=np.stack([n.values(t) for t in base],axis=1);logs=[];active=None
    for it in range(rounds):
        z=simplex_lp(C,active);active=z['active'];st=dict(separated=z['separated'],margin=z['margin'],active=len(active),columns=C.shape[1]);logs.append(st)
        if z['separated'] is not False:break
        todo=[];lowest=1.e9;peak=0
        for key,mass,x in n.averages(z['ids'],z['weights']):
            has_det=degree-len(key)>=5
            vals=geo@x
            for j in np.argsort(vals)[:6]:
                if vals[j]>=-5.e-7:break
                if not has_det and geo[j,-1]!=0:continue
                if (key,gnames[j]) in keyed:continue
                todo.append((min(1.,mass*30)*(-vals[j]),key,gnames[j],geo[j]))
            for j,v in enumerate(bank.bad_lengths(x,limit=3)):
                if degree-len(key)<4 and np.any(v[OFF[4]:]):continue
                label='length'+str(np.round(v,5).tobytes())
                if (key,label) not in keyed:todo.append((min(1,mass*30)*float(-v@x),key,label,v))
            if degree-len(key)>=4:
                v=bank.tangent(x,rev,obj);deficit=-float(v@x)
                lowest=min(lowest,REF[obj]+deficit);peak=max(peak,deficit)
                if deficit>5e-7:
                    todo.append((min(1.,mass*30)*deficit,key,'energy'+str(it),v))
        st.update(least=lowest,peak=peak,candidates=len(todo))
        todo.sort(key=lambda x:-x[0]);new=[]
        for score,key,label,v in todo[:36]:
            if (key,label) in keyed:continue
            keyed.add((key,label));new.append(n.values(v,key))
        if not new:break
        C=np.column_stack([C,*new])
    return dict(index=index,full=full,scale=scale,degree=degree,orientation=rev,objective=obj,order=order,
                timed=perf_counter()-start,rounds=logs)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--index',nargs='+',type=int,default=[0]);p.add_argument('--degree',type=int,default=5)
    p.add_argument('--scale',nargs=2,type=float,default=[1.05,1.075]);p.add_argument('--full',action='store_true')
    p.add_argument('--objective',type=int,default=1);p.add_argument('--reverse',type=int,default=0)
    p.add_argument('--rounds',type=int,default=25);p.add_argument('--order',type=int,default=1);a=p.parse_args()
    for i in a.index:
        r=run(i,a.full,a.scale,a.degree,a.rounds,a.objective,a.reverse,a.order)
        out=DATA/'frame_poly_pilots';out.mkdir(exist_ok=True)
        tag=f'local_{i}_{int(a.full)}_{a.degree}_{a.order}_{a.scale[0]:g}_{a.scale[1]:g}_{a.reverse}_{a.objective}'
        (out/(tag+'.json')).write_text(json.dumps(r)+'\n')
        print(tag,r['rounds'][-1],len(r['rounds']),round(r['timed'],3),flush=True)
