"""Simplex-cover pilot for possible global minimizers in the five-coordinate frame."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json
from time import perf_counter

import numpy as np
from numba import njit

from five_frame_faces import FACETS, facets
from five_frame_trial import DATA,root_maps,vertices
from frame_cap_trial import normalized

SYSTOLE=39/32
UPPER=1.414125
ALPHA=4.**.2
NWORDS=4
FULL_MASK=(1<<64)-1


@lru_cache(None)
def pulling(face):
    fs=facets(face)
    if not fs:
        k=face.bit_length()-1
        assert face==1<<k
        return 1,k
    return min((sum(pulling(f)[0] for f in fs if f&(1<<k)==0),k) for k in range(56) if face&(1<<k))


def simplices(face):
    ns,k=pulling(face);sub=[f for f in facets(face) if not f&(1<<k)]
    if not sub:
        yield [k]
    else:
        for f in sub:
            for r in simplices(f):yield [k,*r]


def domain(index,prism):
    vs=vertices();choices=list(simplices(FACETS[-1]));assert len(choices)==612
    ids=choices[index]
    M=np.concatenate((np.eye(5)[None],vs[ids]))
    assert len(M)==11
    if prism<0:return M
    E=np.eye(5);E[0,0]=0
    diag=[]
    for k in range(2,5):
        y=np.eye(5);y[range(k),range(k)]=1-1/k;diag.append(y)
    V=np.concatenate([M,diag])
    assert len(V)==14
    # The coefficient of the singular diagonal vertex is at most 27/100.
    return np.concatenate([V[:prism+1],.73*V[prism:]+.27*E])


def facets_of_D():
    coeffs=[]
    for i in range(5):
        others=sorted(set(range(5))-{i})
        for signs in product((-1,1),repeat=4):
            C=np.zeros((5,5));C[i,i]=1
            for j,s in zip(others,signs):C[i,j]=C[j,i]=s/2
            coeffs.append(C)
        for signs in product((-1,1),repeat=6):
            C=np.eye(5);C[i,i]=-1
            for (j,k),s in zip(combinations(others,2),signs):C[j,k]=C[k,j]=s
            coeffs.append(C)
    c=np.stack(coeffs);w,v=np.linalg.eigh(c)
    pos=(v*np.maximum(0,w)[:,None,:])@v.transpose(0,2,1)
    neg=(v*np.maximum(0,-w)[:,None,:])@v.transpose(0,2,1)
    return np.ascontiguousarray(pos),np.ascontiguousarray(neg),2*pos.trace(axis1=1,axis2=2)


@njit(cache=True)
def dot(a,b):
    s=0.
    for i in range(5):
        for j in range(5):s+=a[i,j]*b[i,j]
    return s


@njit(cache=True)
def mark(mask,k):
    mask[k//64] |= np.uint64(1)<<np.uint64(k%64)


@njit(cache=True)
def physical_cone(z,y,plus,minus,offset):
    t=np.trace(z)/5
    a=z/t;b=y*t
    diag=2*np.diag(b)-np.sum(np.abs(b),axis=1)
    gap=np.trace(b)-5
    if diag.min()>2*gap+1.e-9 and diag.sum()-2*diag.max()>4*gap+1.e-9:return True
    for i in range(len(plus)):
        if dot(plus[i],a)+dot(minus[i],b)>offset[i]-1.e-9:return False
    return True


@njit(cache=True)
def membership(a,refs,invrefs,U,invU,plus,minus,offset,limit):
    det=np.linalg.det(a);g=det**.2
    x=a/g;y=np.linalg.inv(a)*g
    mask=np.zeros(NWORDS,np.uint64)
    cut=1.e-9
    z=np.trace(x);v=np.trace(y)
    if z+v-10<limit-cut:mark(mask,0)
    if ALPHA*x[0,0]<SYSTOLE-cut:mark(mask,1)
    for j in range(57):
        forward=dot(x,invrefs[j]);reverse=dot(y,refs[j])
        s=forward+reverse-10
        if forward/5<ALPHA*x[0,0]/UPPER-cut:mark(mask,2+j)
        if j==0:continue
        if j>40:
            if s<.25-cut:mark(mask,59+j-1)
        else:
            if s<(9/16)**2-cut:mark(mask,59+j-1)
            if s<17/25-cut:
                B=invU[j-1].T@x@invU[j-1]
                Y=U[j-1]@y@U[j-1].T
                if physical_cone(B,Y,plus,minus,offset):mark(mask,115+j-1)
    k=155
    for i in range(5):
        for j in range(i):
            for sign in (-1.,1.):
                b=y[i,i]+2*sign*y[i,j]+y[j,j]
                if (z/5)*b/ALPHA<SYSTOLE-cut:mark(mask,k)
                k+=1
    return mask


@njit(cache=True)
def common(masks):
    words=masks[0].copy()
    for j in range(1,len(masks)):
        for k in range(len(words)):words[k]&=masks[j,k]
    for k in range(len(words)):
        if words[k]:
            for b in range(64):
                if words[k]&(np.uint64(1)<<np.uint64(b)):return 64*k+b
    return -1


def setup():
    refs=normalized(np.concatenate((np.eye(5)[None],vertices())))
    U=root_maps().astype(float)
    return (np.ascontiguousarray(refs),np.ascontiguousarray(np.linalg.inv(refs)),U,
            np.ascontiguousarray(np.linalg.inv(U)),*facets_of_D())


def cover(index,prism,cap,depth,limit=17/25):
    start=perf_counter();args=setup();base=domain(index,prism);lookup={};nodes=0;stats=Counter();extreme=[None,None];open_count=0;maxdepth=0
    def features(a):
        key=a.tobytes()
        if key not in lookup:
            if len(lookup)>65000:lookup.clear()
            lookup[key]=membership(a,*args,limit)
        return lookup[key]
    def visit(a,m,lv):
        nonlocal nodes,open_count,maxdepth
        nodes+=1
        maxdepth=max(maxdepth,lv)
        if nodes>cap:return
        valid=common(m)
        if valid>=0:stats[int(valid)]+=1;return
        if lv>=depth:
            open_count+=1
            if extreme[0] is None:
                extreme[0]=a.mean(axis=0).tolist()
                extreme[1]=np.max(a,axis=0).__sub__(np.min(a,axis=0)).max()
            return
        coords=a.reshape(len(a),-1);dist=np.sum((coords[:,None,:]-coords[None,:,:])**2,axis=2)
        # Prefer an edge not already enclosed by a single convex witness.
        share=np.bitwise_and(m[:,None,:],m[None,:,:]).any(axis=2)
        i,j=np.unravel_index(np.argmax(dist*(1+2*~share)),dist.shape)
        v=(a[i]+a[j])/2;z=features(v)
        for k in (i,j):
            if nodes>cap:break
            av=a[k].copy();am=m[k].copy();a[k]=v;m[k]=z
            visit(a,m,lv+1)
            a[k]=av;m[k]=am
    m=np.array([features(v) for v in base]);visit(base,m,0)
    return dict(simplex=index,prism=prism,limit=limit,nodes=nodes,open=open_count,cap=nodes>cap,depth=maxdepth,
                counts=dict(stats),first_open=extreme,seconds=perf_counter()-start)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--index',type=int,nargs='+',default=[0])
    p.add_argument('--prism',type=int,nargs='+',default=[-1]);p.add_argument('--depth',type=int,default=24)
    p.add_argument('--cap',type=int,default=40000);p.add_argument('--limit',type=float,default=17/25)
    a=p.parse_args()
    for i,j in product(a.index,a.prism):
        r=cover(i,j,a.cap,a.depth,a.limit)
        folder=DATA/'five_frame_pilots';folder.mkdir(exist_ok=True)
        (folder/f'{i}_{j}_{a.depth}_{a.limit:g}.json').write_text(json.dumps(r)+'\n')
        print(i,j,r['nodes'],r['open'],r['cap'],r['depth'],r['seconds'],flush=True)
