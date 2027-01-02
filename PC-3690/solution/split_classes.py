"""Enumerate integral orthogonal projectors common to each fixed-form space."""
from collections import Counter
import json
from pathlib import Path
import numpy as np
import sympy as sp
from optimize import integer_reduce
from reduce_search import exact_vectors
from planespace import DATA

def projector(row):
    c=sp.Matrix(row['base'])
    tr=sp.Matrix(integer_reduce(np.array(c,float))[1])
    assert abs(tr.det())==1
    fs=[tr.T*sp.Matrix(f)*tr for f in row['forms']]
    cc=tr.T*c*tr
    col=cc.tolist()
    vs=[list(v) for _,v in exact_vectors([[int(x) for x in r] for r in col],max(cc[i,i] for i in range(5)))]
    vs=np.array([[0]*5]+vs+[[-x for x in v] for v in vs],dtype=np.int64)
    mats=np.array([m.tolist() for m in [cc]+fs],dtype=np.int64)
    assert 25*int(abs(mats).max())*max(1,int(abs(vs).max()))**2<2**61
    dots=vs@mats[0]
    norms=(vs*dots).sum(axis=1)
    opts=[np.flatnonzero(norms==dots[:,j]) for j in range(5)]
    fm=np.array([vs@m for m in mats])
    def choose(found):
        j=len(found)
        if j==5:
            pp=sp.Matrix(vs[found].T)
            if not 1<=sp.trace(pp)<=2:return None
            p=tr*pp*tr.inv()
            assert p*p==p and all(z.is_Integer for z in p) and all(p.T*sp.Matrix(m)==sp.Matrix(m)*p for m in row['forms'])
            return p
        for k in opts[j]:
            if any(np.any(fm[:,k,i]!=fm[:,l,j]) or int(dots[k]@vs[l])!=dots[k,i] for i,l in enumerate(found)):continue
            hit=choose(found+[int(k)])
            if hit is not None:return hit
        return None
    return choose([])

if __name__=='__main__':
    rows=json.loads((DATA/'strata_catalogue.json').read_text())
    out={};count=Counter()
    for r in rows:
        p=projector(r)
        if p is not None:
            out[r['id']]=dict(rank=int(sp.trace(p)),projector=[[int(x) for x in a] for a in p.tolist()])
            count[r['dim']]+=1
    (DATA/'split_classes.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(len(out),dict(sorted(count.items())))
