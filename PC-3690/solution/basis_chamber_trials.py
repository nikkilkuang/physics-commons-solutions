"""Time projective comparisons across pulling simplices of a well-rounded chamber."""
import argparse
import json
from functools import lru_cache
from itertools import product
from time import perf_counter

import numpy as np
from numba import njit

from area_affine import coefficients,packet
from basis_chamber_packet import EDGE,OUT,TRI,WEIGHTS,matrices,unpack
from contact_cover import Metric
from flat_support import REF
from frame_projective_cover import game

A=39/32
B=11313/8000
P=151/128
SCALE=[1/B,1/A]
PAIRS=[tuple(t) for t in EDGE.T]


def vector_bank():
    return np.array([v for v in product((-1,0,1),repeat=5) if any(v) and next(n for n in v if n)>0])


class Pull:
    def __init__(self,verts,walls):
        self.m=(1<<len(verts))-1
        self.walls=walls

    @lru_cache(200000)
    def children(self,m,d):
        if m.bit_count()==d+1:return (-1,[])
        wall=sorted({m&w for w in self.walls}-{m,0},key=int.bit_count,reverse=True)
        facets=[]
        for w in wall:
            if not any(w&z==w for z in facets):facets.append(w)
        pairs=[(f,f.bit_count()) for f in facets]
        g=m;best=-1;a=-1
        while g:
            bit=g&-g;g-=bit;j=bit.bit_length()-1
            c=sum(v for f,v in pairs if f&bit)
            if c>best:best=c;a=j
        return a,[f for f in facets if not (f>>a)&1]

    @lru_cache(200000)
    def size(self,m,d):
        a,k=self.children(m,d)
        if a<0:return 1
        return sum(self.size(f,d-1) for f in k)

    def one(self,i):
        m=self.m;d=10;verts=[]
        while True:
            a,fs=self.children(m,d)
            if a<0:
                while m:
                    b=m&-m;m-=b;verts.append(b.bit_length()-1)
                return verts
            verts.append(a)
            for f in fs:
                n=self.size(f,d-1)
                if i<n:
                    m=f;d-=1;break
                i-=n
            else:raise IndexError(i)


