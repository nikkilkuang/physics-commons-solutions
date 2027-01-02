"""Haar draws in the reduced domain satisfying the all-height local constraints."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from time import perf_counter
import json

import numpy as np

from ewald import charges, compound, generic, lattice_vectors, normalize
from optimize import integer_reduce, minimize, value_grad
from reduce_search import match_d, minkowski

DATA=Path(__file__).resolve().parent/'data/haar_local'
FLOOR=73/64; CEIL=14523/10000
AMIN=17/16; AMAX=21/16
UPPER=np.triu_indices(5,1)
RATES=np.array([2.,3.,3.,2.])


def proposals(rng,count):
    slots=rng.random((count,14))
    t=np.log(4/3)+np.log1p(-slots[:,:4])/RATES
    logs=np.c_[np.cumsum(t[:,::-1],axis=1)[:,::-1], np.zeros(count)]
    logs-=logs.mean(1)[:,None]
    p=np.exp(logs)
    v=slots[:,4:]-.5
    adjacent=[0,4,7,9]
    v[:,adjacent]=abs(v[:,adjacent])
    # KZ first/last lines and prefix least covolumes at a candidate.
    feasible=(p[:,0]>FLOOR)&(p[:,0]<CEIL)&(1/p[:,4]>FLOOR)
    feasible&=(p[:,0]*p[:,1]>AMIN**2)&(p[:,:3].prod(1)>AMIN**2)
    feasible&=np.all(p[:,1:]+p[:,:4]*v[:,adjacent]**2>=p[:,:4],axis=1)
    for index in np.flatnonzero(feasible):
        N=np.eye(5);N[UPPER]=v[index]
        yield int(index),p[index],N


def shortest(G):
    V=lattice_vectors(np.linalg.cholesky(G).T, np.sqrt(np.diag(G).min())*(1+2e-12))
    return np.sum((V@G)*V,axis=1).min()


def radius_area(G,cap):
    _,Z,_=charges(G,cap,0.)
    if len(Z)==0:return cap+1.
    x=np.sum((Z@compound(G))*Z,axis=1)
    return np.sqrt(x.min())


def screen(p,N):
    R=np.sqrt(p)[:,None]*N
    for j in (2,1,0):
        tail=R[j:,j:].copy()
        vec=lattice_vectors(tail,np.sqrt(p[j])*(1+2e-12))
        if np.min(np.sum((vec@tail.T)**2,axis=1))<p[j]*(1-1e-12):return 'projected',None
    H=R.T@R;G=np.linalg.inv(H)
    q=shortest(G)
    if not FLOOR<q<CEIL or p[0]*q>=1.99: return 'systoles',None
    a=min(radius_area(H,AMAX),radius_area(G,AMAX))
    if not AMIN<a<AMAX:return 'area',None
    return 'accepted',(H,q,a)


def sample(count,seed):
    rng=np.random.default_rng(np.random.SeedSequence([3690,197,seed]))
    accepted=[];counter=Counter();total=0
    while len(accepted)<count:
        for index,p,N in proposals(rng,16384):
            kind,result=screen(p,N);counter[kind]+=1
            if result is not None:
                H,q,a=result
                accepted.append(dict(index=len(accepted),proposal=total+index,
                                     q=[p[0],q],area=a,H=H.tolist()))
                if len(accepted)==count:
                    last=total+index+1
                    return accepted,dict(proposals=last,after_outer=dict(counter))
        total+=16384


def endpoint(args):
    row,seed=args
    H=np.array(row['H'])
    H,how0=minimize(H,'E3',3.6,9.5,120,1e-6)
    H=integer_reduce(H)[0]
    H,how1=minimize(H,'E3',5.2,13.,100,1e-7)
    E,g=how1['value'],how1['norm']
    info={}
    for name,dual in [('D5',False),('D5dual',True)]:
        U,dist=match_d(H,dual)
        if U is not None:
            info=dict(orbit=name,change=U.tolist(),distance=dist)
            break
    reduction=minkowski(H)
    record=dict(index=row['index'],proposal=row['proposal'],energy=E,gradient=g,H=H.tolist(),
                minkowski=reduction.tolist(),stages=[how0,how1],**info)
    path=DATA/f'seed_{seed}'/f"end_{row['index']:05d}.json"
    tmp=path.with_suffix('.part');tmp.write_text(json.dumps(record)+'\n');tmp.replace(path)
    return info.get('orbit','unmatched')


def main():
    a=ArgumentParser()
    a.add_argument('--benchmark',action='store_true')
    a.add_argument('--count',type=int,default=256)
    a.add_argument('--seed',type=int,default=0)
    a.add_argument('--jobs',type=int,default=1)
    z=a.parse_args()
    DATA.mkdir(exist_ok=True)
    if z.benchmark:
        h=generic()
        value_grad(h,'E3',3.6,9.5)
        times=[]
        for _ in range(11):
            start=perf_counter();value_grad(h,'E3',3.6,9.5);times.append(perf_counter()-start)
        sample(1,0)
        start=perf_counter();rows,counts=sample(16,71)
        report=dict(evaluation_median=float(np.median(times)),sample_seconds=perf_counter()-start,
                    sample_accepted=len(rows),**counts)
        (DATA/'benchmark.json').write_text(json.dumps(report,indent=2)+'\n')
        print(report,flush=True);return
    folder=DATA/f'seed_{z.seed}';folder.mkdir(exist_ok=True)
    dest=folder/'starts.json'
    if dest.exists():
        saved=json.loads(dest.read_text())
        assert saved['count']==z.count and saved['seed']==z.seed
        rows=saved['rows']
    else:
        rows,counts=sample(z.count,z.seed)
        saved=dict(seed=z.seed,count=z.count,rows=rows,**counts)
        dest.write_text(json.dumps(saved,separators=(',',':'))+'\n')
        print('draws',counts,flush=True)
    todo=[(r,z.seed) for r in rows if not (folder/f"end_{r['index']:05d}.json").exists()]
    with ProcessPoolExecutor(z.jobs) as pool:
        counts=Counter()
        for i,res in enumerate(pool.map(endpoint,todo),1):
            counts[res]+=1
            if i%32==0:print(i,dict(counts),flush=True)
    print('complete',len(rows),flush=True)


if __name__=='__main__':main()
