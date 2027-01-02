"""Integral maps between three-dimensional scalar/binary charts, including x reflection."""
import json
from itertools import product
from functools import lru_cache
from math import isqrt

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from flat_support import DATA


@lru_cache(20)
def automorphisms(raw):
    k=sp.Matrix(raw);iv=k.inv();n=k.rows
    vectors=[]
    for i in range(n):
        caps=[isqrt(int(k[i,i]*iv[j,j])) for j in range(n)]
        vectors.append([tuple(x) for x in product(*(range(-c,c+1) for c in caps))
                        if (sp.Matrix(x).T*k*sp.Matrix(x))[0]==k[i,i]])
    out=[]
    for cols in product(*vectors):
        g=sp.Matrix(cols).T
        if g.T*k*g==k:
            assert abs(g.det())==1;out.append(g)
    return out


def charts(row):
    K0=sp.Matrix(row['K0']);K=sp.Matrix(row['K'])
    bases=list(map(sp.Matrix,row['orbit']))
    keys={tuple(hermite_normal_form(b)):j for j,b in enumerate(bases)}
    maps={}
    for i,b in enumerate(bases):
        if i in maps:continue
        signed={}
        for a,t,sg in product(automorphisms(tuple(map(tuple,K0.tolist()))),
                              automorphisms(tuple(map(tuple,K.tolist()))),(-1,1)):
            g=sp.diag(a,t,sg*t);h=hermite_normal_form(g*b);j=keys.get(tuple(h))
            if j is None or (j,sg) in signed:continue
            u=(g*b).inv()*bases[j]
            assert abs(u.det())==1 and all(v.is_Integer for v in u)
            signed[j,sg]=dict(rep=i,sign=sg,physical=g.tolist(),integral=u.tolist())
        assert (i,1) in signed
        for j in sorted({j for j,s in signed}):
            assert j not in maps
            maps[j]=dict(**(signed[j,1] if (j,1) in signed else signed[j,-1]),
                         reflection=signed.get((i,-1)))
    return [maps[j] for j in range(len(bases))]


if __name__=='__main__':
    rows=json.loads((DATA/'binary_factors.json').read_text())
    records=[charts(r) for r in rows]
    (DATA/'binary_chart_maps.json').write_text(json.dumps(records,default=int,separators=(',',':'))+'\n')
    for i,r in enumerate(records):print(i,sorted({(v['rep'],v['reflection'] is not None) for v in r}))
