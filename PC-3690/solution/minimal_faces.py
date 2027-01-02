"""Shortest-vector faces of the three rank-five Ryshkov vertex types."""
import argparse
from collections import Counter
from itertools import combinations
import json
from time import perf_counter

from flint import fmpz_mat
import numpy as np

from chart_intersection import MULT,UP
from cone_marks import chart,canonical
from flat_support import DATA
from ryshkov_vertices import all_facets

FOLDER=DATA/'minimal_faces'


def setup(name):
    P,G,I,V=chart(name);n=len(V)
    edge=all_facets(name)
    dots=np.einsum('vi,hij,vj->hv',V,edge,V)
    assert dots.min()==0
    powers=1<<np.arange(n)
    fac=(dots==0)@powers
    assert len(set(map(int,fac)))==len(edge)
    loc={canonical(v):i for i,v in enumerate(V)}
    perms=np.array([[loc[canonical(v)] for v in V@u.T] for u in G],np.int64)
    # A block lookup computes the action on each bit set.
    block=[]
    for j in range(0,n,5):
        p=perms[:,j:j+5]
        m=np.arange(1<<p.shape[1])[:,None]
        bits=(m>>np.arange(p.shape[1]))&1
        block.append(bits@(1<<p.T))
    def orbit(s):
        z=np.zeros(len(G),np.int64)
        for i,B in enumerate(block):
            z|=B[(s>>(5*i))&31]
        return z
    fixes=np.stack([orbit(int(f))==f for f in fac])
    chars=np.trace(G,axis1=1,axis2=2)**2+np.einsum('gij,gji->g',G,G)
    return G,I,V,edge,dots,fac,orbit,fixes,chars


def compute(name,minimum):
    G,I,V,edge,dots,fac,orbit,fixes,chars=setup(name)
    full=(1<<len(V))-1;todo=[full];marked=np.zeros(full+1,np.bool_);marked[full]=True
    rows=[]
    while todo:
        s=todo.pop()
        sel=np.flatnonzero(s>>np.arange(len(V))&1)
        rank=fmpz_mat(V[sel].tolist()).rank()
        wall=(fac&s)==s
        subgroup=fixes[wall].all(0)
        dim,rem=divmod(int(chars[subgroup].sum()),2*int(subgroup.sum()))
        assert rem==0
        x=V[sel];coords=(x[:,UP[0]]*x[:,UP[1]])*MULT
        codim=int(fmpz_mat(coords.tolist()).rank())
        ksub=np.bitwise_and.reduce(fac[wall],initial=full)
        assert s==ksub
        rows.append(dict(mask=int(s),lines=len(x),rank=int(rank),dimension=15-codim,
                         fixed_dimension=dim-1,group=int(subgroup.sum()),stabilizer=int((orbit(s)==s).sum())))
        for v in np.unique(fac&s):
            t=int(v)
            if marked[t] or t.bit_count()<minimum:continue
            o=orbit(t)
            marked[o]=True
            todo.append(int(o.min()))
    return dict(name=name,minimum=minimum,nonempty=sum(int(z['lines']>0) for z in rows),
                labelled=int(marked.sum()),rows=sorted(rows,key=lambda z:(-z['lines'],z['mask'])))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('names',nargs='*',default=['D5','A5','A5plus2']);p.add_argument('--minimum',type=int,default=5);a=p.parse_args()
    FOLDER.mkdir(exist_ok=True)
    for name in a.names:
        at=perf_counter();r=compute(name,a.minimum)
        (FOLDER/f'{name}_{a.minimum}.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
        for n in sorted(set(z['lines'] for z in r['rows']),reverse=True):
            q=[z for z in r['rows'] if z['lines']==n]
            print(name,n,len(q),dict(sorted(Counter(v['fixed_dimension'] for v in q).items())),
                  dict(sorted(Counter(v['rank'] for v in q if v['fixed_dimension']>7).items())),flush=True)
        print('seconds',perf_counter()-at,flush=True)
