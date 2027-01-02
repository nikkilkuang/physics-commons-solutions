"""Verify a trace-cut vertex list by local adjacency of the Ryshkov polyhedron."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,permutations,product
import json
from math import gcd

import numpy as np
import sympy as sp

from certify import all_vectors,lattices
from flat_support import DATA
from ryshkov_vertices import CAP,FOLDER,IND,NAMES


def normal(v):
    z=tuple(map(int,v))
    return max(z,tuple(-a for a in z))


def template(name):
    b=lattices()[name];scale=2 if name in ('A5','D5') else 12
    return b.T*b/scale


@lru_cache(None)
def actions_of(name):
    b=lattices()[name]
    left=(b.T*b).inv()*b.T
    k=int(sp.ilcm(1,*[sp.denom(v) for v in left]))
    L=np.array(k*left,np.int64);B=np.array(b,np.int64);out=[]
    for perm in permutations(range(b.rows)):
        C=B[list(perm)]
        for s in (product([1],*([(-1,1)]*4)) if name=='D5' else [np.ones(b.rows,np.int64)]):
            U=L@(C*np.array(s)[:,None]);assert not np.any(U%k)
            out.append(U//k)
    g=np.array(4*template(name),np.int64);a=np.array(out)
    assert np.all(a.transpose(0,2,1)@g@a==g)
    return a


@lru_cache(None)
def neighbors_of(name):
    # Reconstruct each cone facet by the common shortest lines of the proposed
    # endpoint and the base form. For D the signed-edge graph describes all
    # facets, while the other two 15-ray cones are simplicial.
    g=np.array(4*template(name),np.int64);a=actions_of(name)
    v=all_vectors(sp.Matrix(g),4)
    s=np.array([v[:,i]*v[:,j] for i,j in zip(*IND)]).T
    assert sp.Matrix(s).rank()==15
    roots={tuple(m) for m in v};all_edges={}
    records=json.loads((FOLDER/('neighbors_'+name+'.json')).read_text())
    for r in records:
        H=sp.Matrix(r['matrix4']);assert H==H.T and all(H[:j,:j].det()>0 for j in range(1,6))
        active=all_vectors(H,4);h=np.array(H,np.int64)
        assert np.all(((active@h)*active).sum(1)==4)
        assert sp.Matrix(active[:,IND[0]]*active[:,IND[1]]).rank()==15
        assert H.det()==4**5*template(r['target']).det()
        group=a.transpose(0,2,1)@h@a
        orbit=np.unique(group.reshape(-1,25),axis=0).reshape(-1,5,5)
        assert r['count']==len(orbit)
        retained=((v@h)*v).sum(1)==4
        assert sp.Matrix(s[retained]).rank()==14
        for M in orbit:
            key=tuple((((v@M)*v).sum(1)==4).tolist())
            assert key not in all_edges
            all_edges[key]=M
    if name=='D5':
        assert len(all_edges)==400
        B=np.array(lattices()['D5'],np.int64);w=v@B.T;signatures=set()
        # Compare all distinct zero patterns to the complete signed star and
        # complementary clique inequalities derived from the degree polytope.
        for i in range(5):
            J=[j for j in range(5) if j!=i]
            for sgn in product([-1,1],repeat=4):
                z=2*w[:,i]**2+2*w[:,i]*(w[:,J]@np.array(sgn));assert min(z)==0
                signatures.add(tuple(z==0))
            for sgn in product([-1,1],repeat=6):
                z=(w*w).sum(1)-2*w[:,i]**2+2*sum(h*w[:,j]*w[:,k] for (j,k),h in zip(combinations(J,2),sgn))
                assert min(z)==0
                signatures.add(tuple(z==0))
        assert signatures==set(all_edges)
    else:
        assert {tuple(i!=j for j in range(15)) for i in range(15)}==set(all_edges)
    return np.stack(list(all_edges.values()))


def key(m):return np.ascontiguousarray(m[IND],dtype=np.int32).tobytes()


def verify(source):
    z=json.loads((FOLDER/('packet_'+source+'.json')).read_text())
    limit=Q(z['cap']);assert limit==CAP
    p=np.array(4*template(source),np.int64);act=actions_of(source)
    index={};orbits=[];by=Counter();maxcoord=0
    for i,row in enumerate(z['rows']):
        label=row['vertex'];W=sp.Matrix(row['basis']);m=sp.Matrix(row['matrix4'])
        assert W.T*(4*template(label))*W==m and abs(W.det())==1
        M=np.array(m,np.int64);tr=np.sum(p*M)
        assert Q(int(tr),16)==Q(row['trace'])<=limit
        orbit=act@M@act.transpose(0,2,1)
        assert int(abs(orbit).max())<2**20
        vals=set(key(N) for N in orbit)
        assert len(vals)==row['orbit'] and all(k not in index for k in vals)
        index.update(dict.fromkeys(vals,i));by[label]+=len(vals);orbits.append(vals)
    nodes=set();graph=[set() for _ in orbits];cross=0;orbit_edges=0
    for i,row in enumerate(z['rows']):
        label=row['vertex'];W=np.array(row['basis'],np.int64);M=np.array(row['matrix4'],np.int64)
        target=W.T@neighbors_of(label)@W
        assert int(abs(target).max())<2**20
        stabilizer=act[np.all(act@M@act.transpose(0,2,1)==M,axis=(1,2))]
        outside={}
        for N in target:
            if Q(int(np.sum(p*N)),16)<=limit:
                assert key(N) in index
                graph[i].add(index[key(N)])
            else:
                outside[key(N)]=N
        cross+=len(outside)*row['orbit']
        for cut in row['crossings']:
            D=np.array(cut['edge4'],np.int64)
            iso=stabilizer@(M+D)@stabilizer.transpose(0,2,1)
            keys={key(N) for N in iso};assert len(keys)==cut['multiplicity']
            assert keys<=outside.keys()
            for k in keys:outside.pop(k)
            t=Q(cut['fraction']);assert 0<t<1
            assert int(np.sum(p*M))+t*int(np.sum(p*D))==16*limit
            orbit_edges+=1
        assert not outside
    todo=[0]
    while todo:
        a=todo.pop()
        if a in nodes:continue
        nodes.add(a);todo.extend(graph[a]-nodes)
    assert len(nodes)==len(orbits)
    assert len(index)==z['inner'] and cross==z['cross']
    return dict(chart=source,cap=str(limit),inside_by_type=dict(by),inner=len(index),
                inner_classes=len(orbits),cross=cross,cross_classes=orbit_edges,
                adjacency_types=[len(neighbors_of(n)) for n in NAMES])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name',choices=['D5','A5plus2']);a=p.parse_args()
    z=verify(a.name);f=FOLDER/('checked_'+a.name+'.json');f.write_text(json.dumps(z,indent=2)+'\n')
    print(z,flush=True)
