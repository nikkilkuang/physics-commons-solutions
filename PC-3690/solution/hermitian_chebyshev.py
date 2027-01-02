"""Range and root bounds in the tensor Chebyshev basis on a closed parameter box."""
from functools import lru_cache
from itertools import product

from flint import arb
import numpy as np

from ambient import bounds
from binary_fast import midrad


@lru_cache(16)
def dct(n):
    entries=np.array([[bounds(arb(2 if k else 1)/n*(arb.pi()*k*(2*j+1)/(2*n)).cos())
                       for j in range(n)] for k in range(n)])
    return midrad(entries[...,0],entries[...,1])


def convert(values):
    B=values.copy();E=np.zeros_like(B)
    for j,n in enumerate(values.shape[:4]):
        assert n<=32
        m,r=dct(n)
        x=np.moveaxis(B,j,0);e=np.moveaxis(E,j,0);shape=x.shape
        x=x.reshape(n,-1);e=e.reshape(n,-1)
        y=m@x
        z=(abs(m)@(e+2.**-44*abs(x))+r@(abs(x)+e))*(1+2.**-43)+2.**-800
        B=np.moveaxis(y.reshape(shape),0,j);E=np.moveaxis(z.reshape(shape),0,j)
    count=int(np.prod(B.shape[:4]));assert count<2**22
    return B,E.sum(axis=(0,1,2,3))*(1+(count+2)*2.**-49)+2.**-780


@lru_cache(40)
def rebase(n,sign):
    assert n<=20 and sign in (-1,1)
    # Each coefficient is a dyadic of denominator at most 2^k, with
    # magnitude at most two by the Chebyshev integral formula.
    m=np.zeros((n,n));m[0,0]=1.;m[1,1]=.5;m[0,1]=sign*.5
    for k in range(1,n-1):
        y=sign*m[:,k]-m[:,k-1]
        y[1]+=m[0,k]
        y[:-1]+=.5*m[1:,k]
        y[2:]+=.5*m[1:-1,k]
        m[:,k+1]=y
    return m


def bisect(B,j):
    x=np.moveaxis(B,j,0);shape=x.shape;n=shape[0];x=x.reshape(n,-1)
    count=int(np.prod(B.shape[:4]));outputs=[]
    for sig in (-1,1):
        a=rebase(n,sig)
        y=a@x
        er=(abs(a)@abs(x))*2.**-44+2.**-800
        o=np.moveaxis(y.reshape(shape),0,j)
        delta=np.moveaxis(er.reshape(shape),0,j).sum(axis=(0,1,2,3))
        outputs.append((o,delta*(1+(count+2)*2.**-49)+2.**-780))
    return outputs


def ranges(B,E):
    shape=B.shape[:4];count=int(np.prod(shape));assert count<2**22
    small=B[:2,:2,:2,:2].reshape(16,-1)
    L=corner_signs()@small
    # Sum absolute coefficients after zeroing the multilinear block. Avoid
    # subtracting two large rounded coefficient sums to compute the remainder.
    mod=abs(B);mod[:2,:2,:2,:2]=0
    w=mod.sum(axis=(0,1,2,3))*(1+(count+2)*2.**-49)+2.**-780
    e=(E+w+2.**-45*np.sum(abs(small),axis=0))*(1+2.**-45)+2.**-780
    return np.nextafter(L.min(axis=0)-e,-np.inf),np.nextafter(L.max(axis=0)+e,np.inf)


@lru_cache(1)
def corner_signs():
    return np.asarray([[np.prod([a**b for a,b in zip(sign,pow_)]) for pow_ in product((0,1),repeat=4)]
                       for sign in product((-1,1),repeat=4)],float)


def contract(B,E,lo,hi):
    ns=B.shape[:4]
    # The center derivative in each normalized variable only proposes C.
    weights=[np.array([(1,0,-1,0)[k%4] for k in range(n)],float) for n in ns]
    jac=[]
    for j,n in enumerate(ns):
        w=weights.copy();w[j]=np.array([(0,k,0,-k)[k%4] for k in range(n)],float)
        jac.append(np.einsum('a,b,c,d,abcde->e',*w,B,optimize=True))
    try:C=np.linalg.inv(np.array(jac).T)
    except np.linalg.LinAlgError:return lo,hi
    if not np.isfinite(C).all() or abs(C).max()>1e7:return lo,hi
    Z=-B@C.T
    for j in range(4):
        ix=[0,0,0,0,j];ix[j]=1;Z[tuple(ix)]+=1.
    count=int(np.prod(ns));gross=abs(B).sum(axis=(0,1,2,3))*(1+(count+2)*2.**-49)+2.**-780
    error=(abs(C)@(E+2.**-44*gross)+2.**-44)*(1+2.**-43)+2.**-780
    ll,hh=ranges(Z,error)
    l=lo.copy();h=hi.copy()
    for j in range(4):
        scale=(arb(hi[j])-arb(lo[j]))/2
        l[j]=max(l[j],bounds(arb(lo[j])+scale*(1+arb(ll[j])))[0])
        h[j]=min(h[j],bounds(arb(lo[j])+scale*(1+arb(hh[j])))[1])
    return l,h
