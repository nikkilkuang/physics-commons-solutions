"""Integral signed permutations of the pure axes in four-dimensional catalogue flats."""
from functools import lru_cache
from itertools import permutations,product
import json
import numpy as np
import sympy as sy

from cover_higher_flats import families
from flat_support import DATA,Flat,saturated_basis

OUT=DATA/'four_flat_minima'


@lru_cache(8)
def symmetry(i):
    f=Flat(families()[i])
    assert f.ranks==[1]*5
    ms=f.raw[0][0];Gram=sum(ms,sy.zeros(5))
    B=sy.Matrix.hstack(*(saturated_basis(Gram-m,1) for m in ms))
    I=B.inv();den=int(abs(B.det()))
    D=B.T*Gram*B
    assert D==sy.diag(*D.diagonal())
    m=np.asarray(B,np.int64);adj=np.asarray(den*I,np.int64)
    assert 5*int(abs(m).max())*int(abs(adj).max())<2**59
    signs=np.array(list(product((-1,1),repeat=5)),np.int64)
    rows=[]
    for p in permutations(range(5)):
        P=m[:,p];num=(P*signs[:,None,:])@adj
        ok=np.flatnonzero(np.all(num%den==0,axis=(1,2)))
        if not len(ok):continue
        U=sy.Matrix((num[ok[0]]//den).tolist());U*=U.det()
        assert U.det()==1 and all(U.T*ms[p[k]]*U/D[p[k],p[k]]==ms[k]/D[k,k] for k in range(5))
        rows.append(dict(perm=list(p),U=U.tolist()))
    return f,[int(s) for s in D.diagonal()],rows


if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    result=[]
    for i in range(8):
        f,q,group=symmetry(i)
        swaps=[r for r in group if sum(j!=k for j,k in enumerate(r['perm']))==2]
        print(i,f.id,q,len(group),[tuple(j for j,k in enumerate(r['perm']) if j!=k) for r in swaps],flush=True)
        result.append(dict(i=i,name=f.id,pure=q,group=group))
    (OUT/'symmetries.json').write_text(json.dumps(result,indent=1,default=int)+'\n')
