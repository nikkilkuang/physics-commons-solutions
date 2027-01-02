"""The equal-diagonal minimum-one section for an index-one rank-five frame."""
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations,permutations,product
import argparse,json
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import fmpz_mat
import sympy as sp
from certify import all_vectors
from flat_support import DATA

FOLDER=DATA/'equal_basis'
EDGES=list(combinations(range(5),2))
P=np.array(list(permutations(range(5))),np.int64)
SIG=np.array([(1,*s) for s in product((-1,1),repeat=4)],np.int64)


def actions():
    return np.array([[EDGES.index(tuple(sorted((row[i],row[j])))) for i,j in EDGES] for row in P]),np.array([[v[i]*v[j] for i,j in EDGES] for v in SIG])


def orbit(v):
    a,b=actions_cached()
    return np.unique((v[a][:,None,:]*b[None,:,:]).reshape(-1,10),axis=0)


@lru_cache(1)
def actions_cached():return actions()


def build():
    ref=json.loads((DATA/'perfect_shells.json').read_text())
    pts={};types=[];records=[];counts={}
    for name in ['D5','A5','A5plus2']:
        M=sp.Matrix(ref[name]['matrix']).applyfunc(sp.Rational)
        den=int(sp.ilcm(4,*[t.q for t in M]));P0=np.array(den*M,np.int64)
        rays=all_vectors(M*den,den);sums=0
        for ii in combinations(range(len(rays)),5):
            V=rays[list(ii)]
            if abs(round(np.linalg.det(V)))!=1:continue
            assert abs(fmpz_mat(V.tolist()).det())==1
            g=4*V@P0@V.T
            assert (g%den==0).all();g//=den
            k=tuple(g[tuple(np.array(EDGES).T)])
            sums+=1
            if k in pts:continue
            o=orbit(np.array(k,np.int64))
            assert all(tuple(v) not in pts for v in o)
            i=len(records)
            for v in o:pts[tuple(v)]=i
            records.append(dict(type=name,raw=g.tolist(),orbit=len(o),basis=V.T.tolist()))
        counts[name]=sums
    vertices=np.array(sorted(pts),np.int64)
    # A supporting hyperplane whose section has dimension nine is a facet.
    # A vector attaining one at a vertex extends each partial basis to
    # an index at most two, so no coordinate outside [-2,2] is needed.
    types=[]
    for z0 in combinations_with_replacement(range(3),5):
        v=np.array(z0);non=np.count_nonzero(v)
        if non<2 or np.gcd.reduce(v)!=1:continue
        d=4*(v@v-1)+2*(vertices@np.array([v[i]*v[j] for i,j in EDGES]))
        assert np.min(d)>=0
        ids=np.flatnonzero(d==0)
        rank=np.linalg.matrix_rank((vertices[ids[1:]]-vertices[ids[0]]).astype(float)) if len(ids)>1 else 0
        if rank==9:types.append(dict(vector=list(map(int,z0)),vertices=len(ids)))
    FOLDER.mkdir(exist_ok=True)
    meta=dict(absolute_facets=types,orbits=records,bases=counts,total=len(pts))
    (FOLDER/'domain.json').write_text(json.dumps(meta,indent=2)+'\n')
    np.savez_compressed(FOLDER/'vertices.npz',points=vertices,orbits=np.array([pts[tuple(v)] for v in vertices],np.int64))
    return meta


from itertools import combinations_with_replacement
if __name__=='__main__':
    z=build()
    print(z['total'],len(z['orbits']),z['bases'],z['absolute_facets'])
