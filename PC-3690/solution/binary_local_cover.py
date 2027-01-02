"""Exclude ambient minima on the reduced binary families using the local height cutoff."""
import argparse
import gzip
import json
import os
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb

from binary_derivatives import BinaryJets
from binary_fast import short_box, short_pool, FastJets
from binary_model import model, subdivide
from binary_support import Chart, ball_test, low_bound, poly_out, tangent
from cover_binary_minima import ambient_negative, halves
from cover_flat_minima import signed, tighten
from flat_support import DATA


TAU=9/8
HEIGHT=73.5
RADIUS=51/256
PRE=DATA/'binary_local_patches'
MODELS=DATA/'binary_local_models'


@lru_cache(4)
def setup(i,j):
    rows=json.loads((DATA/'binary_factors.json').read_text())
    maps=json.loads((DATA/'binary_chart_maps.json').read_text())
    c=Chart(rows[i],j,local_systole=TAU,strict_stable=True)
    lo,hi=c.box.copy()
    reflection=maps[i][j]['reflection']
    assert maps[i][j]['rep']==j
    if reflection:lo[2]=0.
    return c,lo,hi


def write_record(path,data):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix(f'.{os.getpid()}.writing')
    with gzip.open(tmp,'wt') as f:json.dump(data,f,separators=(',',':'))
    tmp.replace(path)


def precover(i,j,target=PRE):
    t=perf_counter()
    c,start,end=setup(i,j);leaves=[];calls=0
    pool=short_pool(c) if np.all(start<=end) else []
    def visit(lo,hi,code,raw=None,support=None,age=0.):
        nonlocal calls
        a=poly_out(c,lo,hi)
        if a>=0:leaves.append([code,'outside',a]);return
        z=short_box(c,pool,lo,hi,TAU)
        if z is not None:leaves.append([code,'short',*z]);return
        cand,rad=ball_test(c,lo,hi)
        if rad<RADIUS:leaves.append([code,'D',cand,rad]);return
        if support is not None:
            v=low_bound(c,support,lo,hi)[0]
            if v>=HEIGHT:leaves.append([code,'height',float(v)]);return
        wid=max(hi-lo)
        if wid<.8 and (raw is None or age>wid*2.1):
            raw=c.packet((lo+hi)/2,6,2.75);age=wid;calls+=1
        if raw is not None:
            support=tangent(c,raw,(lo+hi)/2)
            v=low_bound(c,support,lo,hi)[0]
            if v>=HEIGHT:leaves.append([code,'height',float(v)]);return
        target=np.array([.1875,.1875,.25]) if c.r==2 else np.array([.3125,.3125,.25])
        if np.all(hi-lo<=target):
            leaves.append([code,'patch',lo.tolist(),hi.tolist()]);return
        for bit,(a,b) in enumerate(halves(c,lo,hi)):visit(a,b,code+str(bit),raw,support,age)
    if np.all(start<=end):visit(start,end,'')
    data=dict(family=i,chart=j,box=[start.tolist(),end.tolist()],leaves=leaves,packets=calls,seconds=perf_counter()-t)
    write_record(target/f'chart_{i}_{j}.json.gz',data)
    return i,j,dict(Counter(v[1] for v in leaves)),round(data['seconds'],2)


def representatives():
    m=json.loads((DATA/'binary_chart_maps.json').read_text())
    return [(i,j) for i,r in enumerate(m) for j,v in enumerate(r) if v['rep']==j]


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--family',type=int,nargs='*');ap.add_argument('--chart',type=int,nargs='*')
    ap.add_argument('--jobs',type=int,default=1)
    a=ap.parse_args()
    jobs=[(i,j) for i,j in representatives() if (a.family is None or i in a.family) and (a.chart is None or j in a.chart)
          and not (PRE/f'chart_{i}_{j}.json.gz').exists()]
    with ProcessPoolExecutor(a.jobs) as workers:
        for f in as_completed([workers.submit(precover,*job) for job in jobs]):print(f.result(),flush=True)
