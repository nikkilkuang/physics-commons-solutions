"""Exact boundary check of the projective frame simplices and comparison constants."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from functools import lru_cache
import json

import numpy as np
from flint import fmpz_mat

from frame_certificate import AL, AH, FOLDER, constants, root


def trace_levels():
    rows=[]
    for k in range(1,5):
        def tr(x):
            return k*x**(k-5)+(5-k)*x**k
        lo,hi=Q(1),Q(2)
        for _ in range(76):
            m=(lo+hi)/2
            if tr(m)+tr(1/m)-10 < Q(19,25):
                lo=m
            else:
                hi=m
        assert tr(lo)+tr(1/lo)-10 < Q(19,25) <=tr(hi)+tr(1/hi)-10
        v=tr(lo)*tr(1/lo)
        assert v>Q('28.93921')>Q(463,16)>Q(3703,128)
        rows.append(float(v))
    assert 25+5*Q(1,2)**2+Q(1,3)*Q(1,2)**4==Q(1261,48)>Q(6725,256)>Q(1681,64)
    assert Q(AL)**5<4<Q(AH)**5
    return rows


def reference_vertices():
    eye=np.eye(5,dtype=np.int64)
    vs=[]
    for triple in combinations(range(5),3):
        for s in product((-1,1),repeat=2):
            v=np.zeros(5,np.int64)
            v[list(triple)]=[1,*s]
            vs.append(4*eye+2*(np.outer(v,v)-np.diag(v*v)))
    for s in product((-1,1),repeat=4):
        v=np.array((1,*s))
        vs.append(3*eye+np.outer(v,v))
    return np.stack(vs)


def check():
    levels=trace_levels()
    V=reference_vertices()
    signs=np.array([(1,*s) for s in product((-1,1), repeat=4)])
    dots=np.einsum('si,vij,sj->vs',signs,V,signs)
    face=np.flatnonzero(dots[:,-1]==16)
    assert (dots>=16).all() and len(face)>10
    lookup={tuple((12*v).flat):i for i,v in enumerate(V)}
    # Removing one edge coordinate gives a nonsingular projection of this facet.
    ij=list(combinations(range(5),2))[:-1]
    X=[[int(v[i,j]) for i,j in ij]+[1] for v in V]
    vol=0;units=set();ordered=[]
    diag=np.eye(5,dtype=np.int64)
    extra=[]
    for j in (2,3,4,1):
        d=60*diag.copy()
        for h in range(j):d[h,h]-=60//j
        extra.append(d)
    for s in range(612):
        raw=(64*root(s)).reshape(15,5,5).astype(np.int64)
        assert np.array_equal(raw[0],48*diag) and np.array_equal(raw[-4:],extra)
        seq=tuple(lookup[tuple(v.flat)] for v in raw[1:11]);ordered.append(seq)
        ids=sorted(seq)
        assert all(i in face for i in ids) and len(set(ids))==10 and tuple(ids) not in units
        units.add(tuple(ids))
        d=int(fmpz_mat([X[i] for i in ids]).det())
        assert d
        vol+=abs(d)
    @lru_cache(None)
    def dimension(ids):
        return int(fmpz_mat([X[int(i)] for i in ids]).rank())-1
    visited=Counter()
    def branch(ids,parts):
        dim=dimension(ids)
        visited[dim]+=1
        assert parts and all(len(z)==dim+1 for z in parts)
        pivot=parts[0][0]
        assert pivot in ids and all(z[0]==pivot for z in parts)
        if dim==0:
            assert len(parts)==len(ids)==1
            return
        children=set()
        for j in range(15):
            sub=tuple(k for k in ids if dots[k,j]==16)
            if sub and pivot not in sub and dimension(sub)==dim-1:
                children.add(sub)
        classes=defaultdict(list)
        for z in parts:
            targets=[sub for sub in children if set(z[1:])<=set(sub)]
            assert len(targets)==1
            classes[targets[0]].append(z[1:])
        assert set(classes)==children
        for child,pieces in classes.items():
            branch(child,pieces)
    branch(tuple(map(int,face)),ordered)
    U,S,K,*_=constants()
    refs=[4*diag,*V]
    for k,v in enumerate(refs):
        assert np.array_equal(np.rint(S[k]).astype(int).reshape(5,5),15*v)
        assert np.array_equal(U[k].reshape(5,5).astype(np.int64)@S[k].reshape(5,5).astype(np.int64),3600*diag)
    pairs=[diag[i]+sg*diag[j] for i,j in combinations(range(5),2) for sg in (1,-1)]
    for k,r in enumerate(pairs,57):
        assert np.array_equal(S[k].reshape(5,5),60*np.outer(r,r)) and np.array_equal(U[k].reshape(5,5),12*diag)
    return dict(simplices=len(units),facet_vertices=len(face),face_conings=dict(sorted(visited.items())),
                projected_volume_numerator=vol,
                D_product_bisections=levels,extension_lower=str(25+5*Q(1,2)**2+Q(1,3)*Q(1,2)**4))


if __name__=='__main__':
    result=check()
    print(result)
    (FOLDER.parent/'domain_check.json').write_text(json.dumps(result,indent=2)+'\n')
