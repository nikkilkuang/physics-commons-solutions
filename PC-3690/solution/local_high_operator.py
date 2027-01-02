"""Exact dyadic singular-norm majorants for the ninth and tenth angular tensors."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from math import factorial, isqrt,prod
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import arb,ctx,fmpz_mat

from ambient import bounds

DATA=Path(__file__).resolve().parent/'data'
OUT=DATA/'local_d_annuli'
CO=list(combinations_with_replacement(range(5),2))
P=[tuple(CO.index(tuple(sorted((p[a],p[b])))) for a,b in CO) for p in permutations(range(5))]
MASK=[(1<<a)^(1<<b) for a,b in CO]
DEN=2**20


def mult(k):
    return factorial(len(k))//prod(factorial(v) for v in Counter(k).values())


def encode(k):
    return sum(1<<(4*j) for j in k)


def subsets(n,parity):
    ret=[]
    for k in combinations_with_replacement(range(15),n):
        v=0
        for i in k:v^=MASK[i]
        if v==parity:ret.append(k)
    return ret


def lower_scaled(value,a,b):
    # floor(value * DEN * sqrt(a/b)); the negative case permits one extra unit.
    v,w=value.as_integer_ratio()
    t=isqrt(v*v*DEN**2*a//(w*w*b))
    return t if v>=0 else -t-1


def tables(n):
    rec=json.loads((DATA/f'radial_high_polynomial_{n}.json').read_text())
    assert rec['degree']==n and rec['cutoffs']==[12,5.]
    ids={};tags=[]
    for j,z in enumerate(rec['orbits']):
        k=tuple(z['key']);group={tuple(sorted(p[i] for i in k)) for p in P}
        assert min(group)==k and len(group)==z['multiplicity']
        den=mult(k)**2*2**sum(CO[i][0]!=CO[i][1] for i in k)
        tags.append((den,z['coeff']))
        for w in group:
            key=encode(w);assert key not in ids;ids[key]=j
    keys=sorted(ids)
    return np.array(keys,np.int64),np.array([ids[k] for k in keys]),tags


def gram_bound(A,E):
    c=fmpz_mat(A.tolist());K=c*c.transpose()
    numeric=A.astype(float)
    m=numeric@numeric.T
    # Cholesky here proposes an integer Gram majorant. Both matrix products
    # determining the true residual are recomputed in exact integer arithmetic.
    s=int(np.ceil(np.linalg.eigvalsh(m)[-1]*1.005))+1
    L=np.linalg.cholesky(float(s)*np.eye(len(A))-m)
    f=2**10
    assert np.max(abs(L))*f<2**52
    W=fmpz_mat(np.rint(L*f).astype(np.int64).tolist())
    residual=K*f**2+W*W.transpose()
    for i in range(len(A)):residual[i,i]-=s*f**2
    err=max(int(residual[i,i])+sum(abs(int(residual[i,j])) for j in range(len(A)) if i!=j) for i in range(len(A)))
    # f^-2 R + s I - f^-2 WW^t = K.
    cert=arb(s)+arb(err)/f**2
    assert cert>0
    rows=int(E.sum(axis=1).max());cols=int(E.sum(axis=0).max())
    assert int(E.max())*max(E.shape)<2**61
    norm=(cert.sqrt()+arb(rows*cols).sqrt())/DEN
    return dict(shape=A.shape,integer_gram_shift=s,integer_residual_upper=err,chol_den=f,
                max_row_error=rows,max_column_error=cols,upper=bounds(norm)[1])


def run(n):
    kk,idx,tags=tables(n);out={str(j):[] for j in (0,2)}
    for parity in (0,3,15):
        r=subsets(n//2,parity);s=subsets(n-n//2,parity)
        sums=np.add.outer(np.array(list(map(encode,r)),np.int64),np.array(list(map(encode,s)),np.int64))
        pos=np.searchsorted(kk,sums);assert np.array_equal(kk[pos],sums)
        count=np.multiply.outer(list(map(mult,r)),list(map(mult,s)))
        unique,back=np.unique((idx[pos]*(factorial(n)+1)+count).ravel(),return_inverse=True)
        back=back.reshape(pos.shape)
        for j in (0,2):
            mid=[];rad=[]
            for t in unique:
                label,num=divmod(int(t),factorial(n)+1);den,coeff=tags[label]
                l,h=coeff[j];a=lower_scaled(l,num,den);b=-lower_scaled(-h,num,den)
                c=(a+b)//2
                mid.append(c);rad.append(max(c-a,b-c))
            z=gram_bound(np.array(mid,np.int64)[back],np.array(rad,np.int64)[back])
            z['mask']=parity;out[str(j)].append(z)
            print(n,parity,j,z['shape'],z['upper'],flush=True)
    doc=dict(degree=n,den=DEN,blocks=out,upper={k:max(x['upper'] for x in t) for k,t in out.items()})
    (OUT/f'operator_{n}.json').write_text(json.dumps(doc,indent=1)+'\n')


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('degrees',nargs='+',type=int);ctx.prec=160
    for n in a.parse_args().degrees:run(n)
