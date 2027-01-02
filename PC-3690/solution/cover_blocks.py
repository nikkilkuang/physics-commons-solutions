"""Bisect reduced block charts, recording every exclusion and every open box."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
from time import perf_counter

import numpy as np

from block_filters import find_center, kz_proposals, proximity, quick
from block_support import Model, qualified_widths
from flat_support import DATA, REF


@lru_cache(12)
def make(label,index):
    m=Model(label,index);m.kzs=kz_proposals(m.blocks)
    pack=m.packet(m.box.mean(axis=0),10,4.5)
    vectors=[np.array(s[0]) for s in pack[:2]]
    for du in (0,1):
        v=vectors[du];raw=m.grams[du][0]
        coeff=v@np.linalg.inv(raw).T
        hh=m.metric(m.box.mean(axis=0),du)
        norm=((coeff@hh)*coeff).sum(axis=1)
        vectors[du]=v[np.argsort(norm)[:80]]
    return m,pack,vectors


def divide(m,lo,hi):
    i=int(np.argmax(qualified_widths(m,lo,hi)))
    z=(lo[i]+hi[i])/2
    a=lo.copy();a[i]=z;b=hi.copy();b[i]=z
    return (lo,b),(a,hi)


def work(args):
    label,index,startcode,depth,nodecap,directory,skip_energy=args
    begin=perf_counter()
    m,base,vec=make(label,index);centers=[];seen=set()
    lo,hi=m.box
    for c in startcode:lo,hi=divide(m,lo,hi)[int(c)]
    counts=Counter();leaves=[];n=0;packets=0;tans=0
    def visit(lo,hi,code,packet,pwidth,support):
        nonlocal n,packets,tans
        n+=1
        ev=quick(m,lo,hi,vec)
        if ev is None:
            length=len(code);wid=qualified_widths(m,lo,hi);width=wid.max();mid=(lo+hi)/2
            at=np.zeros(2,bool);ci=-1;distance=1e20
            if width<.10:
                if width<.065 and (z:=find_center(m,mid,seen)) is not None:
                    centers.append(z)
                for j,mark in enumerate(centers):
                    dst=proximity(m,lo,hi,mark)
                    if dst<distance:ci,distance=j,dst
                at=distance<np.array([5/128,6/128])
            if at.all():ev=['ball',ci,distance]
            elif not skip_energy and (width<.8 or len(mid)<=8):
                low=m.support_lower(support,lo,hi) if support is not None else np.full(2,-1e80)
                if not (at | (low>REF)).all():
                    if (width<.42 and pwidth>1.) or (width<.105 and pwidth>.3):
                        packet=m.packet(mid,10,4.5);pwidth=width;packets+=1
                    support=m.tangent(packet,mid);tans+=1
                    low=m.support_lower(support,lo,hi)
                if (at | (low>REF)).all():ev=['value',list(low),ci if at.any() else -1]
            if ev is None:
                if length>=depth or n>=nodecap:ev=['open']
                else:
                    left,right=divide(m,lo,hi)
                    visit(*left,code+'0',packet,pwidth,support)
                    visit(*right,code+'1',packet,pwidth,support)
                    return
        counts[ev[0]]+=1;leaves.append([code,*ev])
    if (lo<=hi).all():visit(lo,hi,startcode,base,1e50,None)
    left=sum(Fraction(1,2**len(e[0])) for e in leaves if e[1]=='open')
    total=sum(Fraction(1,2**len(e[0])) for e in leaves)
    assert not leaves or total==Fraction(1,2**len(startcode))
    for c in centers:c.pop('_inverse',None)
    out=dict(id=label,index=index,prefix=startcode,box=m.box.tolist(),leaves=leaves,centers=centers,
             open_volume=str(left),counts=dict(counts),nodes=n,packets=packets,tangents=tans,
             seconds=perf_counter()-begin)
    dest=Path(directory)/f'class_{index:02d}_{startcode or "root"}.json.gz'
    with gzip.open(dest,'wt') as f:json.dump(out,f,separators=(',',':'))
    return index,startcode,n,dict(counts),float(left),out['seconds']


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('label')
    ap.add_argument('--indices',nargs='*',type=int)
    ap.add_argument('--prefix',type=int,default=0);ap.add_argument('--codes',nargs='*')
    ap.add_argument('--depth',type=int,default=55);ap.add_argument('--cap',type=int,default=1000000)
    ap.add_argument('--jobs',type=int,default=4);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--skip-energy',action='store_true')
    a=ap.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    from block_charts import get_class
    ids=a.indices if a.indices else list(range(len(get_class(a.label)[1])))
    codes=a.codes if a.codes else [''.join(v) for v in product('01',repeat=a.prefix)]
    todo=[(a.label,i,c,a.depth,a.cap,str(a.out),a.skip_energy) for i in ids for c in codes
          if not (a.out/f'class_{i:02d}_{c or "root"}.json.gz').exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(work,j) for j in todo]):
            print(f.result(),flush=True)
