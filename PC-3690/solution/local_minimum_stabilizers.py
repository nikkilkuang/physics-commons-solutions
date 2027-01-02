"""Bound possible stabilizers of an additional minimum using exact integral isometries."""
from collections import Counter
from itertools import product
from math import isqrt
import json
from pathlib import Path

from flint import fmpz_mat
import numpy as np
import sympy as sp

from reduce_search import exact_vectors

DATA=Path(__file__).resolve().parent/'data'
LAST='2-2;1,1;1/1/6'


def simultaneous(matrices, candidates, reverse):
    order=list(reversed(range(5))) if reverse else list(range(5))
    chosen={}
    result=set()
    def visit(k):
        if k==5:
            a=np.stack([chosen[j] for j in range(5)],axis=1)
            assert abs(int(fmpz_mat(a.tolist()).det()))==1
            result.add(tuple(map(int,a.ravel())))
            return
        j=order[k]
        v=candidates[j]
        for i,u in chosen.items():
            wanted=matrices[:,i,j]
            v=v[np.all(v@(matrices@u).T==wanted,axis=1)]
        for w in v:
            chosen[j]=w
            visit(k+1)
            del chosen[j]
    visit(0)
    return result


def groups(row):
    b=np.asarray(row['base'],dtype=np.int64)
    shapes=np.array([row['base'],*row['forms']],dtype=np.int64)
    ig=sp.Matrix(row['base']).inv()
    limit=int(b.diagonal().max())
    bounds=[isqrt(int(ig[i,i]*limit)) for i in range(5)]
    assert 25*max(bounds)**2*int(np.abs(shapes).max())<2**50
    box=np.asarray(list(product(*(range(-k,k+1) for k in bounds))),dtype=np.int64)
    lengths=np.einsum('vi,fij,vj->vf',box,shapes,box)
    columns=[box[np.all(lengths==shapes[:,j,j],axis=1)] for j in range(5)]
    group=simultaneous(shapes,columns,False)
    vectors=[w for _,v in exact_vectors(row['base'],limit) for w in (v,tuple(-s for s in v))]
    by_norm=np.asarray(vectors,dtype=np.int64)
    norms=np.einsum('vi,ij,vj->v',by_norm,b,by_norm)
    base_group=simultaneous(b[None,:,:],[by_norm[norms==b[j,j]] for j in range(5)],True)
    other=set()
    for key in base_group:
        a=np.asarray(key).reshape(5,5)
        if np.array_equal(a.T@shapes@a,shapes):
            other.add(key)
    assert group==other
    matrices=[np.asarray(x).reshape(5,5) for x in sorted(group)]
    proper=[a for a in matrices if fmpz_mat(a.tolist()).det()==1]
    assert 2*len(proper)==len(matrices)
    assert all(tuple(map(int,(a@b0).ravel())) in group for a in proper for b0 in proper)
    cycles=Counter()
    for a in proper:
        power=np.eye(5,dtype=np.int64)
        for n in range(1,len(proper)+1):
            power=power@a
            if np.array_equal(power,np.eye(5,dtype=np.int64)):
                cycles[n]+=1
                break
        else:raise AssertionError(row['id'])
    return dict(id=row['id'],dimension=row['dim'],bounds=bounds,base_isometries=len(base_group),
                order_SL=len(proper),element_orders=cycles,matrices=[a.tolist() for a in proper])


def main():
    cat=json.loads((DATA/'strata_catalogue.json').read_text())
    split=json.loads((DATA/'split_classes.json').read_text())
    rows=[r for r in cat if r['id'] not in split and (r['dim']>=5 or r['id']==LAST)]
    result=[groups(r) for r in rows]
    assert len(result)==24 and sum(r['id']==LAST for r in result)==1
    (DATA/'additional_minimum_stabilizers.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('dimension, proper group order, count',dict(Counter((r['dimension'],r['order_SL']) for r in result)),flush=True)


if __name__=='__main__':
    main()
