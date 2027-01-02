"""Taylor coefficients at the two A extensions in the 15 edges of a six-vertex simplex."""
from argparse import ArgumentParser
from collections import Counter
import ctypes
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import comb, factorial, prod
from pathlib import Path
from time import perf_counter

from flint import arb, ctx
import numpy as np

from ambient import am, bounds
from box_charges import enumerate_box
from certify import ceil_upper, lattices, X4, X5
from d_balls import kernels
from radial_polynomials import partitions
from saddle_cubic import physical

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'data/extension_local'
NAMES=('A5plus2','A5plus3')
EDGES=tuple(combinations(range(6),2))
ACTION=np.array([[EDGES.index(tuple(sorted((p[i],p[j])))) for i,j in EDGES]
                 for p in permutations(range(6))],dtype=np.int16)
LP=ctypes.c_int64
IP=np.ctypeslib.ndpointer(np.int64,flags='C_CONTIGUOUS')
DP=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')


def blade(T,p):
    if p==1:return np.array(T,dtype=np.int64,copy=True,order='C')
    return np.array([[int(j==l)*T[i,k]-int(j==k)*T[i,l]-int(i==l)*T[j,k]+int(i==k)*T[j,l]
                      for k,l in EDGES] for i,j in EDGES],dtype=np.int64)


@lru_cache(None)
def orbits(n):
    table={};counts={}
    if n==0:return {():()}, {():1}
    for word in combinations_with_replacement(range(len(EDGES)),n):
        if word in table:continue
        orbit=set(map(tuple,np.sort(ACTION[:,word],axis=1).tolist()))
        assert min(orbit)==word
        table.update(dict.fromkeys(orbit,word));counts[word]=len(orbit)
    assert len(table)==comb(14+n,n)
    return table,counts


def packet(vc,rc):
    result=[]
    for name in NAMES:
        b=lattices()[name];g=b.T*b;sc=arb(int(g.det())).root(5)**-1
        U,rows=enumerate_box(am(g)*sc,vc+1,rc+1)
        raw=np.array(b,dtype=np.int64)
        assert 5*int(abs(raw).max())*int(abs(U).max())<2**24
        frame=raw@U
        for p,(vec,w) in enumerate(rows,1):
            a=physical(p,frame)
            assert a.shape[1]*int(abs(vec).max())*int(abs(a).max())<2**24
            v=vec@a.T
            norms=(v*v).sum(axis=1)
            cut=ceil_upper((arb(vc) if p==1 else arb(rc)**2)/sc**p)
            assert cut*sc**p < (arb(vc+1) if p==1 else arb(rc+1)**2)
            take=norms<=cut;v=v[take];w=w[take]
            keys,index=np.unique(norms[take],return_inverse=True)
            assert len(v)<2**36 and int(w.max())<2**28
            result.append((name,p,sc**p,keys,index,v,w,cut))
    return result


def scaled_tangent(word):
    # Fifteen times the trace-free projection of the graph Laplacian.
    A=len(word)*(np.ones((6,6),np.int64)-6*np.eye(6,dtype=np.int64))
    for h in word:
        i,j=EDGES[h]
        A[i,i]+=15;A[j,j]+=15;A[i,j]-=15;A[j,i]-=15
    assert np.all(A.sum(axis=1)==0) and A.trace()==0
    return A


class Taylor:
    def __init__(self,n,pack):
        self.n=n
        self.function=ctypes.CDLL(str(ROOT.parent/'.build/extension_moments.so')).shell_jets
        self.function.restype=None
        self.function.argtypes=[LP]*6+[IP]*5+[DP,DP]
        pa=partitions(n)
        self.rows=np.array([list(a)+[0]*(n-len(a)) for a,c in pa],np.int64)
        self.slots=[]
        for name,p,scale,keys,idx,v,w,_ in pack:
            coeff=[]
            for center in NAMES:
                du=name!=center
                types=([(1,arb(-1)/4 if du else arb(1)),
                        (1.5,arb(1) if du else arb(-1)/4)] if p==1 else [(4 if du else -1,arb(1))])
                shells=[]
                for k in keys:
                    deriv=[arb(0) for _ in range(n+1)]
                    for u,a in types:
                        for j,d in enumerate(kernels(scale*int(k),u,p,n)):deriv[j]+=a*d*(-1)**j
                    shells.append([deriv[len(a)]*scale**len(a)*b*(-1 if du else 1)**n/
                                   (15**n*factorial(n)*X4*X5) for a,b in pa])
                coeff.append(shells)
            self.slots.append((p,len(keys),v,w,idx,coeff))

    @lru_cache(None)
    def at(self,word):
        S=scaled_tangent(word);res=[arb(0),arb(0)]
        for p,nk,v,w,idx,coeff in self.slots:
            A=blade(S,p);g=int(np.gcd.reduce(abs(A).ravel())) or 1
            A//=g
            K=max(1,int(abs(A).sum(axis=1).max()));d=v.shape[1];H=d*int(abs(v).max())**2
            assert H*K**self.n<2**125 and len(v)*int(w.max())*(H*K)**self.n<2**900
            total=np.zeros((len(self.rows),nk));mass=np.zeros_like(total)
            arrays=[np.ascontiguousarray(x,dtype=np.int64) for x in (v,w,idx,A,self.rows)]
            self.function(int(H*K**self.n>=2**62),len(v),d,self.n,nk,len(self.rows),*arrays,total,mass)
            guard=2*(len(v)+self.n+4)*2.**-52
            for k in range(nk):
                moments=[arb(a,np.nextafter(guard*b,np.inf)) for a,b in zip(total[:,k],mass[:,k])]
                for j in (0,1):
                    res[j]+=g**self.n*sum(x*y for x,y in zip(moments,coeff[j][k]))
        return res


def make(n,pk,vc,rc):
    begin=perf_counter();model=Taylor(n,pk);rows=[]
    for word,count in orbits(n)[1].items():
        labels,sizes=zip(*sorted(Counter(word).items()));co=Counter()
        for a in product(*(range(b+1) for b in sizes)):
            degree=sum(a)
            if degree:
                w=tuple(i for i,v in zip(labels,a) for _ in range(v))
                co[orbits(degree)[0][w]]+=(-1)**(n-degree)*prod(comb(b,v) for b,v in zip(sizes,a))
        val=[arb(0),arb(0)]
        for k,h in co.items():
            if h:
                for j,v in enumerate(model.at(k)):val[j]+=h*v
        den=prod(factorial(b) for b in sizes)
        rows.append(dict(word=word,count=count,coeff=[bounds(v/den) for v in val]))
        if len(rows)%100==0:print(n,len(rows),round(perf_counter()-begin,1),flush=True)
    record=dict(degree=n,vector=vc,area=rc,cuts=[v[-1] for v in pk],orbits=rows)
    path=OUT/f'tensor_{n}.json';temp=path.with_suffix('.pending')
    temp.write_text(json.dumps(record,separators=(',',':'))+'\n');temp.replace(path)
    print('done',n,len(rows),model.at.cache_info().currsize,round(perf_counter()-begin,1),flush=True)
    model.at.cache_clear()


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('orders',nargs='+',type=int)
    ap.add_argument('--vector',type=int,default=12);ap.add_argument('--area',type=float,default=5.)
    args=ap.parse_args();ctx.prec=176;OUT.mkdir(exist_ok=True)
    pack=packet(args.vector,args.area)
    for deg in args.orders:make(deg,pack,args.vector,args.area)
