"""Projective polytopes of ordered successive-minimal bases in the rank-five comparison."""
import argparse
from fractions import Fraction as Q
from itertools import combinations,product
import json
from math import gcd
from time import perf_counter

import numpy as np
from PyNormaliz import Cone

from flat_support import DATA

EDGES=list(combinations(range(5),2))
LIM=Q(39,32)
FOLDER=DATA/'successive_cones'


def system(code, cap=1, truncated=True):
    signs=np.array([1]*4+[(1-2*((code>>i)&1)) for i in range(6)],int)
    I=np.eye(15,dtype=int);rows=[I[0]]+[I[i+1]-I[i] for i in range(4)]+list(I[5:])
    # Variables are the five nondecreasing squared lengths and ten unsigned cross terms.
    if truncated:
        k=4+8/LIM**5
        # Round the sum bound outwards to a dyadic value (independent of the basis index).
        v=(k.numerator*32//k.denominator+1)*I[0]-32*I[:5].sum(0)
        rows.append(v)
    for z in product(range(-cap,cap+1),repeat=5):
        if not any(z) or next(v for v in z if v)<0 or gcd(*z)!=1:continue
        j=max(i for i in range(5) if z[i]);v=np.array(z)
        row=np.r_[v*v,2*signs*np.array([v[a]*v[b] for a,b in EDGES])]-I[j]
        if row[5:].min()>=0:continue
        rows.append(row//gcd(*row))
    return np.unique(rows,axis=0),signs


def run(code,cap,trunc,save):
    L,s=system(code,cap,trunc);start=perf_counter();cone=Cone(inequalities=L.tolist());r=cone.ExtremeRays();p=perf_counter()-start
    V=np.array(r,dtype=np.int64);assert np.all(V[:,4]>0) and (L@V.T).min()>=0
    M=np.zeros((len(V),5,5));M[:,np.arange(5),np.arange(5)]=V[:,:5]
    for k,(i,j) in enumerate(EDGES):M[:,i,j]=M[:,j,i]=V[:,5+k]*s[k]
    M/=V[:,4,None,None];ds=np.linalg.det(M)
    q=np.divide(M[:,0,0],np.maximum(1.e-40,ds)**.2)
    print(code,len(L),len(r),round(p,3),float(ds.min()),[int((q>=t).sum()) for t in [1.1,1.21875,1.319,1.414]],flush=True)
    z=dict(orthant=code,cap=cap,truncated=trunc,rows=len(L),vertices=len(r),time=p,least_determinant=float(ds.min()),extreme=r)
    if save:
        FOLDER.mkdir(exist_ok=True);(FOLDER/f'cone_{code}_{cap}_{int(trunc)}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    return z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('codes',nargs='+',type=int);p.add_argument('--cap',type=int,default=1)
    p.add_argument('--raw',action='store_true');p.add_argument('--save',action='store_true');a=p.parse_args()
    for k in a.codes:run(k,a.cap,not a.raw,a.save)
