"""Cover the four-dimensional D-projection tori by energy and D-distance tests."""
import argparse
from fractions import Fraction
from itertools import product
import json
from time import perf_counter
import numpy as np
import sympy as sy
from flint import arb,ctx

from ambient import bounds
from flat_support import REF
from lines import ball
from rank_one_shapes import OUT
from rank_one_torus import LEFT,RIGHT,Torus,fft_enclosure

J_LIMIT=10+Fraction(21,32)


def reference(index,N):
    files=json.loads((OUT/'shapes.json').read_text())
    s=files[index];row=s['marks'][0]
    G=sy.Matrix(row['gram']);V=sy.Matrix(row['basis']);U=sy.Matrix(row['reduction']);P=sy.Matrix(row['congruence'])
    D=V.T*G*V
    q0=ball(D[0,0])/ball(G.det()).root(5)
    xx=D[:1,1:]*U*P.inv()/D[0,0]
    assert all(t.is_Integer for t in N*xx)
    packet=json.loads((OUT/f'packet_{index}.json').read_text())
    group=np.asarray(packet['automorphisms'],np.int64)
    x=np.asarray(N*xx,np.int64)
    shifts=sorted(set(map(tuple,(x@group%N).reshape(-1,4).tolist())))
    return q0,shifts


def squared_corners(A,N,shifts):
    # Each odd vector is 2N times the offset of a cubic midpoint. Its
    # corners have offsets w+s, s in {+1,-1}^4 in these integer units.
    M=np.asarray(A.adjugate(),np.int64)
    base=np.indices((N,)*4,dtype=np.int32).reshape(4,-1).T
    base=(2*base+1+N)%(2*N)-N
    E=np.asarray(list(product((-1,1),repeat=4)),np.int64)
    top=int(((E@M)*E).sum(axis=1).max())
    assert 16*(3*N+1)**2*int(abs(M).max())<2**59
    unit=np.eye(4,dtype=np.int32)
    best=None
    for delta in [np.zeros(4,dtype=np.int32),*unit,*(-unit)]:
        t=base+2*N*delta
        y=t@M
        upper=(t*y).sum(axis=1)+2*abs(y).sum(axis=1)+top
        best=upper if best is None else np.minimum(upper,best)
    near=None;u=best.reshape((N,)*4)
    for x in shifts:
        t=np.roll(u,x,axis=(0,1,2,3))
        near=t if near is None else np.minimum(near,t)
    scale=ball(A.det())**(-arb(3)/4)/(2*N)**2
    return near,scale


def distance_mask(a,b,q0,squared,factor):
    a,b=ball(a),ball(b)
    def traces(q):
        t=q/q0
        return t+1/t+4*(t.root(4)+1/t.root(4))
    baseline=max(traces(a).upper(),traces(b).upper())
    co=b*q0.root(4)+q0*b.root(4)
    cutoff=(ball(J_LIMIT)-baseline)/(co*factor)
    k=int(cutoff.lower().floor().unique_fmpz())-1
    return squared<=k,k


def energy_cells(model,l,h,mask):
    bases,coeff,_,_=model.coefficients(l,h)
    N=model.N
    weights=[int(q) for q in (model.phases**2).sum(axis=1)]
    result=[];gridmin=[];curve=[]
    for base,values in zip(bases,coeff):
        data=np.zeros((N,)*4,dtype=np.complex128)
        centers=np.asarray([float(v.mid()) for v in values])
        vv=model.phases
        data[tuple((vv%N).T)]=centers/2
        data[tuple((-vv%N).T)]=centers/2
        mass=sum(values,arb(0))
        error=sum((abs(v-arb(c)) for v,c in zip(values,centers)),arb(0))
        samples,guard=fft_enclosure(data,mass,error,model.rev,model.omega)
        small=samples
        for axis in range(4):small=np.minimum(small,np.roll(small,-1,axis=axis))
        minvalue=arb(float(small[~mask].min())) if np.any(~mask) else arb(0)
        correction=arb.pi()**2/(2*N**2)*sum((v*k for v,k in zip(values,weights)),arb(0))
        result.append(bounds(base+mass+minvalue-guard-correction)[0]);gridmin.append(bounds(minvalue-guard)[0])
        curve.append(bounds(correction)[1])
    return result,gridmin,curve


def run(i,N,K,depth,excess):
    start=perf_counter();ctx.prec=144
    q0,shifts=reference(i,N);packet=json.loads((OUT/f'packet_{i}.json').read_text())
    obj=Torus(packet,Fraction(0),N,K)
    A=sy.Matrix(packet['gram']);near,fac=squared_corners(A,N,shifts)
    cells=[];stack=[(LEFT,RIGHT,0)]
    while stack:
        l,h,d=stack.pop()
        mask,k=distance_mask(l,h,q0,near,fac)
        low,grid,curve=energy_cells(obj,l,h,mask)
        if d<depth and np.any(np.asarray(low)<REF+excess):
            mid=(l+h)/2;stack.extend(((mid,h,d+1),(l,mid,d+1)))
        else:
            cells.append(dict(l=str(l),h=str(h),threshold=k,inside=int(mask.sum()),outside=int((~mask).sum()),lower=low,grid=grid,curvature=curve))
    z=dict(shape=i,N=N,K=K,jlimit=str(J_LIMIT),centers=shifts,scale=bounds(q0),excess=excess,maxdepth=depth,cells=cells,seconds=perf_counter()-start)
    name=OUT/f'd_cover_{i}_{N}_{K}_{depth}.json';name.write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(i,N,K,len(cells),np.min([v['lower'] for v in cells],axis=0),z['seconds'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('indices',type=int,nargs='+')
    ap.add_argument('--grid',type=int,default=16);ap.add_argument('--K',type=int,default=5)
    ap.add_argument('--depth',type=int,default=7);ap.add_argument('--excess',type=float,nargs=2,default=[.06,.016])
    a=ap.parse_args()
    for i in a.indices:run(i,a.grid,a.K,a.depth,a.excess)
