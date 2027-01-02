"""Verify the continuous domains and discrete identifications of the 3D census."""
import argparse
from itertools import combinations
import json
from math import gcd

import numpy as np
import sympy as sy
from flint import arb,ctx
from sympy.matrices.normalforms import hermite_normal_form

from critical_flat_cover import allrows
from critical_three_cover import FLOOR, OUT, key, read, setup
from flat_support import DATA, saturated_basis
from lines import ball
from rational_flats import pure_vector


def span(a,b):
    L,R=(sy.Matrix.hstack(*(x.reshape(25,1) for x in g)) for g in (a,b))
    assert L.rank()==R.rank()==L.row_join(R).rank()==4


def primitive(face,rank):
    b=saturated_basis(face,rank)
    assert face*b==sy.zeros(5,rank)
    assert gcd(*(int(b[list(inds),:].det()) for inds in combinations(range(5),rank)))==1
    return b


def floor_for(rank):
    return arb(FLOOR) if rank in (1,4) else 3*arb(FLOOR)**2/4


def flat(i,row):
    sp=setup('flat',i,0);c=sp.c
    assert c.ranks==[1,1,1,2]
    primal=c.raw[0][0];dual=c.raw[1][0];G=sum(primal,sy.zeros(5))
    span(primal,list(map(sy.Matrix,row['forms'])))
    assert G.is_positive_definite
    inv=G.inv()
    den=(G*sum(dual,sy.zeros(5)))[0,0]
    assert den>0 and G*sum(dual,sy.zeros(5))==den*sy.eye(5)
    for k,p in enumerate(primal):
        assert p.rank()==c.ranks[k] and p.T==p and dual[k]==den*inv*p*inv
        for j,m in enumerate(primal):
            assert p*inv*m==(p if j==k else sy.zeros(5))
    z=0
    for side,mm in enumerate((primal,dual)):
        sign=1-2*side
        raw=sum(mm,sy.zeros(5));scale=1/ball(raw.det()).root(5)
        for j in range(4):
            v,_=pure_vector(mm,j);v=sy.Matrix(v)
            assert any(v) and all(m*v==sy.zeros(5,1) for k,m in enumerate(mm) if k!=j)
            bound=(arb(FLOOR)/(scale*ball((v.T*mm[j]*v)[0]))).log()
            edge=sp.dependent[side] if j==3 else sp.box[side,j]
            assert sign*arb(edge)<=bound
        for size in (1,2,3):
            for group in combinations(range(4),size):
                rank=sum(c.ranks[j] for j in group)
                rest=sum((g for j,g in enumerate(mm) if j not in group),sy.zeros(5))
                U=primitive(rest,rank)
                threshold=(floor_for(rank)/(ball((U.T*raw*U).det())*scale**rank)).log()
                normal=[sign*c.ranks[j]*(int(j in group)-int(3 in group)) for j in range(3)]
                assert np.array_equal(normal,sp.normals[z]) and arb(sp.rhs[z])<=threshold
                z+=1
    assert z==len(sp.rhs)
    signs=read(OUT/'symmetry'/(key('flat',i,0)+'.json.gz'))
    assert signs['i']==i and signs['name']==row['id']
    for m in signs['matrices']:
        U=sy.Matrix(m['U']);p=m['perm']
        assert sorted(p)==list(range(3)) and U.det()==1 and all(x.is_Integer for x in U)
        assert [U.T*primal[j]*U for j in p+[3]]==primal
    return dict(name=row['id'],inequalities=z,maps=len(signs['matrices']),aliases=len(signs['aliases']))


