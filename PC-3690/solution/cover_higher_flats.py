"""Certify both global comparisons on full rational scaling flats of dimensions 3 and 4."""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

import numpy as np

from flat_support import DATA,Flat,REF,proof_bound,outside_poly,ball_match

OUT=DATA/'higher_covers'


def families():
    ids={r['id'] for r in json.loads((DATA/'higher_flats.json').read_text())}
    split=json.loads((DATA/'split_classes.json').read_text())
    return [r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['id'] in ids and r['id'] not in split]


def cover(index,replay=False):
    start=perf_counter();row=families()[index];f=Flat(row)
    OUT.mkdir(exist_ok=True)
    path=OUT/f'flat_{index:02d}.json.gz'
    lower=np.floor(np.array(f.low[:-1])*64)/64
    upper=np.ceil(np.array(f.high[:-1])*64)/64
    assert (lower<upper).all()
    mat=np.array([m for m,_ in f.poly]);rhs=np.array([v for _,v in f.poly])
    assert all(F(float(t)).denominator<=2 for t in mat.ravel())
    r=np.array(f.ranks)
    pattern=np.sqrt(r[:-1]+r[:-1]**2/r[-1])
    exact=np.array([d['parameter'] for d in f.dmetrics]).reshape((-1,f.n,2))
    source=gzip.open(path,'rt') if replay else None
    expect=json.load(source) if replay else None
    old={v[0]:v[1:] for v in expect['leaves']} if replay else None
    if replay:
        source.close()
        assert expect['id']==row['id'] and expect['candidates']==f.dmetrics
    leaves=[];packets={};last={}
    sizes=[5/128,6/128];ncell=0
    def visit(lo,hi,code,parent,center):
        nonlocal ncell
        ncell+=1
        s=outside_poly(mat,rhs,lo,hi)
        if s>=0:ev=['stable',int(s)]
        else:
            j,dist=ball_match(exact,r,lo,hi)
            at=[j>=0 and dist<w*w for w in sizes]
            if all(at):ev=['ball',int(j),dist]
            else:
                mid=(lo+hi)/2
                wid=(hi-lo)*pattern
                # A fixed charge list stays a valid lower bound everywhere. The
                # occasional replacement only captures more short vectors.
                parent_w=last.get(parent,100.)
                if parent is None or (wid.max()<=.62 and parent_w>1.) or (wid.max()<=.15 and parent_w>.4):
                    parent=code
                    center=mid if code else np.zeros(f.dim)
                    last[parent]=wid.max()
                    packets[parent]=f.packet(center,9,4.)
                    new=True
                else:new=False
                z=proof_bound(f,packets[parent],lo,hi)
                if all(a or v>ref for a,v,ref in zip(at,z,REF)):
                    ev=['value',parent,list(z),int(j) if any(at) else -1,dist if any(at) else 0.]
                else:
                    if len(code)>=72:raise ArithmeticError((index,code,lo,hi,z,dist))
                    idx=int(np.argmax(wid));a=hi.copy();a[idx]=mid[idx];b=lo.copy();b[idx]=mid[idx]
                    visit(lo,a,code+'0',parent,center);visit(b,hi,code+'1',parent,center)
                    if new:packets.pop(parent,None)
                    return
                if new:packets.pop(parent,None)
        if replay:
            other=old.pop(code)
            assert other[0]==ev[0]
        else:leaves.append([code,*ev])
    visit(lower,upper,'',None,None)
    if replay:assert not old
    else:
        out=dict(id=row['id'],candidates=f.dmetrics,box=[lower.tolist(),upper.tolist()],leaves=leaves,
                 nodes=ncell,packets=len(last),seconds=perf_counter()-start)
        with gzip.open(path,'wt') as dest:json.dump(out,dest,separators=(',',':'))
    return index,row['id'],ncell,len(f.dmetrics),len(last),perf_counter()-start


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('indices',nargs='*',type=int);ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--replay',action='store_true')
    a=ap.parse_args()
    ids=a.indices or list(range(len(families())))
    with ProcessPoolExecutor(a.jobs) as pool:
        futures=[pool.submit(cover,i,a.replay) for i in ids]
        for fut in as_completed(futures):print(fut.result(),flush=True)