def supports(i,n_probes):
    out=OUT/f'support_bank_{i:02d}_{n_probes}.npz'
    if out.exists():
        with np.load(out) as f:return f['coords'],f['offset'],f['slope']
    V=matrices(i)[0];J=np.linalg.inv(V);g=np.linalg.det(V)**.2
    vec=vector_bank();du=np.einsum('ki,nij,kj->nk',vec,J,vec).min(1)
    by=np.argsort(abs(1/g-1.325)+abs(g*du-1.325));rng=np.random.default_rng([5027,i,n_probes])
    ix=by[:n_probes//2]
    stack=list(V[ix])
    for j in range(n_probes-len(ix)):
        d=rng.choice(len(V),int(rng.integers(2,7)),replace=False)
        v=V[d]
        anchors=V[rng.choice(by[:min(180,len(V))])]
        stack.append(.52*anchors+.48*np.einsum('s,sij->ij',rng.dirichlet(np.full(len(v),.7)),v))
    cs=[];sl=[];metric=Metric()
    for v in stack:
        h=v/np.linalg.det(v)**.2
        c=[];t=[]
        for d in range(2):
            q,T=coefficients(metric,packet(metric,h,8.,3.65),h)
            c.extend((q-REF)/[3.,1.]);t.extend((T if d==0 else T[:,::-1])/np.array([3.,1.])[:,None,None,None])
            h=np.linalg.inv(h)
        cs.append(c);sl.append(t)
    Q=np.array(cs);T=np.array(sl)
    np.savez_compressed(out,coords=np.array(stack),offset=Q,slope=T)
    return np.array(stack),Q,T


def prep(i,sup):
    V=matrices(i)[0];d=np.load(OUT/f'packet_{i:02d}.npz')
    C=unpack(d['grams']).astype(float)
    C=C/np.linalg.det(C)[:,None,None]**.2
    X=np.linalg.inv(C)
    v=vector_bank()
    # Every reciprocal shortest vector has coordinates of magnitude at most one.
    vs=np.einsum('ai,aj->aij',v,v).astype(float)
    J=np.linalg.inv(V)
    cover=(vs.reshape(-1,25)@J.reshape(-1,25).T).min(1)<2.55
    vs=vs[cover]
    _,cs,ts=supports(i,sup)
    return C.reshape(-1,25),X.reshape(-1,25),d['levels'],vs.reshape(-1,25),cs,ts.reshape(len(cs),4,2,25)


@njit(cache=True)
def geometry(V,J,g,C,U,level,dual):
    D=V.shape[0];nc=len(C);nz=len(dual)
    V=V.reshape(D,25);J=J.reshape(D,25)
    rows=np.zeros((nc+nz+2+D,D))
    a=C@J.T;b=U@V.T
    for i in range(nc):
        for k in range(D):rows[i,k]=level[i]/a[i,k]-b[i,k]
    n0=nc+nz;up=g[:,None]/5*(J@V.T)
    low=max(g.min(),1/B);hi=1/A
    for j in range(D):hi=min(hi,up[j].max())
    if hi<low-1.e-9:return rows,low,hi
    # The best whole-simplex upper tangent suffices for the basic inverse cuts.
    du=dual@J.T
    for i in range(nz):
        for k in range(D):rows[nc+i,k]=A/du[i,k]-hi
    for k in range(D):
        rows[n0,k]=g[k]-1/A
        rows[n0+1,k]=1/B-hi
        for a in range(D):rows[n0+2+a,k]=1/B-up[a,k]
    return rows,low,hi


@njit(cache=True)
def energy_rows(V,J,c,T,low,hi):
    n=len(V);out=np.empty((len(c),n))
    for i in range(len(c)):
        for j in range(n):
            best=np.inf
            for k in range(4):
                x=T[i,k,0]@V[j];y=T[i,k,1]@J[j]
                for t in (low,hi):best=min(best,c[i,k]-x/t-t*y)
            out[i,j]=best
    return out


@njit(cache=True)
def exclude(rows):
    n=rows.shape[1]
    choice=np.empty(len(rows),np.int64);how=0
    for k in range(len(rows)):
        m=rows[k].min()
        if m>1.e-7:return True
        if rows[k].max()>1.e-8:choice[how]=k;how+=1
    if how<2:return False
    arr=np.ascontiguousarray(rows[choice[:how]])
    if how>48:
        score=np.zeros(how)
        for k in range(how):
            a=arr[k].min();b=arr[k].max()
            score[k]=-a/(b-a+1.e-100)
        arr=np.ascontiguousarray(arr[np.argsort(score)[:48]])
    ww,_,_=game(arr,n)
    return (ww@arr).min()>1.e-7


@njit(cache=True)
def classify(V,C,U,K,du,cs,T):
    V=V.reshape(-1,5,5);J=np.empty_like(V);g=np.empty(len(V))
    for i in range(len(V)):
        J[i]=np.linalg.inv(V[i]);g[i]=np.linalg.det(V[i])**.2
    rows,lo,hi=geometry(V,J,g,C,U,K,du)
    if hi<lo-1.e-9:return 1
    if exclude(rows):return 2
    val=energy_rows(V.reshape(-1,25),J.reshape(-1,25),cs,T,lo,hi)
    if exclude(np.concatenate((rows,val),axis=0)):return 3
    return 0


def run(i,n,depth,sup):
    t=perf_counter()
    V,r,pts,walls=matrices(i);pull=Pull(pts,walls);total=pull.size(pull.m,10)
    Cs=prep(i,sup);rng=np.random.default_rng([3690,50,17,i])
    selected=np.sort(rng.choice(total,min(n,total),replace=False))
    counts=[0,0,0,0];records=[];nn=0
    for j,ind in enumerate(selected):
        ids=pull.one(int(ind));probe=V[ids];todo=[(probe,0)];sub=[0,0,0,0]
        while todo:
            vs,d=todo.pop();nn+=1
            raw=classify(vs,*Cs)
            if raw or d>=depth:counts[raw]+=1;sub[raw]+=1;continue
            ff=vs.reshape(len(vs),-1);diff=((ff[:,None]-ff[None,:])**2).sum(2)
            a,b=np.unravel_index(diff.argmax(),diff.shape);mid=(vs[a]+vs[b])*.5
            for k in (a,b):
                z=vs.copy();z[k]=mid;todo.append((z,d+1))
        records.append([int(ind),sub])
        if (j+1)%100==0:print(i,j+1,total,nn,counts,round(perf_counter()-t,2),flush=True)
    out=dict(chamber=i,roots=total,sampled=len(selected),depth=depth,supports=sup,nodes=nn,leaf_types=counts,
             root_records=records,seconds=perf_counter()-t)
    (OUT/f'trial_{i:02d}_{n}_{depth}_{sup}.json').write_text(json.dumps(out)+'\n')
    print({k:v for k,v in out.items() if k!='root_records'},flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chamber',type=int);p.add_argument('--samples',type=int,default=300)
    p.add_argument('--depth',type=int,default=0);p.add_argument('--supports',type=int,default=24)
    a=p.parse_args();run(a.chamber,a.samples,a.depth,a.supports)
