"""Monotone radial endpoints for first variations and two kinds of flat curvature."""
from functools import lru_cache
import numpy as np
from numba import njit

from critical_three_jets import tables
from critical_three_models import radial_index
from four_flat_cover import scales
from four_flat_jets import PAIRS


@lru_cache(1)
def radial_tables():
    # The existing coefficient errors enclose each Horner evaluation throughout its cell.
    return np.ascontiguousarray(tables()[:, :, 0])


@njit(cache=True)
def endpoint(T,q):
    k,start=radial_index(q)
    assert 0<=k<T.shape[1] and q>=.125
    d=q-start
    out=np.empty((2,2))
    for order in range(2):
        coeff=T[order,k];v=coeff[5]
        for j in range(4,-1,-1):v=v*d+coeff[j]
        er=coeff[6]
        out[order,0]=np.nextafter(v-er,-np.inf)
        out[order,1]=np.nextafter(v+er,np.inf)
    return out


@njit(cache=True)
def accumulate(T,Z,w,ls,hs,plane,side,chosen):
    z=np.zeros((3,10,2));gross=0.
    assert len(w)<2**24
    ij=np.empty((5,5),np.int64)
    for k in range(10):
        i,j=PAIRS[k];ij[i,j]=ij[j,i]=k
    for n in range(len(w)):
        l=Z[n]*ls;h=Z[n]*hs
        ql=sum(l)*(1-2.**-44)-2.**-800;qh=sum(h)*(1+2.**-44)+2.**-800
        lo,hi=endpoint(T,ql),endpoint(T,qh)
        # The signed first derivative is increasing and the second decreasing.
        f0,f1=lo[0,0],min(0.,hi[0,1]);s0,s1=max(0.,hi[1,0]),lo[1,1]
        assert f0<=f1 and s0<=s1
        gross+=w[n]*((-f0)*qh+s1*qh*qh)
        for k in range(10):
            if chosen>=0 and k!=chosen:continue
            i,j=PAIRS[k]
            if plane:
                a=b=A=B=other=Other=0.
                for u in range(5):
                    if u==i or u==j:continue
                    a+=l[ij[i,u]];A+=h[ij[i,u]];b+=l[ij[j,u]];B+=h[ij[j,u]]
                    for v in range(u):
                        if v!=i and v!=j:other+=l[ij[u,v]];Other+=h[ij[u,v]]
                c,C=l[k],h[k]
            else:a,A,b,B,c,C,other,Other=l[i],h[i],l[j],h[j],0.,0.,0.,0.
            d,D=a-B,A-b
            sl=0. if d<=0<=D else min(d*d,D*D)
            sh=max(d*d,D*D)
            if side:d,D=-D,-d
            z[0,k,0]+=w[n]*(f0*D if D>=0 else f1*D)
            z[0,k,1]+=w[n]*(f1*d if d>=0 else f0*d)
            t,Tp=a+b,A+B
            z[1,k,0]+=w[n]*(s0*sl+f0*Tp);z[1,k,1]+=w[n]*(s1*sh+f1*t)
            shearlow=max(0.,2*(a*b-C*Other));shearhigh=max(0.,2*(A*B-c*other))
            z[2,k,0]+=w[n]*(s0*shearlow+f0*(.5*Tp))
            z[2,k,1]+=w[n]*(s1*shearhigh+f1*(.5*t))
    # Each row uses nonnegative sums of at most ten terms. Allow absolute
    # cancellation error in both the signed first variation and the Plücker identity.
    error=gross*((len(w)+256)*2.**-47)+2.**-720
    z[:,:,0]-=error;z[:,:,1]+=error
    return z


def jet(packet,l,h,chosen=-1):
    data,err=packet;t=radial_tables();z=np.zeros((3,10,2))
    l=tuple(map(int,l));h=tuple(map(int,h))
    for s,(Z,w,c) in enumerate(data):
        lo,hi=scales(s%2,s//2,l,h)
        lo=np.nextafter(lo*c[0],-np.inf);hi=np.nextafter(hi*c[1],np.inf)
        vv=accumulate(t[s],Z,w,lo,hi,s>=2,s%2,chosen)
        z[:,:,0]=np.nextafter(z[:,:,0]+vv[:,:,0],-np.inf)
        z[:,:,1]=np.nextafter(z[:,:,1]+vv[:,:,1],np.inf)
    z[:,:,0]=np.nextafter(z[:,:,0]-err[:,None],-np.inf)
    z[:,:,1]=np.nextafter(z[:,:,1]+err[:,None],np.inf)
    return z
