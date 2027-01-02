"""Real fixed-form cones for the CARAT dimension-five Bravais catalogue."""
from collections import Counter
from functools import lru_cache, reduce
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import json
import re

import numpy as np
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]/'sources/carat'
TABLE=ROOT/'tables'
UP=list(combinations_with_replacement(range(5),2))


def matrix(lines):
    spec=lines.pop(0).replace(' ','')
    match=re.fullmatch(r'(\d+)([dx](\d+))?',spec)
    if not match:
        raise ValueError(spec)
    n=int(match[1])
    if match[2]=='d0':
        return sp.eye(n)*int(lines.pop(0))
    a=[list(map(int,lines.pop(0).split())) for _ in range(n)]
    if match[2]=='x0':
        return sp.Matrix(n,n,lambda i,j:a[max(i,j)][min(i,j)])
    return sp.Matrix(a)


def lines(file):
    return [s for line in file.read_text().splitlines() if (s:=line.split('%')[0].strip())]


@lru_cache(None)
def atom_group(name):
    src=lines(TABLE/'atoms'/name)
    ng=int(re.search(r'g(\d+)',src.pop(0))[1])
    return tuple(matrix(src) for _ in range(ng))


def product_group(name):
    factors=[p.split(',') for p in name.split(';')]
    generators=[]
    dims=[sum(int(s[0]) for s in f) for f in factors]
    for i,atoms in enumerate(factors):
        assert all(a==atoms[0] for a in atoms)
        for g in atom_group(atoms[0]):
            generators.append(sp.diag(sp.eye(sum(dims[:i])),*([g]*len(atoms)),sp.eye(sum(dims[i+1:]))))
    return generators


def integral(a):
    scale=sp.ilcm(1,*[sp.denom(z) for z in a])
    ints=a*scale
    return ints/reduce(gcd,(abs(int(z)) for z in ints))


def invariant(gens):
    entries=[sp.eye(5)[:,i]*sp.eye(5)[j,:]+(sp.eye(5)[:,j]*sp.eye(5)[i,:] if i!=j else sp.zeros(5)) for i,j in UP]
    col=[]
    for d in entries:
        eq=[]
        for g in gens:
            delta=g.T*d*g-d
            eq.extend(delta[i,j] for i,j in UP)
        col.append(sp.Matrix(eq))
    basis=[integral(sum((a*d for a,d in zip(x,entries)),sp.zeros(5))) for x in sp.Matrix.hstack(*col).nullspace()]
    mats=[np.array(g,np.int64) for g in gens]
    ident=np.eye(5,dtype=np.int64)
    queue=[ident];seen={ident.tobytes()}
    metric=np.zeros((5,5),np.int64)
    for g in queue:
        metric+=g.T@g
        for v in mats:
            w=g@v
            key=w.tobytes()
            if key not in seen:
                seen.add(key);queue.append(w)
    avg=integral(sp.Matrix(metric))
    assert all(g.T*avg*g==avg for g in gens) and avg.is_positive_definite
    return avg,basis


def as_lists(m):
    return [list(map(int,r)) for r in m.tolist()]


def generate():
    classes=[]
    files=sorted((TABLE/'dim5').glob('*'))
    for file in files:
        src=lines(file)
        header=src.pop(0)
        if header.startswith('#g'):
            ng,nf,nz=[int(m[1]) if (m:=re.search(t+r'(\d+)',header)) else 0 for t in 'gfz']
            gens=[matrix(src) for _ in range(ng)]
            declared=[matrix(src) for _ in range(nf)]
            centers=[matrix(src) for _ in range(nz)]
            family=file.name[:-1]
            almost=2+ord(file.name[-1])-ord('a')
        else:
            gens=product_group(file.name)
            centers=[matrix(src) for _ in range(int(header[1:]))]
            declared=[]
            family=file.name
            almost=1
        avg,basis=invariant(gens)
        if declared:
            sym=[v for v in declared if v==v.T]
            assert all(g.T*v*g==v for g in gens for v in sym)
            assert len(sym)==len(basis)
        for num,z in enumerate([sp.eye(5)]+centers,1):
            gram=integral(z.T*avg*z)
            forms=[integral(z.T*b*z) for b in basis]
            classes.append(dict(id=f'{family}/{almost}/{num}',family=family,almost=almost,zclass=num,
                                dim=len(forms)-1,base=as_lists(gram),forms=[as_lists(f) for f in forms]))
    expected=set()
    for line in (ROOT/'Ex3_all').read_text().splitlines():
        m=re.match(r'Symbol: (\S+)\s+homogeneously d\.: (\d+) zclass: (\d+)',line)
        if m:
            # The worked example lists this direct product in the reverse atom order.
            key='/'.join(m.groups()).replace('2-2;2-1;1/','2-1;2-2;1/')
            expected.add(key)
    assert len(expected)==len(classes)==189 and {g['id'] for g in classes}==expected
    return classes


if __name__=='__main__':
    data=generate()
    path=Path(__file__).parent/'data/strata_catalogue.json'
    path.write_text(json.dumps(data,separators=(',',':'))+'\n')
    print(Counter(x['dim'] for x in data))
