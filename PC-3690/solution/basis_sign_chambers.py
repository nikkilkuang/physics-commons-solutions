"""Signed-permutation chambers of the minimum-one, five-unit-vector Gram section."""
import argparse
from functools import lru_cache
from itertools import permutations,product
from pathlib import Path
from time import perf_counter
import gzip
import json
import sys

import numpy as np
from equal_basis_domain import EDGES,actions_cached
from flat_support import DATA

OUT=DATA/'basis_chambers'


def classes():
    perm,sign=actions_cached()
    flags=set(product((-1,1),repeat=10))
    rows=[]
    while flags:
        s=np.array(min(flags),int)
        orbit={tuple(row) for row in (s[perm][:,None,:]*sign[None,:,:]).reshape(-1,10)}
        assert orbit<=flags
        flags-=orbit
        group=perm[(s[perm][:,None,:]*sign[None,:,:]==s).all(2).any(1)]
        assert len(group)*len(orbit)==1920
        basis=[];order=[];sz=len(group)
        while len(group)>1:
            i=max(range(10),key=lambda j:len(np.unique(group[:,j])))
            orbit1=set(map(int,group[:,i]))
            assert len(orbit1)>1
            order.extend((i,j) for j in sorted(orbit1) if i!=j)
            basis.append(i);group=group[group[:,i]==i]
        rows.append(dict(sign=list(map(int,s)),group=sz,label_orbit=len(orbit),pivots=basis,order=order))
    return rows


@lru_cache(1)
def patterns():
    data=json.loads((DATA/'equal_basis'/'domain.json').read_text())
    ans=set()
    for r in data['absolute_facets']:
        for z in set(permutations(r['vector'])):
            for s in product((-1,1),repeat=5):
                v=tuple(a*b for a,b in zip(s,z))
                if next(j for j in v if j)>0:ans.add(v)
    return sorted(ans)


def constraints(row):
    ten=np.eye(10,dtype=int)
    result=[(0,v) for v in ten]+[(1,-v) for v in ten]
    for i,j in row['order']:result.append((0,ten[i]-ten[j]))
    for v in patterns():
        b=sum(x*x for x in v)-1
        coeff=np.array([v[i]*v[j] for i,j in EDGES])*row['sign']
        if b+np.minimum(coeff,0).sum()<0:
            result.append((b,coeff))
    return sorted(set((int(b),*map(int,a)) for b,a in result))


def build(i,row):
    try:
        import ppl
    except ImportError:
        sys.path.append(str(Path(__file__).resolve().parents[1]/'.build'/'polyhedra'))
        import ppl
    started=perf_counter();cons=constraints(row)
    p=ppl.C_Polyhedron(10,'universe')
    for b,*a in cons:
        p.add_constraint(ppl.Linear_Expression(a,b)>=0)
    facets=p.minimized_constraints()
    fr=[[int(f.inhomogeneous_term()),*map(int,f.coefficients())] for f in facets]
    pts=[]
    for v in p.minimized_generators():
        assert v.is_point()
        pts.append([int(v.divisor()),*map(int,v.coefficients())])
    A=np.array(cons,dtype=np.int64)
    V=np.array(pts,dtype=np.int64)
    assert int(abs(A).max())*int(abs(V).max())*11<2**61
    assert (A@V.T).min()>=0
    result=dict(i=i,**row,inequalities=cons,facets=fr,vertices=pts,seconds=perf_counter()-started)
    OUT.mkdir(exist_ok=True)
    path=OUT/f'chamber_{i:02d}.json.gz';tmp=path.with_suffix('.part')
    with gzip.open(tmp,'wt') as f:json.dump(result,f,separators=(',',':'))
    tmp.replace(path)
    print(i,row['group'],len(cons),len(fr),len(pts),result['seconds'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ids',type=int,nargs='*');p.add_argument('--list',action='store_true')
    a=p.parse_args();r=classes()
    for j,z in enumerate(r):
        if a.ids is not None and j not in a.ids:continue
        if a.list:print(j,z['group'],z['pivots'],z['order'],len(constraints(z)))
        else:build(j,z)
