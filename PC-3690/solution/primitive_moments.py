"""Primitive vector and plane shell moments at the six physical reference lattices."""
import argparse
import json
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,permutations,product
from fractions import Fraction
from math import prod
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
import sympy as sp
from flint import fmpz_mat,arb
from ambient import am
from box_charges import enumerate_box
from certify import ceil_upper,lattices
from flat_support import DATA
from shell_curvature import exterior


@lru_cache(None)
def moment_orbits(dim,p,order):
    indices=list(combinations(range(dim),p));n=len(indices)
    mask=np.array([sum(1<<i for i in v) for v in indices])
    power=2*order
    pool=set(combinations_with_replacement(range(n),power))
    if dim==5:pool={v for v in pool if np.bitwise_xor.reduce(mask[list(v)])==0}
    maps=[];signs=[]
    for perm in permutations(range(dim)):
        a=[tuple(perm[i] for i in v) for v in indices]
        maps.append([indices.index(tuple(sorted(g))) for g in a])
        signs.append([1 if p==1 or g[0]<g[1] else -1 for g in a])
    maps=np.asarray(maps);signs=np.asarray(signs,dtype=np.int8)
    use=[]
    while pool:
        key=min(pool);group=np.sort(maps[:,key],axis=1);sg=signs[:,key].prod(axis=1)
        if not np.any((sg<0)&np.all(group==key,axis=1)):use.append(key)
        pool.difference_update(map(tuple,group.tolist()))
    return use


@lru_cache(None)
def wick(dim,key):
    # Covariance I in Euclidean rank five, or the integer matrix 6P
    # on the six sum-zero coordinates. The missing scale is divided out below.
    if not key:return 1
    return sum(((int(key[0]==key[j]) if dim==5 else 6*int(key[0]==key[j])-1)*
                wick(dim,key[1:j]+key[j+1:])) for j in range(1,len(key)))


@lru_cache(None)
def haar(dim,p,key):
    indices=list(combinations(range(dim),p));K=len(key)//2
    factors=[indices[i] for i in key]
    denominator=prod(5+2*i for i in range(K))*(1 if dim==5 else 6**K)
    if p==1:return sp.Rational(wick(dim,tuple(u[0] for u in factors)),denominator)
    denominator*=prod(4+2*i for i in range(K))*(1 if dim==5 else 6**K)
    val=0
    for choice in product((0,1),repeat=2*K):
        left=tuple(sorted(t[i] for t,i in zip(factors,choice)))
        right=tuple(sorted(t[1-i] for t,i in zip(factors,choice)))
        val+=(-1)**sum(choice)*wick(dim,left)*wick(dim,right)
    return sp.Rational(val,denominator)


def moments(name,degree,vc,rc):
    b=lattices()[name];g=b.T*b;sc=1/arb(int(g.det())).root(5)
    u,rows=enumerate_box(am(g)*sc,vc+1,rc+1)
    raw=np.asarray(b,np.int64)
    assert 5*int(abs(raw).max())*int(abs(u).max())<2**24
    raw=raw@u
    out=[]
    for p,(z,w) in enumerate(rows,1):
        primitive=np.gcd.reduce(abs(z),axis=1)==1;assert np.all(w[primitive]==1)
        t=raw if p==1 else exterior(raw)
        assert t.shape[1]*int(abs(t).max())*int(abs(z).max())<2**22
        v=z[primitive]@t.T;n=(v*v).sum(axis=1)
        cutoff=ceil_upper((arb(vc) if p==1 else arb(rc)**2)/sc**p)
        assert cutoff*sc**p<(arb(vc+1) if p==1 else arb(rc+1)**2)
        keep=n<=cutoff;n=n[keep];v=v[keep]
        srt=np.argsort(n);v=v[srt];keys,starts,N=np.unique(n[srt],return_index=True,return_counts=True)
        rec=dict(norms=keys.tolist(),counts=N.tolist(),orders={})
        maxv=int(abs(v).max())
        for k in range(2,degree+1):
            mon=moment_orbits(b.rows,p,k)
            has_haar=True
            numbers=[];H=[]
            for key in mon:
                if maxv**(2*k)*len(n)<2**60:
                    values=np.ones(len(n),np.int64)
                    for i in key:values*=v[:,i]
                    sums=np.add.reduceat(values,starts)
                else:
                    values=np.ones(len(n),object)
                    for i in key:values*=v[:,i]
                    sums=np.add.reduceat(values,starts)
                numbers.append(list(map(int,sums)))
                if has_haar:H.append(haar(b.rows,p,key))
            # The columns span all physical shell moments. With the Haar row
            # present the same pivots also retain its tensor coordinates.
            M=np.array(numbers,dtype=object).T.tolist()
            if has_haar:
                den=sp.ilcm(*[z.q for z in H]);M.append([int(den*z) for z in H])
            tmp=fmpz_mat(M);red,_,rk=tmp.rref()
            piv=[next(j for j in range(len(mon)) if red[i,j]) for i in range(rk)]
            assert len(piv)==rk
            rec['orders'][k]=dict(monomials=len(mon),rank=rk,keys=[mon[j] for j in piv],
                                   columns=[numbers[j] for j in piv],
                                   haar=[str(H[j]) for j in piv] if has_haar else None)
        out.append(rec)
    result=dict(name=name,determinant=int(g.det()),vector_cutoff=vc,area_cutoff=rc,degree=degree,groups=out)
    path=DATA/'primitive_moments'/f'{name}.json'
    path.write_text(json.dumps(result,separators=(',',':'))+'\n')
    return name,[[[k,r['rank'],r['monomials']] for k,r in v['orders'].items()] for v in out]


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('names',nargs='*');arg.add_argument('--degree',type=int,default=3)
    arg.add_argument('--vector',type=int,default=14);arg.add_argument('--area',type=float,default=6);arg.add_argument('--jobs',type=int,default=3)
    v=arg.parse_args();(DATA/'primitive_moments').mkdir(exist_ok=True)
    names=v.names or [s for s in lattices() if s!='Z5']
    with ProcessPoolExecutor(v.jobs) as pool:
        for x in as_completed([pool.submit(moments,s,v.degree,v.vector,v.area) for s in names]):print(x.result(),flush=True)
