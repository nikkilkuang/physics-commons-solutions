"""Measure and audit D-center coverage on the actual marked Wilson frontier."""
import argparse
import json
from pathlib import Path

from flint import ctx
import numpy as np

from check_marked_forest import BOX, DATA, DOMAIN
from check_pivot_inputs import center
from distance_search import nearby
from pivot_chart import OUT, base, real_coeff
from reduce_search import match_d


def aux_tensors():
    dt=np.dtype([('kind','<i4'),('gram','<i2',(15,)),('adj','<i2',(15,)),('point','<f8',(15,))])
    with (OUT/'aux_centers.bin').open('rb') as fp:
        kinds,n=np.fromfile(fp,dtype='<u4',count=2)
        sc=np.fromfile(fp,dtype='<f8',count=2*kinds).reshape(-1,2)
        data=np.fromfile(fp,dtype=dt,count=n)
        assert not fp.read(1)
    k=data['kind']
    T=np.concatenate([data['adj']*sc[k,0,None],data['gram']*sc[k,1,None]],axis=1)
    return T,k


def experiment(budget):
    ctx.prec=160
    model=base(14,0,0)
    rng=np.random.default_rng(369057)
    paths=[sorted((DATA/'first_sweep').glob('*.json')),
           sorted((DATA/'continuation'/'parts').rglob('part_*.json'))]
    pool=[]
    for group in paths:
        active=[(f.with_suffix('.bin'),r['open']) for f in group
                if (r:=json.loads(f.read_text()))['open']]
        assert active
        pool.append(active)
    choices=[]
    for j in range(budget):
        group=pool[j%2]
        f,n=group[int(rng.integers(len(group)))]
        i=int(rng.integers(n))
        with f.open('rb') as fp:
            fp.seek(i*BOX.itemsize)
            box=np.fromfile(fp,dtype=BOX,count=1)[0]
        choices.append((f,i,box))
    refs=json.loads((DOMAIN/'centers.json').read_text())
    seen={(r['dual'],tuple(np.asarray(r['raw']).flat)) for r in refs}
    tt=np.tril_indices(5)
    T0=np.asarray([real_coeff(model,r) for r in refs])[:,:,*tt].reshape(-1,30)
    Ta,kind=aux_tensors()
    rows=[];new={};grams=[];points=[]
    for _,_,box in choices:
        mid=(box['lo']+box['hi'])/2
        for i in range(4,-1,-1):
            mid[i]=np.clip(mid[i]/np.prod(mid[:5]),box['lo'][i],box['hi'][i])
        N=np.eye(5);N[np.triu_indices(5,1)]=mid[5:]
        M=N.T@np.diag(mid[:5])@N
        M=M/np.linalg.det(M)**.2
        grams.append(M)
        both=np.array([M,np.linalg.inv(M)])[:,*tt]
        both[:,tt[0]!=tt[1]]*=2
        points.append(both.ravel())
    query=np.asarray(points);aux=[];auxD=[]
    for i in range(0,len(choices),90):
        value=query[i:i+90]@Ta.T
        aux.extend(value.min(1));auxD.extend(value[:,kind<2].min(1))
    old=(query@T0.T).min(1)
    for j,((f,i,b),H) in enumerate(zip(choices,grams)):
        found,_=nearby(H,.88)
        best=99.
        for s in found:
            G=np.asarray(s['gram'],np.int64);du=s['dual'];C=s['H']
            tr=np.trace(np.linalg.solve(H,C))+np.trace(np.linalg.solve(C,H))
            best=min(best,float(tr))
            key=(du,tuple(G.flat))
            if tr<10.78 and key not in seen and key not in new:
                U,_=match_d(G*4**(-.2),False)
                r=dict(dual=du,raw=G.tolist(),basis=U.tolist());T=real_coeff(model,r)
                T=(T+T.transpose(0,2,1))/2
                for s0 in T:
                    s0.flat[::6]+=1.e-9*(1+abs(s0).max())
                center(r,T,model);new[key]=r
        rows.append(dict(file=str(f.relative_to(DATA)),index=i,depth=int(b['depth']),simple=float(old[j]),
                         auxiliary=float(aux[j]),auxiliary_D=float(auxD[j]),nearby=best))
    out=dict(initial=len(refs),samples=rows,new=list(new.values()))
    (DATA/'marked_center_sample.json').write_text(json.dumps(out)+'\n')
    for subset in (rows,rows[::2],rows[1::2]):
        print(len(subset),*[sum(r[k]<10.76 for r in subset) for k in ('simple','auxiliary_D','auxiliary','nearby')],
              sum(r['nearby']<10.76<=min(r['simple'],r['auxiliary']) for r in subset),flush=True)
    print('new witnesses',len(new),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--samples',type=int,default=768)
    experiment(p.parse_args().samples)
