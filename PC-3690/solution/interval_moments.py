"""Signed integer moment sums with per-charge dyadic weight enclosures."""
from itertools import combinations_with_replacement
import numpy as np
from flint import arb,arb_mat
from numba import njit
from kernel_table import phi,down,up,mul
from ambient import bounds,ball_matrix,qbounds

@njit(cache=True)
def k_weights(table,lo,hi,wt,kinds,coeff,order):
    out=np.zeros((len(wt),2))
    for i in range(len(wt)):
        a,b=0.,0.
        for j,k in enumerate(kinds):
            l=phi(table,k,order,hi[i],False)
            h=phi(table,k,order,lo[i],True)
            c,d=mul(l,h,coeff[j,0],coeff[j,1])
            a=down(a+c);b=up(b+d)
        out[i,0]=down(wt[i]*a);out[i,1]=up(wt[i]*b)
    return out

def summed(z,fs,degree):
    n=z.shape[1]
    lo=np.zeros((n,n) if degree==2 else n);hi=lo.copy()
    v=np.max(abs(fs),axis=1)
    exp=np.maximum(np.frexp(v)[1],-900)
    for e in np.unique(exp):
        inds=np.flatnonzero(exp==e)
        for sub in np.array_split(inds,(len(inds)+4095)//4096):
            a=z[sub];az=np.abs(a)
            bound=len(a)*int(az.max())**degree
            if bound==0:continue
            cap=(2**59)//bound
            p=min(48,cap.bit_length()-1)-int(e)
            assert cap>4
            # Scaling by a power of 2 makes these enclosing integer weights.
            low=np.floor(np.nextafter(np.ldexp(fs[sub,0],p),-np.inf)).astype(np.int64)
            high=np.ceil(np.nextafter(np.ldexp(fs[sub,1],p),np.inf)).astype(np.int64)
            assert min(low)>=-cap-1 and max(high)<=cap+1 and np.all(low<=high)
            m=low+high;r=high-low
            if degree==2:
                mid=a.T@(a*m[:,None]);err=az.T@(az*r[:,None])
            else:
                mid=(a*m[:,None]).sum(axis=0);err=(az*r[:,None]).sum(axis=0)
            for out,integer,limit in [(lo,mid-err,-np.inf),(hi,mid+err,np.inf)]:
                f=np.nextafter(integer.astype(float),limit)
                out[:]=np.nextafter(out+np.nextafter(np.ldexp(f,-p-1),limit),limit)
    return lo,hi

def moments(table,co,wt,m,wt_types):
    d=co.shape[1]
    ids=list(combinations_with_replacement(range(d),2))
    a,b=np.array(ids).T
    assert int(abs(co).max())**2<2**50 and int(wt.max())<2**50
    z=co[:,a]*co[:,b]
    lo,hi=qbounds(m,z,ids)
    kinds=np.array([k for k,_ in wt_types])
    coeff=np.array([bounds(c/6) for k,c in wt_types])
    vals=[]
    for degree in [1,2]:
        weights=k_weights(table,lo,hi,wt,kinds,coeff,degree)
        vals.append(summed(z,weights,degree))
    l1,h1=vals[0]
    first=arb_mat(d,d)
    for i,(a,b) in enumerate(ids):first[a,b]=first[b,a]=arb(l1[i]).union(arb(h1[i]))
    powers=np.frexp(lo)[1]-1
    bucket=sum(arb(int(wt[powers==k].sum()))/6*arb(2)**(-3*int(k)) for k in np.unique(powers))
    return first,ball_matrix(*vals[1]),bucket
