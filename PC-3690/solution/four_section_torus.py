"""Pointwise comparison on the four-shear torus over a scaled D4 section."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
import gzip
import json
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb

from ambient import bounds
from area_affine import PREC, UPPER, MULT, fixed_packet, fixed_sum, weights_table
from flat_support import CONST, DATA, REF
from reduce_search import match_d

SCALE=4*PREC
TARGET=np.tile(REF,2)
BITS=np.array(list(product((0,1),repeat=4)))
BASE=np.eye(5);BASE[:4,3]=.5
BASIS=[BASE,np.linalg.inv(BASE).T]
INT=[np.rint(2*b).astype(np.int64) for b in BASIS]
DIR=DATA/'four_section_torus'
ROOT=np.array([[1.,0.,0.,0.,0.],[2.,.5,.5,.5,.5]])
RADIUS=51/256


class Section:
    def floating_metric(self,y,du):
        y=np.asarray(y);a=y[0];r=np.eye(5);diag=np.array([a]*4+[4./a**4])
        if du:r[4,:4]=-y[1:];diag=1./diag
        else:r[:4,4]=y[1:]
        v=r@BASIS[du]
        return v.T@(diag[:,None]*v)


@lru_cache(64)
def get_packet(point):
    return fixed_packet(Section(),point,6.5,2.85)


def coeff(raw,at):
    T=np.empty((4,2,5,5),np.int64);cs=np.zeros(4,np.int64);tab=weights_table()
    for du in (0,1):
        gram=Section().floating_metric(at,du)[UPPER]*MULT
        coef=np.zeros((4,15),np.int64)
        for p in (1,2):
            for o in (0,1):
                N=2*(p-1)+(du^o);a,b=fixed_sum(*raw[2*du+p-1],gram,tab,N);sl=slice(2*o,2*o+2)
                assert int(a.max())+int(cs.max())<2**58 and int(abs(coef).max())+int(abs(b).max())<2**58
                coef[sl]+=b;cs[sl]+=a
        A=np.empty((4,5,5),np.int64);A[:,UPPER[0],UPPER[1]]=A[:,UPPER[1],UPPER[0]]=coef
        W=INT[du]
        assert 25*int(abs(W).max())**2*int(abs(A).max())<2**61
        T[:,du]=W@A@W.T
    C=4*cs+np.tile(np.floor(CONST*SCALE).astype(np.int64),2)
    return C,T


def support_terms(T):
    n=len(T);m=np.zeros((n,4,16))
    # First three coordinates encode the constant, four linear and ten quadratic monomials.
    m[:,0,0]=np.trace(T[:,0,:4,:4],axis1=1,axis2=2);m[:,0,1:5]=2*T[:,0,:4,4]
    m[:,1,0]=T[:,0,4,4];m[:,2,0]=np.trace(T[:,1,:4,:4],axis1=1,axis2=2)
    m[:,3,0]=T[:,1,4,4];m[:,3,1:5]=-2*T[:,1,:4,4]
    k=5
    for i in range(4):
        for j in range(i,4):
            if i==j:m[:,0,k]=T[:,0,4,4]
            m[:,3,k]=(1+int(i!=j))*T[:,1,i,j];k+=1
    return m


def maxima(P,lo,hi):
    X=lo[1:]+BITS*(hi[1:]-lo[1:]);M=np.ones((16,16));M[:,1:5]=X;k=5
    for i in range(4):
        for j in range(i,4):M[:,k]=X[:,i]*X[:,j];k+=1
    E=P@M.T
    a=np.array([lo[0],hi[0]]);W=np.array([a,4/a**4,1/a,a**4/4]).T
    return (W@E).max(axis=(1,2))+2.e-9


def mark(m,y):
    for du in (0,1):
        H=Section().floating_metric(y,du);P=np.rint(H*4**.2).astype(np.int64);key=(du,tuple(P.flat))
        if key in m or np.max(abs(H*4**.2-P))>.46:continue
        J=sp.Matrix(P)
        if J.det()!=4 or not J.is_positive_definite:continue
        u,_=match_d(P*4**(-.2),False)
        if u is None:continue
        Ts=[]
        for side in (0,1):
            Q=J.inv() if side==du else J
            n=4**(.2 if side==du else -.2)
            b=BASIS[side];Ts.append(n*(b@np.array(Q,float)@b.T))
        desc=dict(dual=du,raw=P.tolist(),basis=u.tolist())
        m[key]=desc,support_terms(np.array(Ts)[None])


def halves(lo,hi):
    width=(hi-lo)*np.array([2.25,1.,1.,1.,1.]);j=width.argmax();mid=(lo[j]+hi[j])/2
    a=hi.copy();b=lo.copy();a[j]=mid;b[j]=mid;return (lo,a),(b,hi)


def work(prefix,cap,save,tube=False):
    target=np.tile([68.919,26.260],2) if tube else TARGET
    radius=.5 if tube else RADIUS
    folder=DIR.with_name(DIR.name+'_tube') if tube else DIR
    marks={};rows=[];supports=[];totals=Counter();t0=perf_counter();nodes=0
    inputs=[v.copy() for v in ROOT]
    for c in prefix:inputs=halves(*inputs)[int(c)]
    def visit(l,h,path,support=None,packet_center=None,packet_width=1.e10,sd=-100):
        nonlocal nodes
        nodes+=1
        def leaf(*k):totals[k[0]]+=1;rows.append([path,*k])
        if nodes>cap:raise RuntimeError(('pilot cap',nodes,path,dict(totals)))
        # Exact dyadic order and nearest half-shift bounds.
        for i in range(1,4):
            if l[i]>h[i+1]:leaf('order',i);return
        if sum(l[1:])>1:leaf('sum');return
        if marks:
            for j,(_,P) in enumerate(marks.values()):
                q=maxima(P,l,h)[0]-10.
                if q<radius**2:leaf('D',j,float(q));return
        if support is not None:
            j,c,t=support;res=c-maxima(t,l,h)
            if np.all(res>target):leaf('value',j,res.tolist());return
        mid=(l+h)/2;wid=max(h-l)
        if wid<.21:mark(marks,mid)
        if wid<.53 and (support is None or len(path)-sd>=2):
            if packet_center is None or wid<.44*packet_width:
                packet_center=tuple(mid);packet_width=wid
            C,T=coeff(get_packet(packet_center),mid)
            j=len(supports);P=support_terms(T.astype(float)/SCALE);c=C.astype(float)/SCALE
            supports.append(dict(center=list(packet_center),at=mid.tolist(),c=C.tolist(),T=T.tolist()))
            support=(j,c,P);sd=len(path);res=c-maxima(P,l,h)
            if np.all(res>target):leaf('value',j,res.tolist());return
        if len(path)>=65:
            raise RuntimeError(('open',prefix,path,l.tolist(),h.tolist(),res.tolist()))
        for i,(ll,hh) in enumerate(halves(l,h)):
            visit(ll,hh,path+str(i),support,packet_center,packet_width,sd)
    visit(*inputs,prefix)
    # Only witnesses actually used at a terminal node are part of the replay.
    used=sorted({r[2] for r in rows if r[1]=='value'});ids={v:j for j,v in enumerate(used)}
    for r in rows:
        if r[1]=='value':r[2]=ids[r[2]]
    out=dict(prefix=prefix,tube=tube,nodes=nodes,stats=dict(totals),seconds=perf_counter()-t0,marks=[v[0] for v in marks.values()],
             supports=[supports[j] for j in used],leaves=rows)
    if save:
        folder.mkdir(exist_ok=True);path=folder/f'tree_{prefix or "root"}.json.gz'
        with gzip.open(path,'wt') as f:json.dump(out,f,separators=(',',':'))
    print(prefix,nodes,len(used),dict(totals),out['seconds'],flush=True)
    return out


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor,as_completed
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=0);p.add_argument('--codes',nargs='*')
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--cap',type=int,default=3000000);p.add_argument('--save',action='store_true');p.add_argument('--tube',action='store_true');args=p.parse_args()
    codes=args.codes if args.codes else [''.join(s) for s in product('01',repeat=args.depth)]
    folder=DIR.with_name(DIR.name+'_tube') if args.tube else DIR
    with ProcessPoolExecutor(args.jobs) as pool:
        items=[pool.submit(work,path,args.cap,args.save,args.tube) for path in codes if not (args.save and (folder/f'tree_{path or "root"}.json.gz').exists())]
        for f in as_completed(items):f.result()
