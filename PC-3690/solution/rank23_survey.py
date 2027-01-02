"""Resolved binary/ternary data at actual rank-five shapes for feasibility diagnostics."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import expm
from flint import fmpz_mat

from ewald import examples, lattice_vectors
from flat_support import DATA
from rank23_fibres import fit_fibres
from rank23_functional import Section
from rank23_heat import PlaneHeat


def shortest(G):
    V=lattice_vectors(np.linalg.cholesky(G).T,np.sqrt(np.diag(G).min())*1.00000001)
    if isinstance(V,list):
        V=np.array(V)
    vals=np.einsum('vi,ij,vj->v',V,G,V)
    k=vals.argmin()
    return float(vals[k]),V[k]


def kz_basis(G):
    n=len(G)
    if n==1:
        return np.eye(1,dtype=int)
    _,v=shortest(G)
    a,u=fmpz_mat([[int(t)] for t in v]).hnf(transform=True)
    assert abs(a[0,0])==1
    T=np.array(u.inv().tolist(),int)
    H=T.T@G@T
    proj=H[1:,1:]-np.outer(H[0,1:],H[0,1:])/H[0,0]
    T[:,1:]=T[:,1:]@kz_basis(proj)
    for j in range(1,n):
        T[:,j]-=T[:,0]*int(np.rint(T[:,0]@G@T[:,j]/H[0,0]))
    return T


def section_record(H,tag,obj=None,val=None):
    G=np.linalg.inv(H)
    q,_=shortest(H);r,_=shortest(G)
    side=int(r<q)
    H=G if side else H
    q,r=sorted((q,r))
    U=kz_basis(H)
    T=U.T@H@U
    B=T[:2,:2]
    x=B[0,1]/q
    C=np.linalg.inv(T)[2:,2:]
    V=kz_basis(C)
    C=V.T@C@V
    return dict(tag=tag,side=side,q=q,other=r,b=np.linalg.det(B)/q,x=abs(x),
                C=C.tolist(),value=val,objective=obj,H=H.tolist())


def prepare(nrandom):
    records=[]
    seen=set()
    for line in (DATA/'stratum_hessians.jsonl').read_text().splitlines():
        z=json.loads(line)
        k=(z['objective'],round(z['value'],5))
        if k in seen:
            continue
        seen.add(k)
        records.append(section_record(np.array(z['H']),z['tag'],z['objective'],z['value']))
    rng=np.random.default_rng(35903690)
    latt=list(examples().items())
    n=0
    for i in range(50000):
        if n>=nrandom:
            break
        name,h=latt[i%len(latt)]
        R=np.linalg.cholesky(h).T
        X=rng.normal(size=(5,5));X=(X+X.T)/2;X-=np.trace(X)*np.eye(5)/5
        H=R.T@expm(X*rng.uniform(.34,1.05)/np.linalg.norm(X))@R
        r=section_record(H,f'{name}_random_{i}')
        if r['q']>39/32 and r['other']<1.414125 and r['q']*r['other']<1.96:
            records.append(r);n+=1
    return records


@lru_cache(maxsize=4)
def model(obj,degree,order,mixed):
    return PlaneHeat(obj,degree,order,mixed,False)


def run(task):
    i,r,obj,mesh,goal,a=task;at=perf_counter()
    heat=model(obj,a['degree'],a['order'],a['mixed'])
    outer=r['other'] if a['separate'] else r['q']
    section=Section(r['q'],r['b'],r['x'],np.array(r['C']),r['side'],outer,heat,25.)
    z=fit_fibres(section,a['radii'],mesh,goal,.28,7)
    return dict(i=i,tag=r['tag'],proposal=z.get('proposal'),error=z.get('error'),empty=z.get('empty'),worst=z.get('worst'),
                q=r['q'],r=r['other'],seconds=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--random',type=int,default=12);p.add_argument('--prepare',action='store_true')
    p.add_argument('--objective',choices=['E3','Wilson'],default='Wilson');p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--goal',type=float);p.add_argument('--mesh',type=int,default=8);p.add_argument('--separate',action='store_true')
    p.add_argument('--degree',type=int,default=7);p.add_argument('--order',type=int,default=3);p.add_argument('--mixed',type=int,default=3)
    p.add_argument('--radii',type=float,nargs=2,default=[3.5,2.35]);p.add_argument('--indices',type=int,nargs='*')
    p.add_argument('--out',type=Path);a=p.parse_args()
    source=DATA/'rank23_shapes.json'
    if a.prepare:
        rr=prepare(a.random);source.write_text(json.dumps(rr)+'\n')
        for i,r in enumerate(rr):
            if r['q']>39/32 and r['other']<1.414125:
                print(i,r['tag'],r['objective'],r['value'],round(r['q'],5),round(r['other'],5),flush=True)
    else:
        rr=json.loads(source.read_text());tasks=[]
        for i,r in enumerate(rr):
            if a.indices is not None and i not in a.indices:
                continue
            if a.indices is None and (r['objective'] not in (None,a.objective) or r['q']<=39/32 or r['other']>=1.414125):
                continue
            tasks.append((i,r,a.objective,a.mesh,a.goal,vars(a)))
        with ProcessPoolExecutor(a.jobs) as pool:
            out=[]
            for record in pool.map(run,tasks):
                out.append(record);print(record,flush=True)
            if a.out:a.out.write_text(json.dumps(out,indent=2)+'\n')
