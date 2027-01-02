"""Batched vertex supports for the six-dimensional proof, with absolute error allowances."""
from functools import lru_cache
from itertools import product

import numpy as np
from flint import arb, ctx
from numba import njit

from ambient import bounds
from flat_support import CONST, DEN, MAXQ, REF
from four_cover import RADIUS
from real_block_cover import CoverChart

SMALL=2.**-800


@lru_cache(1)
def exp_table():
    # Only powers of two in the integer range reduction below.
    return np.array([bounds((arb(k)/256).exp())[1] for k in range(-8192,8193)])


@njit(cache=True)
def exphi(x,table):
    assert -32.<=x<32.
    k=int(np.floor(256*x));v=x-k/256.
    # Taylor remainder e^(1/256)/24 < 1/20, for 0 <= v <= 1/256.
    return (table[8192+k]*(1.+v*(1.+v*(.5+v*(1./6.+v*.051)))))*(1.+2.**-45)


@njit(cache=True)
def vertices(lo,hi,L,powers,n,expvals):
    nv=2**n;nt=2**(len(lo)-n)
    if np.all(lo[:n]==hi[:n]):nv=1
    if np.all(lo[n:]==hi[n:]):nt=1
    V=np.empty((nv,len(L)));Y=np.ones((nt,len(powers)))
    for i in range(nv):
        for k in range(len(L)):
            z=0.;a=0.
            for j in range(n):
                w=(hi[j] if (i>>j)&1 else lo[j])*L[k,j]
                z+=w;a+=abs(w)
            V[i,k]=exphi(z+2.**-44*a+SMALL,expvals)
    for i in range(nt):
        for k in range(len(powers)):
            v=1.
            for j in range(len(lo)-n):
                x=hi[n+j] if (i>>j)&1 else lo[n+j]
                assert abs(x)<=.5
                if powers[k,j]==1:v*=x
                elif powers[k,j]==2:v*=x*x
            Y[i,k]=v
    return V,Y


@njit(cache=True)
def maximum(P,E,V,Y):
    best=-1.e150
    # In exact arithmetic the sector values before their positive scales are nonnegative.
    for j in range(len(Y)):
        a=np.empty(len(P))
        for s in range(len(P)):
            z=0.
            for k in range(len(Y[j])):z+=P[s,k]*Y[j,k]
            a[s]=z+E[s]+SMALL
        for i in range(len(V)):
            z=0.
            for s in range(len(P)):z+=V[i,s]*a[s]
            best=max(best,z)
    return best


@njit(cache=True)
def make_slot(lab,w,si,mi,scale_hi,nsec,table,slot,V,Y):
    ng=len(lab); eta=(ng+6)*2.**-48; assert eta<1.e-5 and ng*len(si)<2**27
    mult=len(si);ev=np.empty(mult)
    for k in range(mult):ev[k]=V[si[k]]*Y[mi[k]]
    coeff=np.zeros((2,nsec,len(Y)));absolute=np.zeros((2,nsec));cs=np.zeros(2)
    for i in range(ng):
        z=0.
        for v in range(mult):z+=lab[i,v]*ev[v]
        j=int(np.rint(z*scale_hi*DEN));j=max(DEN if slot<2 else DEN//2,j)
        if j>MAXQ*DEN:continue
        for o in range(2):
            cs[o]+=table[slot,j,o,0]*w[i]
            b=(table[slot,j,o,1]*w[i]*scale_hi)*(1+2.**-47)+SMALL
            for k in range(mult):
                v=b*lab[i,k];s=si[k];m=mi[k];coeff[o,s,m]+=v;absolute[o,s]+=abs(v)
    # The absolute accumulator can have up to 2^27 terms, allowing < 2^-25 relative error.
    err=absolute*(eta+2.**-37)*(1.+2.**-22)+SMALL
    return np.nextafter(cs*(1.-eta),-np.inf),coeff,err


@njit(cache=True)
def necessary(lo,hi,M,rhs,slopes,pairs,n,etab):
    for i in range(len(rhs)):
        z=0.;a=0.
        for j in range(n):
            v=M[i,j]*(hi[j] if M[i,j]>0 else lo[j]);z+=v;a+=abs(v)
        if z+2.**-44*a+SMALL < rhs[i]:return 1,i
    for k in range(len(pairs)):
        i,j=pairs[k]
        if j!=i+1:continue
        z=0.;a=0.
        for t in range(n):
            c=slopes[j,t]-slopes[i,t];v=c*(hi[t] if c>0 else lo[t]);z+=v;a+=abs(v)
        x=max(abs(hi[n+k]),abs(lo[n+k]));v=exphi(z+2.**-43*a+SMALL,etab)
        if (v+x*x)*(1.+2.**-47)+SMALL<1.:return 2,k
    return 0,0


class FastCover(CoverChart):
    def __init__(self,row,j):
        super().__init__(row,j)
        self.etab=exp_table();self.pows=np.array(self.all_monomials,np.int64);self.pairlist=np.array(self.pairs,int)
        self.chunks=np.cumsum([0]+[len(self.linear[s//2]) for s in range(4)])

    def packet(self,point,fast=True):
        slots=super().packet(point,fast,2.75,6.5) if getattr(self,'lean',False) else super().packet(point,fast)
        return [(np.ascontiguousarray(a),w,si,mi,bounds(sc)[1],ng) for a,w,si,mi,sc,ng in slots]

    def tangent(self,packet,point):
        v,y=vertices(point,point,self.log_weights,self.pows,self.n,self.etab)
        c=CONST.copy();pol=[];err=[]
        for s,args in enumerate(packet):
            z,a,e=make_slot(*args,self.table,s,v[0,self.chunks[s]:self.chunks[s+1]],y[0]);c=np.nextafter(c+z,-np.inf)
            pol.append(a);err.append(e)
        return c,np.concatenate(pol,axis=1),np.concatenate(err,axis=1)

    def check_bounds(self,support,lo,hi):
        if support is None and not self.marks:return None
        V,Y=vertices(lo,hi,self.log_weights,self.pows,self.n,self.etab)
        if support is not None:
            c,p,e=support
            a=np.nextafter([c[o]-maximum(p[o],e[o],V,Y) for o in (0,1)],-np.inf)
            if np.all(a>REF):return ['value',*map(float,a)]
        for i,(p,e,_) in enumerate(self.marks):
            # The first two groups in V are the vector slots.
            hi_bound=np.nextafter(maximum(p,e,V,Y)-10.,np.inf)
            if hi_bound<RADIUS**2:return ['D',i,float(hi_bound)]
        return None

    def geometry(self,lo,hi):
        k,i=necessary(lo,hi,self.pm,self.pb,self.slopes,self.pairlist,self.n,self.etab)
        return [('stable' if k==1 else 'pivot'),int(i)] if k else None
