"""Reduced charts for subspaces with freely varying real blocks in rank five."""
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

import numpy as np
import sympy as sp
from flint import arb
from scipy.optimize import linprog
from sympy.matrices.normalforms import hermite_normal_form

from ambient import bounds
from catalogue import TABLE, lines as catalogue_lines, matrix
from flat_support import DATA, STABLE, saturated_basis
from lines import ball


def generator_matrices(sizes):
    offset=0
    for n in sizes:
        for j in range(n-1):
            i=offset+j
            shear=sp.eye(5);shear[i,i+1]=1
            rot=sp.eye(5);rot[i,i]=0;rot[i+1,i+1]=0;rot[i,i+1]=-1;rot[i+1,i]=1
            yield shear
            yield rot
        offset+=n


def orbit(first,sizes):
    gs=list(generator_matrices(sizes))
    mats=[hermite_normal_form(first)];seen={tuple(mats[0])}
    for b in mats:
        for g in gs:
            v=hermite_normal_form(g*b)
            if tuple(v) not in seen:
                seen.add(tuple(v));mats.append(v)
        if len(seen)>5000:raise ArithmeticError('too many reduced chart lattices')
    return mats


@lru_cache(32)
def get_class(label):
    row=next(r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['id']==label)
    groups=row['family'].split(';')
    assert row['almost']==1 and all(all(s=='1' for s in g.split(',')) for g in groups)
    sizes=[len(g.split(',')) for g in groups]
    source=catalogue_lines(TABLE/'dim5'/row['family'])
    count=int(source.pop(0)[1:])
    center=([sp.eye(5)]+[matrix(source) for _ in range(count)])[row['zclass']-1]
    # Verify that this rational coordinate space really gives the input fixed locus.
    bmat=sp.Matrix.hstack(*(sp.Matrix(f).reshape(25,1) for f in row['forms']))
    inds=list(bmat.T.rref()[1]);extract=bmat*bmat[inds,:].inv()
    elems=0;index=0
    for size in sizes:
        for i in range(index,index+size):
            for j in range(i,index+size):
                a=sp.zeros(5);a[i,j]=a[j,i]=1
                v=(center.T*a*center).reshape(25,1)
                assert extract*v[inds,:]==v
                elems+=1
        index+=size
    assert elems==len(row['forms'])
    return sizes,orbit(center,sizes)


def prefix_data(b,sizes):
    """All strict prefix-sum inequalities from stable primitive sublattices."""
    index=b.det();c=1/ball(index**2).root(5)
    blocks=[];k=0
    for n in sizes:
        blocks.append(list(range(k,k+n)));k+=n
    out=[];gap=bounds((arb(3)/4).log())[0]
    for choice in product(*(range(n+1) for n in sizes)):
        ids=[i for block,k in zip(blocks,choice) for i in block[:k]]
        if not 0<len(ids)<5:continue
        rest=[i for i in range(5) if i not in ids]
        ar=b[rest,:];sat=saturated_basis(ar.T*ar,len(ids))
        raw=(sat.T*b.T*b*sat).det()
        threshold=bounds(2*STABLE.log()-(ball(raw)*c**len(ids)).log())[0]
        out.append(([int(i in ids)-int(4 in ids) for i in range(4)],threshold))
    for group in blocks:
        for i in group[:-1]:
            a=[0]*5;a[i]=-1;a[i+1]=1
            out.append(([t-a[-1] for t in a[:-1]],gap))
    return out,blocks


def log_bounds(poly):
    # Nonnegative exact dual multipliers certify each coordinate bound.
    a=np.array([r for r,_ in poly],float);t=np.array([s for _,s in poly])
    m=sp.Matrix(a.astype(int).tolist());ans=[]
    for j in range(4):
        ends=[]
        for sign in [1,-1]:
            target=np.eye(4)[j]*sign
            res=linprog(-t,A_eq=a.T,b_eq=target,bounds=(0,None),method='highs')
            if not res.success:
                # A feasible multiplier, irrespective of maximization, still bounds the coordinate.
                res=linprog(np.zeros_like(t),A_eq=a.T,b_eq=target,bounds=(0,None),method='highs')
                if not res.success:raise ArithmeticError((j,sign,res.message))
            inds=np.flatnonzero(res.x>1e-9).tolist()
            sol=sp.linsolve((m[inds,:].T,sp.Matrix(target.astype(int))),)
            v=next(iter(sol));assert all(x.is_Rational and x>=0 for x in v)
            low=sum(F(sp.Rational(x))*F(t[i]) for i,x in zip(inds,v))
            ends.append(float((low*64).__floor__())/64)
        ans.append([ends[0],-ends[1]])
    return np.array(ans).T


def make_chart(label,i):
    sizes,mats=get_class(label);b=mats[i];poly,blocks=prefix_data(b,sizes)
    logs=log_bounds(poly)
    pairs=[(i,j) for block in blocks for i,j in combinations(block,2)]
    # Ascending adjacent entries are obtained by coordinate sign changes. Only
    # restrict signs if every individual flip preserves this particular lattice.
    signs=True
    for i in range(5):
        u=sp.eye(5);u[i,i]=-1
        signs &= all(z.is_Integer for z in b.inv()*u*b)
    sh=[[0. if signs and j==i+1 else -.5,.5] for i,j in pairs]
    box=np.hstack([logs,np.array(sh).reshape(-1,2).T])
    return b,poly,blocks,pairs,box
