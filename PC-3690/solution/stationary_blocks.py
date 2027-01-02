"""Clipped log polytopes for the comparison sublevels on a full fixed locus."""
from functools import lru_cache
from itertools import combinations,permutations,product
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import arb
from numba import njit

from ambient import bounds
from area_affine import FixedAffine,trace_upper
from flat_support import DATA,REF
from real_block_fast import exphi
from reduce_search import match_d


@lru_cache(1)
def dgram():
    D=sp.eye(5)
    for j in range(4):D[j+1,j]=-1
    D[:,4]=sp.Matrix([0,0,0,1,1])
    return D.T*D


@lru_cache(20)
def systems(key):
    A=np.array(key,np.int64);n=A.shape[1]
    I=np.array(list(combinations(range(len(A)),n)),np.int64)
    assert n<=4 and int(abs(A).max())<=8
    mat=A[I];ds=np.zeros(len(mat),np.int64)
    for perm in permutations(range(n)):
        sign=(-1)**sum(perm[i]>perm[j] for i,j in combinations(range(n),2))
        ds+=sign*mat[:,np.arange(n),perm].prod(axis=1)
    I=I[ds!=0];mat=mat[ds!=0];ds=ds[ds!=0]
    adj=np.rint(np.linalg.inv(mat)*abs(ds)[:,None,None]).astype(np.int64)
    assert np.array_equal(mat@adj,abs(ds)[:,None,None]*np.eye(n,dtype=np.int64))
    assert int(np.max(abs(adj)))<=64 and int(abs(A).max())<=8 and n<=4
    return I,adj,abs(ds),A