def binary(i,row,cat,maps):
    n,r=row['scalar'],row['copies'];assert n+2*r==5 and n in (1,3)
    B=sy.Matrix(row['lattice'])
    C,K=sy.Matrix(row['K0']),sy.Matrix(row['K'])
    assert C.is_positive_definite and K.is_positive_definite
    cross=sy.zeros(5);cross[n:n+r,n+r:]=K;cross[n+r:,n:n+r]=K
    basis=[sy.diag(C,sy.zeros(2*r)),sy.diag(sy.zeros(n),K,sy.zeros(r)),sy.diag(sy.zeros(n+r),K),cross]
    span([B.T*f*B for f in basis],list(map(sy.Matrix,cat['forms'])))
    bs=list(map(sy.Matrix,row['orbit']))
    assert len({tuple(b) for b in bs})==len(bs) and bs[0]==hermite_normal_form(B)
    gens=[sy.diag(sy.eye(n),sy.kronecker_product(g,sy.eye(r))) for g in
          (sy.Matrix([[0,-1],[1,0]]),sy.Matrix([[1,1],[0,1]]))]
    reached={0};front={0};trans=row['transitions'];assert len(trans)==len(bs)
    while front:
        more={int(j) for k in front for j in trans[k]}-reached
        reached.update(more);front=more
    assert reached==set(range(len(bs)))
    for h,gen in enumerate(gens):
        assert sorted(t[h] for t in trans)==list(range(len(bs)))
        for k,b in enumerate(bs):
            R=(gen*b).inv()*bs[trans[k][h]]
            assert abs(R.det())==1 and all(x.is_Integer for x in R)
    mappings=0
    def check_map(d,dest):
        U,P=sy.Matrix(d['integral']),sy.Matrix(d['physical'])
        assert abs(U.det())==1 and all(x.is_Integer for x in U)
        assert P*bs[d['rep']]*U==bs[dest] and d['sign'] in (1,-1)
        for k,f in enumerate(basis):assert P.T*f*P==(d['sign'] if k==3 else 1)*f
    charts=0
    for k,d in enumerate(maps):
        check_map(d,k);mappings+=1
        if d['rep']!=k:continue
        charts+=1
        if d['reflection']:
            assert d['reflection']['sign']==-1 and d['reflection']['rep']==k
            check_map(d['reflection'],k);mappings+=1
        sp=setup('binary',i,k);c=sp.c
        assert sp.box[0,2]==(0 if d['reflection'] else -.5) and sp.box[1,2]==.5
        index=0
        for side in (0,1):
            L=bs[k] if not side else bs[k].inv().T
            sums=sy.diag(C,K,K)
            if side:sums=sums.inv()
            raw=L.T*sums*L;scale=1/ball(raw.det()).root(5)
            sign=1-2*side
            for block in (0,1+side):
                start,length=((0,n),(n,r),(n+r,r))[block]
                outside=[j for j in range(5) if not start<=j<start+length]
                rest=L[outside,:]
                U=primitive(rest.T*rest,length)
                squ=ball((U.T*raw*U).det())*scale**length
                threshold=(floor_for(length)/squ).log()/length
                expected=[(-sy.Rational(r,n),-sy.Rational(r,n)),(1,0),(0,1)][block]
                coeff,stored=c.poly[index];index+=1
                assert list(map(sy.Rational,coeff))==[sign*x for x in expected]
                assert arb(stored)<=threshold
                if block:
                    if side:upper=-threshold
                    else:lower=threshold
        gap=(arb(3)/4).log()
        assert c.poly[index][0]==[-1,1] and arb(c.poly[index][1])<gap
        assert arb(sp.box[0,0])<=lower and arb(sp.box[0,1])<=lower+gap
        assert arb(sp.box[1,1])>=upper and arb(sp.box[1,0])>=upper-gap
    return dict(name=row['id'],orbit=len(bs),edges=len(bs)*2,maps=mappings,charts=charts)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--only',choices=['flat','binary'])
    a=p.parse_args();ctx.prec=160
    cat={r['id']:r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==3}
    rows=allrows()
    factors=json.loads((DATA/'critical_binary_factors.json').read_text())
    maps=json.loads((DATA/'critical_binary_maps.json').read_text())
    assert len(cat)==41 and len(rows)==24 and len(factors)==len(maps)==17
    assert set(cat)=={r['id'] for r in rows+factors}
    result={}
    if a.only!='binary':
        result['flat']=[flat(i,row) for i,row in enumerate(rows)]
        print('flat',len(rows),sum(r['maps'] for r in result['flat']),flush=True)
    if a.only!='flat':
        result['binary']=[binary(i,r,cat[r['id']],d) for i,(r,d) in enumerate(zip(factors,maps))]
        print('binary',len(factors),sum(r['charts'] for r in result['binary']),flush=True)
    if not a.only:(OUT/'chart_audit.json').write_text(json.dumps(result,indent=1)+'\n')
