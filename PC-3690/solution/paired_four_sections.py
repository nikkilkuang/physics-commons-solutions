"""Peak-area tests for the two rank-four sections of a competing rank-five minimum."""
import argparse
import json
from fractions import Fraction
from itertools import product
from math import ceil,floor,sqrt
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit

from flat_support import DATA


PAD=2.**-37
KPEAK=2/sqrt(3)
AP= sqrt(1.5)
# The phase for a horizontal vector u is det(u,Xv). Order the four coordinates by rows.
HROWS=np.array([(1,0),(0,1),(1,-1),(1,1)],np.int64)
VROWS=HROWS.copy()
PHASE=np.array([np.outer((-u[1],u[0]),v).ravel() for u in HROWS for v in VROWS])
CENTER=np.array([1.,-1.,1.,-1.])/3
LIFTS=np.array(list(product((-1,0,1), repeat=4)),np.int64)


@njit(cache=True)
def binary_upper(k,K,x,X,s,t):
    return K*max(abs(s+x*t),abs(s+X*t))**2+t*t/k+PAD


@njit(cache=True)
def tighten(lo,hi,alow):
    # Variables k,l,x,y, and four shear coordinates. Use Gauss and mixed planes.
    required=.75*alow**2-PAD
    lo[0]=max(lo[0],required/hi[1]-PAD);lo[1]=max(lo[1],required/hi[0]-PAD)
    for j in (0,1):
        lo[j+2]=max(lo[j+2],sqrt(max(0.,1-1/lo[j]**2-PAD))-PAD)
        hi[j]=min(hi[j],1/sqrt(1-hi[j+2]**2)+PAD)
    if max(lo-hi)>0:return 1
    d=np.empty(16)
    for i,u in enumerate(HROWS):
        a=binary_upper(lo[0],hi[0],lo[2],hi[2],u[0],u[1])
        for j,v in enumerate(VROWS):
            b=binary_upper(lo[1],hi[1],lo[3],hi[3],v[0],v[1])
            r=sqrt(max(0.,1-a*b/(alow**2)-PAD))-PAD
            if r>.5+PAD:return 2
            d[i*4+j]=max(0.,r)
    # A,b,A-b supply three sites on each horizontal or vertical circle.
    for i in range(4):
        if d[i*4]+d[i*4+1]+max(d[i*4+2],d[i*4+3])>1+PAD:return 3
        if d[i]+d[4+i]+max(d[8+i],d[12+i])>1+PAD:return 3
    for _ in range(4):
        for h in range(16):
            if d[h]<=0:continue
            co=PHASE[h]
            shift=lo[4:]*co;upper=hi[4:]*co
            z=np.minimum(shift,upper);Z=np.maximum(shift,upper);mn=z.sum();mx=Z.sum()
            # The admissible union is [m+d, m+1-d] on each period.
            first=ceil(mn-1+d[h]-PAD);last=floor(mx-d[h]+PAD)
            if last<first:return 4
            l=max(mn,first+d[h]-PAD);r=min(mx,last+1-d[h]+PAD)
            for j,c in enumerate(co):
                if not c:continue
                s=l-(mx-Z[j])-PAD;t=r-(mn-z[j])+PAD
                if c<0:s,t=-t,-s
                lo[4+j]=max(lo[4+j],s);hi[4+j]=min(hi[4+j],t)
            if max(lo-hi)>0:return 4
    return 0


@njit(cache=True)
def bilinear_max(k,K,x,X,l,L,y,Y,dl,dh):
    # Positive trace tr(M0^-1 Delta^t B0 Delta). Each linear component in
    # Delta,x,y is multi-affine, so its range is attained at vertices.
    mx=(x+X)/2;ex=(X-x)/2;my=(y+Y)/2;ey=(Y-y)/2
    w=(dl+dh)/2;er=(dh-dl)/2
    a=w[0]+mx*w[2];ea=er[0]+abs(mx)*er[2]+ex*(abs(w[2])+er[2])+PAD
    b=w[1]+mx*w[3];eb=er[1]+abs(mx)*er[3]+ex*(abs(w[3])+er[3])+PAD
    c=w[3]-my*w[2];ec=er[3]+abs(my)*er[2]+ey*(abs(w[2])+er[2])+PAD
    f=b-my*a;ef=eb+abs(my)*ea+ey*(abs(a)+ea)+PAD
    return K/l*(abs(a)+ea)**2+(abs(w[2])+er[2])**2/(k*l)+K*L*(abs(f)+ef)**2+L/k*(abs(c)+ec)**2+8*PAD


