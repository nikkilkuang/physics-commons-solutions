"""Construct candidate centers and energy tangents on signed well-rounded Gram chambers."""
import argparse
import json
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp

from basis_chamber_coning import chamber
from basis_sign_chambers import OUT
from certify import all_vectors
from equal_basis_domain import EDGES, P, SIG
from flat_support import DATA

TRI=np.triu_indices(5)
EDGE=np.asarray(EDGES).T
WEIGHTS=np.where(TRI[0]==TRI[1],1,2)
CENTER=OUT/'center_bases.npz'


def unpack(v):
    m=np.zeros((*v.shape[:-1],5,5),dtype=v.dtype)
    m[...,TRI[0],TRI[1]]=m[...,TRI[1],TRI[0]]=v
    return m


def signed_images(G):
    v=G[P[:,TRI[0]],P[:,TRI[1]]]
    sg=SIG[:,TRI[0]]*SIG[:,TRI[1]]
    return np.unique((v[:,None,:]*sg[None]).reshape(-1,15),axis=0)


def build_centers():
    ref=json.loads((DATA/'certificates.json').read_text())['forms']
    names=[n for n in ref if n.startswith('D') or ('plus' in n.lower())]
    assert len(names)==4,names
    blocks=[];typ=[];records=[]
    for kind,name in enumerate(names):
        start=perf_counter()
        G=np.array(ref[name]['shells'][0]['gram'],np.int64)
        M=sp.Matrix(G);src=all_vectors(M,int(np.min(np.diag(G))*2))
        q=np.einsum('ai,ai->a',src@G,src);knots=np.unique(q)
        usable=max(t for t in knots if np.count_nonzero(q<=t)<=26)
        src=src[q<=usable]
        seen=set();reps=[];coords=[]
        for ix in combinations(range(len(src)),5):
            Z=src[list(ix)]
            if abs(round(np.linalg.det(Z)))!=1:continue
            gram=Z@G@Z.T
            key=gram[TRI].astype(np.int16).tobytes()
            if key in seen:continue
            im=signed_images(gram).astype(np.int16)
            seen.update(row.tobytes() for row in im)
            reps.append(dict(basis=Z.tolist(),count=len(im)))
            coords.append(im)
        data=np.concatenate(coords)
        assert len(data)==len(seen)
        blocks.append(data);typ.extend([kind]*len(data))
        records.append(dict(name=name,minimum=int(knots[0]),maximum=int(usable),line_count=len(src),
                            representatives=reps,images=len(data),raw=G.tolist()))
        print(name,len(src),len(reps),len(data),perf_counter()-start,flush=True)
    np.savez_compressed(CENTER,packed=np.concatenate(blocks),types=np.array(typ,np.int8))
    (OUT/'center_bases.json').write_text(json.dumps(records)+'\n')


def matrices(i):
    row,pts,walls=chamber(i)
    vs=pts[:,1:]/pts[:,:1]*np.array(row['sign'])[None,:]/2
    M=np.broadcast_to(np.eye(5),(len(vs),5,5)).copy()
    M[:,EDGE[0],EDGE[1]]=M[:,EDGE[1],EDGE[0]]=vs
    return M,row,pts,walls


def choose(i,samples):
    start=perf_counter();V,row,pts,walls=matrices(i)
    assert np.linalg.det(V).min()>.11
    rng=np.random.default_rng([3690,50,i])
    query=[*V,V.mean(axis=0)]
    for _ in range(samples):
        n=int(rng.integers(2,8));ix=rng.choice(len(V),n,replace=False)
        frac=rng.dirichlet(np.full(n,.8))
        query.append(frac@V[ix].reshape(n,25))
    query=np.asarray([v.reshape(5,5) for v in query]);dual=np.linalg.inv(query)
    v=query[:,TRI[0],TRI[1]].T;d=dual[:,TRI[0],TRI[1]].T
    source=np.load(CENTER);raw=source['packed'];kinds=source['types']
    names=[r['name'] for r in json.loads((OUT/'center_bases.json').read_text())]
    lev=np.array([463/16 if n.startswith('D') else 6725/256 for n in names])[kinds]
    survivors=[];leaders=np.full(len(query),1.e12);best=np.full(len(query),-1,int)
    for offset in range(0,len(raw),2048):
        g=raw[offset:offset+2048].astype(float)
        inv=np.linalg.inv(unpack(g))[:,TRI[0],TRI[1]]
        val=((inv*WEIGHTS)@v)*((g*WEIGHTS)@d)-lev[offset:offset+len(g),None]
        leaders1=val.min(0)
        better=leaders1<leaders
        leaders[better]=leaders1[better];best[better]=offset+val.argmin(0)[better]
        survivors.extend(offset+np.flatnonzero(val.min(1)<0.65))
    keep=np.unique(np.r_[survivors,best])
    dic=dict(chamber=i,queries=len(query),centers=len(keep),best_at_vertices=float(leaders[:len(V)].max()),
             uncovered=int((leaders>0).sum()),covered=int((leaders<=0).sum()),seconds=perf_counter()-start)
    path=OUT/f'packet_{i:02d}.npz'
    np.savez_compressed(path,idx=keep,grams=raw[keep],types=kinds[keep],levels=lev[keep])
    (OUT/f'packet_{i:02d}.json').write_text(json.dumps(dic)+'\n')
    print(dic,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--build',action='store_true')
    p.add_argument('--ids',type=int,nargs='*',default=[]);p.add_argument('--samples',type=int,default=400)
    a=p.parse_args()
    if a.build:build_centers()
    for i in a.ids:choose(i,a.samples)
