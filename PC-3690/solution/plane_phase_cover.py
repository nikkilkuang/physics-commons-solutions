"""Outward rectangular cover on a normalized ternary projected lattice at a minimum."""
import argparse
import json
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb
from numba import njit
from plane_phase_geometry import cliques
from plane_phase_mesh import masks, binary_rows, feasible_mesh


def ar(q):
    q=F(q);return arb(q.numerator)/q.denominator


def lower(z):return np.nextafter(float(z.lower()),-np.inf)
def upper(z):return np.nextafter(float(z.upper()),np.inf)


def binary_table(area,N=96):
    # In each normalized binary bin (shortest b, reduced shear x), test the three phases
    # for u, v and u-v at the shortest projected ternary line.
    bmax=upper(2/arb(3).sqrt());bins=np.linspace(1.,bmax,97)
    shapes=[]
    for l,h in zip(bins[:-1],bins[1:]):
        active=[]
        for j in range(32):
            lo=arb(j)/64;hi=arb(j+1)/64
            b2=1/arb(l)+arb(h)*hi**2
            if b2<arb(l):continue
            b3=1/arb(l)+arb(h)*(1-lo)**2
            active.append([h,upper(b2),upper(b3)])
        shapes.append(np.array(active))
    ends=np.linspace(1,9/8,N+1);caps=[]
    for s in ends[1:]:
        cap=1.
        for hi,z in zip(bins[1:],shapes):
            if not len(z):continue
            scale=upper(arb(s)/ar(area));d=np.maximum(0.,np.nextafter(1.-np.nextafter(scale*z,np.inf),-np.inf))
            roots=np.nextafter(np.sqrt(d),-np.inf)
            sums=np.nextafter(np.nextafter(roots[:,0]+roots[:,1],-np.inf)+roots[:,2],-np.inf)
            if np.any((roots.max(axis=1)<=.5)&(sums<=1.)): cap=hi
        caps.append(cap)
    return ends,np.array(caps),bmax


@njit(cache=True)
def phase_test(d,t):
    for i,sh in enumerate(t):
        good=True
        for cycle in sh:
            v=0.
            for j in cycle:v+=d[j]
            if v<=1.00000000001:
                good=False;break
        if good:return i+1
    return 0


@njit(cache=True)
def bound_node(lo,hi,v,t3,t4,t5,area_lo,D,cut,ends,caps,bmax,bin_test,grid,binary):
    a,b,x,y,z=lo;A,B,X,Y,Z=hi
    # All five independent coordinates are dyadic box endpoints. All intermediate
    # magnitudes are bounded by 50 within the initial rectangle. A fixed outward
    # allowance 1e-11 below exceeds the elementary binary64 errors in these rows.
    eps=1.e-11
    cl=D[0]/(A*B)-eps;ch=D[1]/(a*b)+eps
    if ch+B*Z*Z<b-eps or B+A*X*X<a-eps:return 1
    cap=bmax
    if bin_test and A<=ends[-1]:
        k=np.searchsorted(ends,A,side='left')-1
        cap=caps[max(0,min(len(caps)-1,k))]
    d=np.empty(len(v));squared=np.empty(len(v));prod=[x*z-Y,X*Z-y]
    for i,u in enumerate(v):
        j,k,m=u
        # Complete-square factors are affine (the dual's only mixed product is x*z >= 0).
        r=j+min(k*x,k*X)+min(m*y,m*Y);s=j+max(k*x,k*X)+max(m*y,m*Y)
        w=k+min(m*z,m*Z);z1=k+max(m*z,m*Z)
        q=A*max(r*r,s*s)+B*max(w*w,z1*z1)+ch*m*m+eps
        squared[i]=q
        if q<a-eps:return 2
        r=k-max(j*x,j*X);s=k-min(j*x,j*X)
        w=m-max(k*z,k*Z)+min(j*prod[0],j*prod[1]);z1=m-min(k*z,k*Z)+max(j*prod[0],j*prod[1])
        qstar=j*j/a+max(r*r,s*s)/b+max(w*w,z1*z1)/cl+eps
        if qstar<cut:return 3
        arg=1-cap*q/area_lo-eps
        d[i]=max(0.,sqrt(max(0.,arg))-eps)
        if d[i]>.50000000001:return 4
    if phase_test(d,t3):return 5
    if phase_test(d,t4):return 6
    if phase_test(d,t5):return 7
    if grid.shape[1]>2 and not feasible_mesh(squared,v,grid,binary,area_lo):return 8
    return 0


@njit(cache=True)
def tree(startlo,starthi,v,t3,t4,t5,area_lo,D,cut,ends,caps,bmax,bin_test,grid,binary,maxdepth,limit):
    stack=[(startlo,starthi,0)];counts=np.zeros(10,np.int64);nodes=0;deep=0
    low=np.empty(5);high=np.empty(5)
    while stack:
        lo,hi,depth=stack.pop();nodes+=1;deep=max(deep,depth)
        k=bound_node(lo,hi,v,t3,t4,t5,area_lo,D,cut,ends,caps,bmax,bin_test,grid,binary)
        if k:counts[k]+=1;continue
        if depth>=maxdepth or nodes>=limit:
            counts[9]+=1;low=lo;high=hi;break
        j=np.argmax((hi-lo)*np.array([1.6,1.5,1.45,1.0,1.15]));m=(lo[j]+hi[j])/2
        l=lo.copy();l[j]=m;h=hi.copy();h[j]=m
        stack.append((l,hi,depth+1));stack.append((lo,h,depth+1))
    return counts,nodes,deep,low,high


def run(area,bin_test,depth,limit,mesh=0):
    at=perf_counter();vq,cs=cliques();ends,caps,bmax=binary_table(area)
    A=ar(area);D=1/A**2
    assert (arb(9)/8)**3>(arb(4)/3)**3/A**2 and 2/(arb(3).sqrt()*A)<arb(7)/8
    floor=ar(F(39,32))*(A**2/2).root(3)
    res=tree(np.array([1,.75,0.,-.5,0.]),np.array([1.125,.875,.5,.5,.5]),vq,cs[3],cs[4],cs[5],
             lower(A),np.array([lower(D),upper(D)]),lower(floor),ends,caps,bmax,bin_test,masks(vq,mesh),binary_rows(),depth,limit)
    nums,n,deep,l,h=res
    return dict(area=str(area),binary_projection=bin_test,mesh=mesh,nodes=n,depth=deep,counts=nums.tolist(),
                open=bool(nums[-1]),witness=[l.tolist(),h.tolist()] if nums[-1] else None,seconds=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('area',type=F);p.add_argument('--no-binary',action='store_true')
    p.add_argument('--depth',type=int,default=72);p.add_argument('--limit',type=int,default=20000000);p.add_argument('--out',type=Path)
    p.add_argument('--mesh',type=int,default=0)
    a=p.parse_args();z=run(a.area,not a.no_binary,a.depth,a.limit,a.mesh)
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print(z)
