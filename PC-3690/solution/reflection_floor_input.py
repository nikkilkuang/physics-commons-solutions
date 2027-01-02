"""Transport existing minimizer systoles and least areas to the fixed midpoint."""
import argparse
import json
import os
from pathlib import Path

from flint import arb, ctx
import sympy as sp

from ambient import bounds
from check_pivot_inputs import index_of
from pivot_chart import OUT,base


def possible(r):
    c=(r/arb(2).sqrt()).cosh()
    q=arb(77)/64
    a=arb(149)/128
    assert q<arb(79)/64/c and a<arb(151)/128/c.sqrt()
    return q,a


def strengthen(folder,target):
    ctx.prec=184
    meta=json.loads((folder/'domain.json').read_text())
    m=base(meta['dimension'],meta['family'],meta['chart'])
    assert meta['dimension']==10 and meta['global_min'] is False
    q,a=possible(arb(3)/10);floor=[arb(1),q,a*a,a*a,q,arb(1)]
    B=m.b
    raw=[B,B.inv().T]
    den=[int(sp.ilcm(1,*[v.q for v in b])) for b in raw]
    original=(folder/'tube_300'/'input.txt').read_text().splitlines()
    rows=original.copy();ns,ncut,nk,nv,nc,nt=map(int,rows[0].split()[:6]);assert ns==6
    start=3+ns
    for j in range(start,start+ncut):
        mask,old=rows[j].split();inds=[k for k in range(5) if int(mask)>>k&1]
        rank=len(inds);idx=index_of(B,inds)
        bound=bounds(floor[rank]/(idx**2*m.scale**rank))[0]
        assert bound>=float(old)
        rows[j]=mask+' '+format(bound,'.17g')
    start+=ncut+nk
    for j in range(start,start+nv):
        s,old,*v=rows[j].split();side=int(s)
        bound=bounds(q*den[side]**2/m.scale**(1-2*side))[0]
        assert bound>=float(old)
        rows[j]=' '.join([s,format(bound,'.17g'),*v])
    assert len(rows)==start+nv+nc+nt
    target.mkdir(exist_ok=True)
    for k in ('centers.json','charges.npz','domain.json','input.txt','input_audit.json','packets.json',
              'packets.txt','physical_audit.json','physical_charges.txt','support_points.npy'):
        if not (target/k).exists():os.link(folder/k,target/k)
    tube=target/'tube_300';tube.mkdir(exist_ok=True)
    if not (tube/'packets.txt').exists():os.link(folder/'tube_300'/'packets.txt',tube/'packets.txt')
    (tube/'input.txt').write_text('\n'.join(rows)+'\n')
    info=dict(source=folder.name,radius='3/10',length='77/64',area='149/128',
              changed_prefix=ncut,changed_probes=nv,usage='ambient global minimizer midpoint only')
    (target/'transported_floors.json').write_text(json.dumps(info)+'\n')
    return info


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('target');z=p.parse_args()
    assert z.source!=z.target and '/' not in z.source+z.target
    print(strengthen(OUT/z.source,OUT/z.target))