@njit(cache=True)
def det_upper(l,h):
    a,b,c,d=(l+h)/2
    x,y,z,w=(h-l)/2
    return abs(a*d-b*c)+(abs(a)+x)*w+abs(d)*x+(abs(b)+y)*z+abs(c)*y+PAD


@njit(cache=True)
def rank_two(lo,hi,amin,amax):
    # A lift with projection basis the identity. Only small integral lifts are needed for exclusion.
    t=(lo[4:]+hi[4:])/2
    for off in LIFTS:
        if np.max(np.abs(t+off))>.85:continue
        l,h=lo[4:]+off,hi[4:]+off
        val=1/amin**2+amin**2*det_upper(l,h)**2+bilinear_max(lo[0],hi[0],lo[2],hi[2],lo[1],hi[1],lo[3],hi[3],l,h)
        if val<amin**2-16*PAD:return True
    return False


@njit(cache=True)
def chord(lo,hi,amin,amax):
    # A includes the marked binary area; take the endpoint farther from the D4 area.
    K=KPEAK
    D=max(amin/AP+AP/amin,amax/AP+AP/amax)+PAD
    core=0.
    for j in (0,1):
        l,h=lo[j],hi[j]
        core+=max(l/K+K/l,h/K+K/h)+h*K*(.5-lo[j+2])**2+PAD
    best=100.
    for sign in (-1,1):
        u=(lo[4:]+hi[4:])/2-sign*CENTER
        z=np.rint(u)
        l=lo[4:]-sign*CENTER-z-PAD;h=hi[4:]-sign*CENTER-z+PAD
        a=bilinear_max(lo[0],hi[0],lo[2],hi[2],K,K,.5,.5,l,h)
        b=bilinear_max(K,K,.5,.5,lo[1],hi[1],lo[3],hi[3],l,h)
        best=min(best,D*core-8+AP*amax*(a+b)+32*PAD)
    return best


@njit(cache=True)
def cover(amin,amax,rad,cap,dep,lo0,hi0):
    counts=np.zeros(10,np.int64);nn=0;depth=0;maxdist=0.
    stack=[(lo0.copy(),hi0.copy(),0)]
    while stack:
        l,h,d=stack.pop();nn+=1;depth=max(depth,d)
        t=tighten(l,h,amin)
        if t:counts[t]+=1;continue
        top=chord(l,h,amin,amax)
        if top<rad*rad-PAD:
            counts[5]+=1;maxdist=max(maxdist,sqrt(max(0.,top)));continue
        if rank_two(l,h,amin,amax):counts[6]+=1;continue
        if nn>=cap or d>=dep:
            counts[9]+=1;return nn,depth,counts,maxdist,l,h,top
        axes=np.array([1.45,1.45,.85,.85,1.,1.,1.,1.])
        j=np.argmax((h-l)*axes);m=(l[j]+h[j])/2
        a=l.copy();b=h.copy();a[j]=m;b[j]=m
        stack.append((a,h,d+1));stack.append((l,b,d+1))
    return nn,depth,counts,maxdist,lo0,hi0,0.


def run(amin,amax,rad,cap,depth):
    lo=np.array([.875,.875,0.,0.,0.,-.5,-.5,-.5]);hi=np.array([1.16,1.16,.5,.5,.5,.5,.5,.5])
    at=perf_counter()
    r=cover(amin-PAD,amax+PAD,rad,cap,depth,lo,hi)
    nn,dp,c,dist,l,h,top=r
    return dict(amin=amin,amax=amax,radius=rad,nodes=nn,depth=dp,counts=c.tolist(),closed=not bool(c[9]),
                largest_closed_radius=dist,open_box=[l.tolist(),h.tolist()] if c[9] else None,
                open_chord=top,seconds=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--amin',type=float,default=1.2035);p.add_argument('--amax',type=float,default=1.22475)
    p.add_argument('--radius',type=float,default=.19);p.add_argument('--cap',type=int,default=2000000)
    p.add_argument('--depth',type=int,default=100);p.add_argument('--out',type=Path);a=p.parse_args()
    rec=run(a.amin,a.amax,a.radius,a.cap,a.depth)
    if a.out:a.out.write_text(json.dumps(rec)+'\n')
    print(rec,flush=True)
