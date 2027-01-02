"""Complete depth-limit leaves of existing symmetry-locus comparison trees."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp

from distance_search import nearby
from flat_support import DATA
from length_blocks import make
from real_block_cover import chart
from reduce_search import match_d
from stationary_blocks import dgram


def solve(task):
    dim,file,saved,top,cap=task
    start=perf_counter()
    target=DATA/f'real_repaired_{dim}'/file.name
    if target.exists():return file.name,'saved'
    with gzip.open(file,'rt') as stream:record=json.load(stream)
    raw=[v[0] for v in record['leaves'] if v[1]=='open']
    if not raw:return file.name,'complete'
    model=make(chart(record['family'],record['chart'],False,dim,True))
    model.lean=False
    assert np.array_equal(model.box,record['box'])
    for c in record['centers']:
        H=np.array(c['raw'],np.int64);U=np.array(c['basis'],np.int64)
        assert abs(sp.Matrix(U).det())==1 and sp.Matrix(U).T*sp.Matrix(H)*sp.Matrix(U)==dgram()
        model.add_mark(c['dual'],H,U)
    assert len(model.marks)==len(record['centers'])
    extra=[];pending=0;total=0;probes=0;added=0
    def visit(k,lo,hi,depth):
        nonlocal pending,total,probes,added
        total+=1
        cut=model.geometry(lo,hi) or model.check_bounds(None,lo,hi)
        if cut is None:
            mid=(lo+hi)*.5
            if depth in (0,5,10):
                H=model.floating_metric(mid,0)
                # Proposals only. Only an independently matched integral center may enter.
                marks,_=nearby(H,.815);probes+=1
                for c in sorted(marks,key=lambda v:v['dist']):
                    G=np.array(c['gram'],np.int64);side=int(c['dual'])
                    if (side,tuple(G.flat)) in model.bank_keys:continue
                    U,_=match_d(G*4.**(-.2),False)
                    assert U is not None
                    u=sp.Matrix(U)
                    assert abs(u.det())==1 and u.T*sp.Matrix(G)*u==dgram()
                    model.add_mark(side,G,np.array(U,np.int64));added+=1
                cut=model.check_bounds(None,lo,hi)
            if cut is None:
                support=model.tangent(model.packet(mid,True),mid)
                cut=model.check_bounds(support,lo,hi)
        if cut is not None:
            extra.append([k,*cut]);return
        if depth>=top or total>=cap:
            pending+=1;extra.append([k,'open']);return
        for b,(l,h) in enumerate(model.split(lo,hi)):visit(k+str(b),l,h,depth+1)
    for k in raw:
        lo,hi=model.box.copy()
        for digit in k:lo,hi=model.split(lo,hi)[int(digit)]
        visit(k,lo,hi,0)
    if pending:return file.name,dict(open=pending,added=added,probes=probes,nodes=total,seconds=perf_counter()-start)
    record['leaves']=[v for v in record['leaves'] if v[1]!='open']+extra
    record['stats']=dict(Counter(v[1] for v in record['leaves']))
    record['nodes']+=total-len(raw)
    record['centers']=[m[2] for m in model.marks]
    record['repair']=dict(base=file.parent.name,original_open=len(raw),new_nodes=total,center_queries=probes,added_centers=added)
    # The restricted global-minimum hypotheses used for the extra leaves may also
    # be used for the old leaves. Their clipping bounds only become stronger.
    record['stationary']=True;record['ordinary']=True;record['length']=True
    record['seconds']+=perf_counter()-start
    if saved:
        target.parent.mkdir(exist_ok=True);tmp=target.with_suffix('.part')
        with gzip.open(tmp,'wt') as stream:json.dump(record,stream,separators=(',',':'))
        tmp.replace(target)
    return file.name,dict(original=len(raw),added=added,probes=probes,nodes=total,seconds=perf_counter()-start)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,required=True)
    p.add_argument('files',type=Path,nargs='+');p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--depth',type=int,default=14);p.add_argument('--cap',type=int,default=1200000)
    p.add_argument('--save',action='store_true');a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        tasks=[(a.dim,f,a.save,a.depth,a.cap) for f in a.files]
        for r in as_completed([pool.submit(solve,t) for t in tasks]):print(r.result(),flush=True)