@njit(cache=True)
def outer_vertices(I,adj,ds,A,b):
    # Round every right side outward on a dyadic grid (A log >= b).
    # The exact integer tests include every vertex of that enlarged polytope.
    m,n=A.shape;out=[]
    assert np.max(np.abs(b))<32
    scale=2**29
    rhs=np.floor(b*scale).astype(np.int64)
    for k in range(len(I)):
        z=np.zeros(n,np.int64)
        for j in range(n):
            for h in range(n):z[j]+=adj[k,j,h]*rhs[I[k,h]]
        ok=True
        for j in range(m):
            d=-rhs[j]*ds[k]
            for h in range(n):d+=A[j,h]*z[h]
            if d<0:ok=False;break
        if ok:
            # Return the lower dyadic representative. logs() allows one grid unit.
            out.append(z//(ds[k]*(scale//2**22)))
    pts=np.empty((len(out),n),np.int64)
    for i in range(len(out)):pts[i]=out[i]
    return pts


@lru_cache(1024)
def pivot_lhs(x):
    return bounds((1-arb(float(x))**2).log())[0]


@lru_cache(7500)
def table_vertices(key,rhs,slopes_key):
    pts=outer_vertices(*systems(key),np.array(rhs,float))
    n=len(slopes_key[0])
    if not len(pts):return np.empty((0,2,5))
    rr=np.unique(pts,axis=0).astype(float)/2**22
    slopes=np.array(slopes_key,int)
    # The only floating transcendental step uses the previously checked upper exponential.
    from real_block_fast import exp_table
    return logs(rr,slopes,exp_table())


@njit(cache=True)
def logs(rr,S,exp_table):
    out=np.empty((len(rr),2,len(S)))
    for i in range(len(rr)):
        for j in range(len(S)):
            z=0.;a=0.
            for k in range(len(S[j])):z+=S[j,k]*rr[i,k];a+=abs(S[j,k])
            for b in (0,1):out[i,b,j]=exphi((1-2*b)*z+a*2.**-22+2.**-38,exp_table)
    return out


@lru_cache(3500)
def unipotents(axes,lo,hi):
    n=len(axes)
    vs=list(product(*[(l,) if l==h else (l,h) for l,h in zip(lo,hi)]))
    return shear_operands(np.array(axes,dtype=np.int64),np.array(vs,float))


@njit(cache=True)
def shear_operands(axes,values):
    out=np.empty((len(values),2,5,5))
    for k in range(len(values)):
        N=np.eye(5);B=np.eye(5)
        for j,(a,b) in enumerate(axes):N[a,b]=values[k,j]
        for j in range(1,5):
            for i in range(j-1,-1,-1):
                for h in range(i+1,j+1):B[i,j]-=N[i,h]*B[h,j]
        out[k,0]=N;out[k,1]=B.T
    return out


@njit(cache=True)
def diagonal_max(T,V,N):
    # All physical blocks in the modes with clipped logs have scalar pivots.
    m=len(T);out=np.zeros(m)
    for o in range(m):
        guard=2.**-37*(1.+np.sum(np.abs(T[o])))
        for h in range(len(N)):
            sect=np.zeros((2,5))
            for d in (0,1):
                for i in range(5):
                    t=0.
                    for j in range(5):
                        v=N[h,d,i,j]
                        if v!=0:
                            r=v*T[o,d,j,j]
                            for a in range(j):
                                if N[h,d,i,a]!=0:r+=2.*T[o,d,j,a]*N[h,d,i,a]
                            t+=r*v
                    sect[d,i]=t+guard
            for v in range(len(V)):
                q=0.
                for d in (0,1):
                    for i in range(5):q+=V[v,d,i]*sect[d,i]
                out[o]=max(out[o],q)
    return np.nextafter(out*(1.+2.**-44)+2.**-800,np.inf)


class StationaryChart(FixedAffine):
    def clip(self,lo,hi):
        rhs=self.fixed_rhs.copy();n=self.n
        for t,(i,j) in enumerate(self.pairs):
            if j==i+1:
                k=self.ind[tuple(self.slopes[j]-self.slopes[i])]
                rhs[k]=max(rhs[k],pivot_lhs(max(abs(lo[n+t]),abs(hi[n+t]))))
        for j,(p,m) in enumerate(self.box_rows):
            rhs[p]=max(rhs[p],lo[j]);rhs[m]=max(rhs[m],-hi[j])
        return table_vertices(self.rowskey,tuple(rhs),self.slopekey)

    def geometry(self,lo,hi):
        g=super().geometry(lo,hi)
        if g:return g
        if not len(self.clip(lo,hi)):return ['clipped']
        return None

    def check_bounds(self,support,lo,hi):
        if support is None and not self.marks:return None
        # At a sampled midpoint some of the reductions can fail. The exact
        # singleton value remains valid even outside the reduced polytope.
        if np.array_equal(lo,hi):
            V=logs(lo[:self.n][None],self.slopes,self.etab)
        else:
            V=self.clip(lo,hi)
            if not len(V):return ['clipped']
        N=unipotents(self.axeskey,tuple(lo[self.n:]),tuple(hi[self.n:]))
        if support is not None:
            c,T=support
            low=np.nextafter(c-diagonal_max(T,V,N),-np.inf)
            if np.all(low>REF):return ['value',*map(float,low)]
        if self.marks:
            # Selecting a center by its midpoint trace is a proposal only.
            pm=(lo+hi)*.5;w=self.slopes@pm[:self.n]
            mid=unipotents(self.axeskey,tuple(pm[self.n:]),tuple(pm[self.n:]))[0]
            met=np.stack([mid[d].T@(np.exp((1-2*d)*w)[:,None]*mid[d]) for d in (0,1)])
            scores=self.central_array.reshape(-1,50)@met.ravel()
            for i in np.argsort(scores)[:4]:
                if scores[i]>10.76001:break
                upper=np.nextafter(diagonal_max(self.central_array[i:i+1],V,N)[0]-10.,np.inf)
                if upper<.75999999:return ['stationary_D',int(i),float(upper)]
        return None

    def add_mark(self,side,raw,transform):
        key=(side,tuple(map(int,raw.flat)))
        if key in self.bank_keys:return
        self.bank_keys.add(key);super().add_mark(side,raw,transform)
        self.central_array=np.stack([m[0] for m in self.marks])

    def recognize(self,point):
        for du in (0,1):
            h=4.**.2*self.floating_metric(point,du)
            raw=np.rint(h).astype(np.int64)
            raw[np.diag_indices(5)]=2*np.rint(np.diag(h)/2).astype(np.int64)
            key=(du,tuple(raw.flat))
            if key in self.seen:continue
            self.seen.add(key)
            # A proposal can miss centers. Each accepted witness is integral.
            if min(np.diag(raw))<=0 or int(np.diag(raw).max())>50:continue
            opts=[(float(abs(h[i,j]-raw[i,j])),i,j,int(np.sign(h[i,j]-raw[i,j]))) for i in range(5) for j in range(i)]
            opts.sort(reverse=True)
            candidates=[raw]
            for _,i,j,sg in opts[:4]:
                w=raw.copy();w[i,j]+=sg;w[j,i]+=sg;candidates.append(w)
            for G in candidates:
                if np.linalg.det(G)<3.9999999 or np.linalg.det(G)>4.0000001:continue
                k=(du,tuple(G.flat))
                if k in self.bank_keys or np.linalg.eigvalsh(G)[0]<=0:continue
                U,_=match_d(G*4.**(-.2),False)
                if U is None:continue
                U=np.array(U,int);u=sp.Matrix(U)
                assert abs(u.det())==1 and u.T*sp.Matrix(G)*u==dgram()
                self.add_mark(du,G,U)


def convert(m):
    # Keep the older cover and its files reproducible.
    if isinstance(m,StationaryChart):return m
    return StationaryChart(m.record,m.index)


def prepare(m):
    assert np.all(m.ranks==1) and np.array_equal(m.ks,np.stack([np.eye(5)]*2))
    m.seen=set();m.marks=[];m.bank_keys=set();m.central_array=np.empty((0,2,5,5))
    m.axeskey=tuple(map(tuple,m.axes));m.slopekey=tuple(map(tuple,m.slopes.tolist()))
    rows=dict()
    for a,b in m.bounds_poly:rows[tuple(a)]=max(rows.get(tuple(a),-40.),b)
    eye=np.eye(m.n,dtype=np.int64)
    for a in np.vstack([eye,-eye]):
        if tuple(a) not in rows:rows[tuple(a)]=-32.
    m.rowskey=tuple(rows);m.ind={a:j for j,a in enumerate(m.rowskey)}
    m.box_rows=[(m.ind[tuple(a)],m.ind[tuple(-a)]) for a in eye]
    m.fixed_rhs=np.array(list(rows.values()),float)
