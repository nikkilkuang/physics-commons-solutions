"""Minkowski-reduce the recorded matrices and identify D endpoints by integer isometries."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
import json

import numpy as np
from flint import fmpz_mat
from scipy.linalg import eigvalsh

from ewald import lattice_vectors, normalize


def dyadic_form(h):
    parts=[[float(t).as_integer_ratio() for t in row] for row in h]
    den=max(d for row in parts for _,d in row)
    c=[[a*(den//b) for a,b in row] for row in parts]
    return [[c[i][j]+c[j][i] for j in range(5)] for i in range(5)]


def exact_vectors(c, limit):
    """Arbitrary-precision completed squares with fraction-free Schur complements."""
    levels=[]
    s,den=c,1
    for _ in range(len(c)):
        levels.append((s,den))
        a=s[0][0]
        s=[[(a*s[i][j]-s[i][0]*s[0][j])//den for j in range(1,len(s))] for i in range(1,len(s))]
        den=a
    def visit(k,tail):
        s,den=levels[k]
        a=s[0][0]
        b=sum(x*z for x,z in zip(s[0][1:],tail))
        d=sum(t*sum(x*z for x,z in zip(row[1:],tail)) for t,row in zip(tail,s[1:]))
        rhs=b*b+a*(limit*den-d)
        if rhs<0:
            return
        r=isqrt(rhs)
        for j in range(-((b+r)//a),(-b+r)//a+1):
            vec=(j,)+tail
            if k:
                yield from visit(k-1,vec)
            elif next((x for x in vec if x),0)>0:
                yield (a*j*j+2*b*j+d,vec)
    yield from visit(len(c)-1,())


def extendible(cols):
    k=len(cols)
    common=0
    for rows in combinations(range(5),k):
        a=fmpz_mat([[v[i] for v in cols] for i in rows])
        common=gcd(common, int(a.det()))
        if common==1:
            return True
    return False


def minkowski(h):
    # Exact reduction of the (symmetrized) stored dyadic floating-point input.
    c=dyadic_form(h)
    cutoff=625*max(c[i][i] for i in range(5))//256
    candidates=sorted(exact_vectors(c,cutoff))
    chosen=[]
    for _,v in candidates:
        if extendible(chosen+[v]):
            chosen.append(v)
            if len(chosen)==5:
                break
    assert len(chosen)==5
    u=np.array(chosen,dtype=np.int64).T
    # Fix the finite sign ambiguity by lexicographic upper-triangle order.
    gr=(u.T@np.array(c,dtype=object)@u).tolist()
    signs=min(product((-1,1),repeat=5),key=lambda s:tuple(s[i]*s[j]*gr[i][j] for i in range(5) for j in range(i+1,5)))
    u=u*np.array(signs)
    det=int(fmpz_mat(u.tolist()).det())
    assert abs(det)==1
    return u*det


def match_d(h,dual):
    base=np.eye(5,dtype=np.int64)
    for i in range(4):
        base[i+1,i]=-1
    base[:,4]=[0,0,0,1,1]
    target=normalize(base.T@base)
    m=np.linalg.inv(h) if dual else h
    ns=lattice_vectors(np.linalg.cholesky(m).T,1.3)
    ns=np.vstack((ns,-ns))
    lens=((ns@m)*ns).sum(axis=1)
    ns=ns[np.abs(lens-target[0,0])<2e-4]
    dots=ns@m@ns.T
    def fit(chosen):
        k=len(chosen)
        if k==5:
            a=ns[chosen].T.copy()
            det=int(fmpz_mat(a.tolist()).det())
            if abs(det)==1:
                return a*det
            return
        ok=np.ones(len(ns),dtype=bool)
        for j,i in enumerate(chosen):
            ok &= np.abs(dots[i]-target[j,k])<2e-4
        for n in np.flatnonzero(ok):
            a=fit(chosen+[int(n)])
            if a is not None:
                return a
    a=fit([])
    if a is None:
        return None,None
    if dual:
        a=np.rint(np.linalg.inv(a).T).astype(np.int64)
        target=np.linalg.inv(target)
    delta=np.linalg.norm(np.log(eigvalsh(a.T@h@a,target)))
    return a,delta


def process(r):
    h=np.array(r['H'])
    um=minkowski(h)
    ui=minkowski(np.array(r['initial_H']))
    dual=r['kissing']==10
    a,d=match_d(h,dual)
    return dict(seed=r['seed'],objective=r['objective'],initial_U=ui.tolist(),endpoint_U=um.tolist(),
                D_match=None if a is None else a.tolist(),class_name=None if a is None else ('D5dual' if dual else 'D5'),
                distance=d)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('files',type=Path,nargs='+')
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--jobs',type=int,default=6)
    args=ap.parse_args()
    rows=[json.loads(line) for file in args.files for line in file.read_text().splitlines()]
    with ProcessPoolExecutor(args.jobs) as pool,args.out.open('w') as out:
        for x in pool.map(process,rows,chunksize=8):
            out.write(json.dumps(x)+'\n')
