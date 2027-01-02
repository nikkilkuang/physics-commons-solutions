"""Certified sign test of a finite six-dimensional cosine polynomial using half-circle charts."""
import argparse
import json
from functools import lru_cache
from itertools import product
from math import comb, floor, gcd
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit

from ewald import energy
from flat_support import DATA
from parabolic23 import Expansion,gram
from parabolic32 import dual_constant,dual_modes
from shear_grid import minimum_section

UNIT=1<<36


def numerators(d):
    den=np.array([comb(2*d,j) for j in range(2*d+1)],np.int64)
    co=np.zeros((2*d+1,2*d+1),np.int64)
    for j in range(2*d+1):
        for w in range(-d,d+1):
            co[j,w+d]=sum((-1)**(j-r)*comb(d+w,r)*comb(d-w,j-r)
                          for r in range(max(0,j-d+w),min(j,d+w)+1))
    assert np.all(abs(co)<=den[:,None])
    return co,den


@njit(cache=True)
def transform(base,stride,co,den,half):
    n=len(den)
    dst=np.empty_like(base)
    d=n//2
    for i in range(len(base)//(n*stride)):
        off=i*stride*n
        for j in range(n):
            for k in range(stride):
                r=0
                for h in range(n):
                    v=base[off+h*stride+k]*co[j,h]
                    r+=-v if (half and (h-d)%2) else v
                dst[off+j*stride+k]=r//den[j]
    return dst


@njit(cache=True)
def split(table,stride,n):
    left=np.empty_like(table);right=np.empty_like(table)
    temp=np.empty(n,np.int64)
    for i in range(len(table)//(n*stride)):
        off=i*stride*n
        for j in range(stride):
            for k in range(n):temp[k]=table[off+k*stride+j]
            for u in range(n):
                left[off+u*stride+j]=temp[0]
                right[off+(n-1-u)*stride+j]=temp[n-1-u]
                for k in range(n-1-u):
                    temp[k]=(temp[k]+temp[k+1])//2
    return left,right


@njit(cache=True)
def visit(table,strides,dims,corners,goal,maxdepth,cap,axis_weight):
    stack=[(table,np.zeros(6,np.int64),0)]
    total=closed=depth=0;minimum=np.int64(1<<60)
    while stack:
        a,levels,d=stack.pop()
        total+=1;depth=max(depth,d)
        val=a.min()
        if val>=0 and a[corners].min()>0:
            closed+=1;minimum=min(minimum,val);continue
        if total>cap or d>=maxdepth or a[corners].min()< -goal:
            return total,closed,1,depth,minimum,val
        # Bisect near the worst interior control, choosing a wide eligible direction.
        pos=np.argmin(a);idx=0;best=-1.
        for j in range(6):
            v=(pos//strides[j])%dims[j]
            f=(int(v>0 and v<dims[j]-1)+.26)*axis_weight[j]*2.**(-levels[j])
            if f>best:
                best=f;idx=j
        left,right=split(a,strides[idx],dims[idx])
        levels[idx]+=1
        stack.append((right,levels.copy(),d+1));stack.append((left,levels.copy(),d+1))
    return total,closed,0,depth,minimum,0


def chart_tables(freq,co,den,dims,strides,offset):
    poly=np.zeros(int(np.prod(dims)),np.int64)
    center=dims//2
    np.add.at(poly,(freq+center)@strides,co)
    poly[int(center@strides)]+=offset
    coords=np.indices(tuple(dims),dtype=np.int16).reshape(6,-1)
    parity=coords.sum(axis=0)%4
    corners=np.where(np.all((coords==0)|(coords==dims[:,None]-1),axis=0))[0]
    stages=[numerators(n//2) for n in dims]
    stack=[(0,poly,0,0)]
    # Each convolution row has sum of absolute coefficients at most its dimension.
    # The transform rounds down along signed intermediate axes. Enclose both errors.
    err=0
    for n in dims:
        err=int(n)*err+1
    assert max(max(map(int,t[1])) for t in stages)*(sum(map(abs,map(int,co)))+abs(offset)+err)*int(max(dims))<1<<61
    while stack:
        axis,t,mask,dep=stack.pop()
        if axis<len(dims):
            for digit in (0,1):
                b=transform(t,int(strides[axis]),*stages[axis],digit)
                stack.append((axis+1,b,mask*2+digit,dep+1))
        else:
            b=t.copy()
            b[parity==2]*=-1
            b-=err
            b[(parity%2)==1]=0
            yield mask,b,corners


def polynomial(freq,co,offset,degree,cap,depth,charts=None):
    dims=2*np.array(degree,np.int64)+1
    strides=np.array([np.prod(dims[j+1:],dtype=np.int64) for j in range(6)])
    weight=np.sqrt(1.e-6+np.array([sum(int(w)*int(v[j])**2 for w,v in zip(co,freq)) for j in range(6)],float)/UNIT)
    rows=[]
    for mask,f,corners in chart_tables(freq,co,None,dims,strides,offset):
        if charts is not None and mask not in charts:
            continue
        # If a corner is very negative, the present minorant cannot close this proof.
        n,g,b,d,low,v=visit(f,strides,dims,corners,1000000,depth,cap,weight)
        rows.append(dict(mask=mask,nodes=n,closed=g,open=b,depth=d,least=low,last=v))
    return rows


def half_chart_demo(i,obj,degree,goal,cap,threshold,cut,charts=None):
    t=perf_counter()
    row=json.loads((DATA/'rank23_shapes.json').read_text())[i]
    H=np.array(row['H']);H=np.linalg.inv(H) if row['side'] else H
    section=minimum_section(H)
    B=np.array(section['B']);C=np.array(section['C']);o=section['side'];k=1+int(obj=='Wilson')
    f=Expansion(B,C,cut,16)
    ct=(dual_constant(B,C) if o else f.const)[k]
    a=(dual_modes(B,C,f.freq) if o else f.coeff)[:,k]
    keep=np.all(abs(f.freq)<=np.array(degree),axis=1)&(a>=threshold)
    load=np.floor(a[keep]*UNIT).astype(np.int64)
    m=gram(B,C,np.zeros((2,3)))
    zero=energy(np.linalg.inv(m) if o else m,5.5,13.)[k]
    off=floor((2*ct-zero-goal)*UNIT)+int(load.sum())
    build=perf_counter()-t
    now=perf_counter()
    rows=polynomial(f.freq[keep],load,off,degree,cap,80,charts)
    return dict(i=i,obj=obj,section=section,degree=degree,threshold=threshold,goal=goal,cap=cap,
                cut=cut,build=build,cover=perf_counter()-now,rows=rows,
                missed=zero-ct-load.sum()/UNIT,count=len(load))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--index',type=int,default=29)
    p.add_argument('--obj',default='Wilson');p.add_argument('--degree',type=int,nargs='+',default=[2])
    p.add_argument('--goal',type=float);p.add_argument('--cap',type=int,default=40000)
    p.add_argument('--cut',type=float,default=22.);p.add_argument('--threshold',type=float,default=.000005)
    p.add_argument('--charts',type=int,nargs='+');p.add_argument('--out',type=Path)
    a=p.parse_args();degree=a.degree*6 if len(a.degree)==1 else a.degree
    assert len(degree)==6
    r=half_chart_demo(a.index,a.obj,degree,a.goal or (26.23153 if a.obj=='Wilson' else 68.831071),
                      a.cap,a.threshold,a.cut,a.charts)
    print({k:v for k,v in r.items() if k not in ('rows','section')},
          'nodes',sum(z['nodes'] for z in r['rows']),'open',[z['mask'] for z in r['rows'] if z['open']],flush=True)
    if a.out:a.out.write_text(json.dumps(r)+'\n')
