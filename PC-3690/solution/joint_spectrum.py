"""Haar shell moments for a determinant-one rank-five deformation with specified spectrum."""
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,product
from math import factorial,prod
import numpy as np
from primitive_moments import haar


@lru_cache(None)
def monomials(p,k):
    dimension=5 if p==1 else 10
    indices=np.array(list(combinations_with_replacement(range(dimension),k)))
    coefficients=[]
    for col in indices:
        mult=factorial(k)//prod(factorial(int(v)) for v in np.bincount(col))
        key=tuple(sorted([int(a) for j in col for a in (j,j)]))
        coefficients.append(float(mult*haar(5,p,key)))
    assert abs(sum(coefficients)-1)<1e-12
    return indices,np.array(coefficients)


def evaluate(logs,slots,K,reverse):
    a=np.atleast_2d(logs)
    out=[]
    pairs=np.array(list(combinations(range(5),2)))
    for s,slot in enumerate(slots):
        side=1-2*((s%2)^reverse)
        x=side*(a if s<2 else a[:,pairs].sum(axis=2))
        z=np.expm1(x)/slot.scale
        cols=[z.mean(axis=1)]
        for k in range(2,K+1):
            indices,w=monomials(slot.p,k)
            cols.append(z[:,indices].prod(axis=2)@w)
        out.extend(cols)
    return np.stack(out,axis=1)


@lru_cache(None)
def directions(m):
    T=np.zeros((4,5))
    for j in range(4):
        T[j,:j+1]=-(4-j)/5;T[j,j+1:]=(j+1)/5
    t=np.array([v for v in product(range(m+1),repeat=4) if sum(v)==m])@T
    return t/np.linalg.norm(t,axis=1)[:,None]


def grid(slots,rad,reverse,K,q,chart_det,count=7,nr=4):
    directions0=directions(count)
    r=np.linspace(*rad,nr)[:,None,None]
    x=(r*directions0).reshape(-1,5)
    trace_limit=5*chart_det**(-.2)/q[1-reverse]
    keep=np.exp(x).sum(axis=1)<=trace_limit+1.e-12
    if not np.any(keep):
        # Retain a proposal in marginal boxes. A rigorous exclusion can follow
        # from the eigenvalue-domain verifier even when it has no sample point.
        keep=np.exp(x).sum(axis=1)<=trace_limit+.4
    if not np.any(keep):
        keep=np.ones(len(x),bool)
    return evaluate(x[keep],slots,K,reverse)
