"""Vertex diagnostic for a fixed trace band of the five-coordinate frame."""
import argparse
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd,lcm
from time import perf_counter
import json

import numpy as np
import sympy as sp
from flint import arb
from PyNormaliz import Cone, NmzSetNumberOfNormalizThreads

from flat_support import DATA
from five_frame_trial import vertices
from verify_spectral import A

TRI=list(combinations(range(5),2))
DIRECTIONS=[]
for i in range(4):
    E=sp.zeros(5);E[i,i]=1;E[4,4]=-1;DIRECTIONS.append(E)
for i,j in TRI:
    E=sp.zeros(5);E[i,j]=E[j,i]=1;DIRECTIONS.append(E)
BASE=sp.zeros(5);BASE[4,4]=5
EYE=sp.eye(5)


def below(value):
    den=2**15
    return Q(int((value*den).lower().floor().unique_fmpz()),den)


def linear(matrix,offset=0):
    A=sp.Matrix(matrix)
    return tuple(Q(sum(v*w for v,w in zip(A,B)))+d for B,d in zip([*DIRECTIONS,BASE],[0]*14+[offset]))


def make(lo,hi,order,mark):
    lo,hi=Q(lo),Q(hi)
    rows=[]
    def push(H,c=0):
        row=linear(H,c)
        d=lcm(*(v.denominator for v in row))
        raw=tuple(int(v*d) for v in row)
        if any(raw[:-1]):
            g=gcd(*raw)
            rows.append(tuple(v//g for v in raw))
        else:assert raw[-1]>=0
    di=[EYE[:,i]*EYE[:,i].T for i in range(5)]
    if order=='diagonal':
        for i in range(4):push(di[i+1]-di[i])
        shortest=0
        for u in product((-1,1),repeat=4):
            v=sp.Matrix((1,*u));push(v*v.T-4*di[4])
        for j in range(1,5):push(EYE[:,0]*EYE[:,j].T)
    else:
        shortest=mark
        for i in range(5):
            push(di[i]-di[shortest])
            for u in product((-1,1),repeat=4):
                v=sp.Matrix((1,*u));push(v*v.T-4*di[i])
        for j in range(1,4):push(EYE[:,0]*(EYE[:,j]-EYE[:,j+1]).T)
        push(EYE[:,0]*EYE[:,4].T)
        for i,j in TRI:
            if i>0:
                for e in (-1,1):push(EYE[:,0]*EYE[:,1].T+e*EYE[:,i]*EYE[:,j].T)
    for i,j in TRI:
        for e in (-1,1):
            if order=='diagonal':push(di[i]+2*e*EYE[:,i]*EYE[:,j].T)
            else:
                for k in (i,j):push(di[k]+2*e*EYE[:,i]*EYE[:,j].T)
    fac=arb(4).root(5)
    push(di[shortest],-below((arb(39)/32)/(fac*A(hi))))
    push(-di[shortest],-below(-A(Q('1.414125'))/(fac*A(lo))))
    # Forward trace floors follow from shape >=.70 or .25. Use slightly
    # weaker outward rational floors to inspect the full linear relaxation.
    for j,v in enumerate(vertices()):
        V=sp.Matrix(np.rint(4*v).astype(int))/4
        floor=Q('1.05724') if j<40 else Q('1.02223')
        push(V.inv(),-below(5*A(floor)/(A(Q(V.det())).root(5)*A(hi))))
    return sorted(set(rows))


def execute(a):
    at=perf_counter();rows=make(a.lo,a.hi,a.order,a.mark)
    print('inequalities',len(rows),'built',perf_counter()-at,flush=True)
    NmzSetNumberOfNormalizThreads(1)
    m=Cone(inhom_inequalities=[list(r) for r in rows])
    vertices0=m.VerticesOfPolyhedron()
    print('rays',len(m.ExtremeRays()),'vertices',len(vertices0),'seconds',perf_counter()-at,flush=True)
    result=dict(args=vars(a),rows=len(rows),vertices=len(vertices0),elapsed=perf_counter()-at)
    if vertices0:
        pts=np.array([[v/vs[-1] for v in vs[:-1]] for vs in vertices0])
        B=np.array(BASE,float)+np.einsum('ni,ijk->njk',pts,np.array(DIRECTIONS,float))
        d=np.linalg.det(B);valid=d<=float(a.lo)**-5
        result.update(lowdet=int(valid.sum()),minimum=float(d.min()),actual_scale_max=float(d.min()**-.2))
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--lo',default='1.07');p.add_argument('--hi',default='1.075')
    p.add_argument('--order',choices=['diagonal','edge'],default='diagonal');p.add_argument('--mark',type=int,default=0)
    a=p.parse_args();z=execute(a)
    (DATA/f'frame_trace_{a.lo}_{a.order}_{a.mark}.json').write_text(json.dumps(z)+'\n')
    print(z,flush=True)
