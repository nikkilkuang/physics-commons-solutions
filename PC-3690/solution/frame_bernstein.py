"""Degree-five simplex controls for the physical Gram matrix and all complementary minors."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb, factorial

import numpy as np
from numba import njit

from five_frame_cover import domain
from five_frame_trial import vertices

SUBSETS=[list(combinations(range(5),p)) for p in range(6)]
UP=[list(combinations_with_replacement(range(len(s)),2)) for s in SUBSETS]
OFF=np.cumsum([0]+[len(v) for v in UP])
DEG=np.repeat(np.arange(6),[len(v) for v in UP])
MULT=np.array([1+(i!=j) for pairs in UP for i,j in pairs])


def descriptor():
    ids=np.full((OFF[-1],5,3),-1,np.int64)
    for p in range(1,6):
        ss=SUBSETS[p];lower=SUBSETS[p-1]
        for q,(a,b) in enumerate(UP[p]):
            I=ss[a];J=ss[b];i=I[0];ii=lower.index(I[1:])
            for j,k in enumerate(J):
                jj=lower.index(tuple(t for t in J if t!=k))
                h=OFF[p-1]+UP[p-1].index(tuple(sorted([ii,jj])))
                ids[OFF[p]+q,j]=[i,k,h]
    return ids


MINOR=descriptor()


def raw_domain(index,full):
    V=domain(index,-1)
    if full:
        ends=[]
        for k in range(1,5):
            y=np.eye(5);y[range(k),range(k)]=1.-1/k;ends.append(y)
        V=np.concatenate((V,ends))
    a=np.rint(12*V).astype(np.int64)
    assert np.max(abs(a/12-V))<1.e-15
    return a


@lru_cache(4)
def indices(n,degree=5):
    levels=[list(combinations_with_replacement(range(n),j)) for j in range(degree+1)]
    allrows=sum(levels,[])
    lookup={seq:i for i,seq in enumerate(allrows)}
    # Every sorted tuple is reached by adding its last vertex.
    parents=np.array([[lookup[r[:-1]],r[-1]] for r in allrows[1:]],np.int64)
    subs=np.empty((len(levels[degree]),1<<degree),np.int64)
    for i,seq in enumerate(levels[degree]):
        for j in range(1<<degree):
            subs[i,j]=lookup[tuple(seq[k] for k in range(degree) if j&(1<<k))]
    orders=np.array(list(map(len,allrows)),np.int64)
    return parents,subs,orders,np.array(levels[degree],np.int64)


@njit(cache=True)
def build_int(verts,parents,subs,orders,minor,degrees,target):
    size=len(orders);features=len(degrees)
    matrices=np.zeros((size,5,5),np.int64)
    for i in range(1,size):
        s,j=parents[i-1];matrices[i]=matrices[s]+verts[j]
    rows=np.zeros((size,features),np.int64)
    for i in range(size):
        s=orders[i]
        rows[i,0]=1
        for k in range(1,features):
            p=degrees[k];v=0
            for m in range(p):
                a,b,h=minor[k,m]
                term=matrices[i,a,b]*rows[i,h]
                v+=term if m%2==0 else -term
            rows[i,k]=v
        for k in range(features):
            rows[i,k]*=(s**(target-degrees[k]))*(1 if (target-s)%2==0 else -1)
    coeff=np.zeros((len(subs),features),np.int64)
    for i in range(len(subs)):
        for j in range(subs.shape[1]):
            h=subs[i,j]
            for k in range(features):coeff[i,k]+=rows[h,k]
    return coeff


def controls(vertices_int,den=12,degree=5):
    n=len(vertices_int)
    # Leibniz and polarization bound before using signed int64.
    maximum=int(abs(vertices_int).max())
    deg=DEG[DEG<=degree]
    assert max((1<<degree)*degree**(degree-p)*factorial(p)*(degree*maximum)**p for p in range(min(degree,5)+1))<2**62
    parent,sub,order,seq=indices(n,degree)
    array=build_int(vertices_int,parent,sub,order,MINOR,deg,degree)
    assert np.all(array[:,0]==factorial(degree))
    denom=factorial(degree)*np.array([den**int(p) for p in deg],np.int64)
    return array,denom


def scale_factors(lo,hi):
    return np.array([[sum(comb(k,j)*comb(5-k,p-j)*hi**j*lo**(p-j)
                     for j in range(max(0,p+k-5),min(p,k)+1))/comb(5,p) for p in range(6)] for k in range(6)])


def at_scale(C,lo,hi):
    b=scale_factors(lo,hi)
    return (C[None,:,:]*b[:,None,DEG]).reshape(-1,C.shape[1])


def exterior(A,p):
    a=np.asarray(A)
    if p==0:return np.ones((1,1))
    if p==1:return a
    ss=SUBSETS[p]
    return np.array([[np.linalg.det(a[np.ix_(i,j)]) for j in ss] for i in ss])


def entries(A):
    return np.array([v[i,j] for p in range(6) for v in [exterior(A,p)] for i,j in UP[p]])


def coeff_feature(matrices):
    v=np.zeros(len(DEG))
    for k,Y in matrices.items():
        if k in (0,5):v[OFF[k]]=Y
        else:v[OFF[k]:OFF[k+1]]=[(1+(i!=j))*Y[i,j] for i,j in UP[k]]
    return v


def hodge(p):
    ks=SUBSETS[5-p];z=np.zeros((len(ks),len(SUBSETS[p])))
    for i,ss in enumerate(SUBSETS[p]):
        comp=tuple(j for j in range(5) if j not in ss)
        sign=(-1)**sum(j>k for j in ss for k in comp)
        z[ks.index(comp),i]=sign
    return z


if __name__=='__main__':
    from math import prod
    from time import perf_counter
    rng=np.random.default_rng(369005)
    for big in (False,True):
        v=raw_domain(106,big)
        at=perf_counter();c,d=controls(v);t=perf_counter()-at
        C=c/d;seq=indices(len(v))[3]
        weights=rng.dirichlet(np.ones(len(v)));V=np.array([120/prod(factorial(k) for k in np.bincount(a)) for a in seq])
        beta=V*weights[seq].prod(axis=1)
        target=weights@v.reshape(-1,25);A=target.reshape(5,5)/12
        diff=np.max(abs(beta@C-entries(A)))
        s=.35;c0=.94;c1=1.18
        bw=np.array([comb(5,k)*s**k*(1-s)**(5-k) for k in range(6)])
        dist=np.max(abs(np.outer(bw,beta).reshape(-1)@at_scale(C,c0,c1)-entries(A*((1-s)*c0+s*c1))))
        print(big,len(C),round(t,3),diff,dist,flush=True)
        assert max(diff,dist)<3.e-13
