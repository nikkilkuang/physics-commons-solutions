"""Close common ancestors of depth-limit leaves in the fixed-locus covers."""
import argparse
from bisect import bisect_left
from collections import Counter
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


def repair(dim,file,samples,depth,cap,save):
    start=perf_counter()
    target=DATA/f'real_repaired_{dim}'/file.name
    if target.exists():
        return {'file':file.name,'saved':True}
    with gzip.open(file,'rt') as src:
        rec=json.load(src)
    assert rec['cutoff'] is None
    leaves=sorted(rec['leaves'],key=lambda r:r[0])
    del rec['leaves']
    keys=[r[0] for r in leaves]
    opens=[r[0] for r in leaves if r[1]=='open']
    if not opens:
        return {'file':file.name,'open':0}
    model=make(chart(rec['family'],rec['chart'],False,dim,True))
    model.lean=False
    assert np.array_equal(model.box,rec['box'])
    for row in rec['centers']:
        H=np.array(row['raw'],np.int64)
        U=sp.Matrix(row['basis'])
        assert abs(U.det())==1 and U.T*sp.Matrix(H)*U==dgram()
        model.add_mark(row['dual'],H,np.array(U,np.int64))
    assert len(model.marks)==len(rec['centers'])
    old_centers=len(model.marks)
    probes=0

    def box_at(path):
        lo,hi=model.box.copy()
        for bit in path:
            lo,hi=model.split(lo,hi)[int(bit)]
        return lo,hi

    def discover(lo,hi):
        nonlocal probes
        point=model.floating_metric((lo+hi)*.5,0)
        candidates,_=nearby(point,.82)
        probes+=1
        for r in sorted(candidates,key=lambda x:x['dist']):
            H=np.array(r['gram'],np.int64)
            side=int(r['dual'])
            if (side,tuple(H.flat)) in model.bank_keys:
                continue
            v,_=match_d(H*4.**(-.2),False)
            U=sp.Matrix(v)
            assert abs(U.det())==1 and U.T*sp.Matrix(H)*U==dgram()
            model.add_mark(side,H,np.array(U,np.int64))

    for i in sorted(set(np.linspace(0,len(opens)-1,min(samples,len(opens))).astype(int))):
        discover(*box_at(opens[i]))
    new=[]
    edits=[]
    total=unresolved=0
    def visit(k,lo,hi,left,right,grow=-1):
        nonlocal total,unresolved
        total+=1
        if total>cap:
            raise TimeoutError((k,total))
        if grow<0 and opens[left]==k:
            assert right==left+1
            grow=0
        cut=model.geometry(lo,hi) or model.check_bounds(None,lo,hi)
        if cut is None and grow>=0:
            if grow in (0,5,10):
                discover(lo,hi)
                cut=model.check_bounds(None,lo,hi)
            if cut is None:
                mid=(lo+hi)*.5
                cut=model.check_bounds(model.tangent(model.packet(mid,True),mid),lo,hi)
        if grow==0:
            edits.append(k)
        if cut is not None:
            if grow<0:
                edits.append(k)
            new.append([k,*cut])
            return
        if grow>=depth:
            new.append([k,'open'])
            unresolved+=1
            return
        kids=model.split(lo,hi)
        if grow>=0:
            for j,(l,h) in enumerate(kids):
                visit(k+str(j),l,h,left,right,grow+1)
        else:
            middle=bisect_left(opens,k+'1',left,right)
            for j,(l,h) in enumerate(kids):
                a,b=(left,middle) if j==0 else (middle,right)
                if a<b:
                    visit(k+str(j),l,h,a,b)

    prefix=rec['prefix']
    visit(prefix,*box_at(prefix),0,len(opens))
    if unresolved:
        return dict(file=file.name,open=unresolved,visits=total,seconds=perf_counter()-start)
    out=[]
    pos=0
    for k in sorted(edits):
        a=bisect_left(keys,k)
        b=bisect_left(keys,k+'2')
        assert pos<=a<b
        out.extend(leaves[pos:a])
        pos=b
    out.extend(leaves[pos:])
    out.extend(new)
    counts=Counter(r[1] for r in out)
    assert 'open' not in counts
    rec.update(leaves=out,nodes=2*len(out)-1,stats=dict(counts),stationary=True,ordinary=True,length=True,
               centers=[r[2] for r in model.marks],seconds=rec['seconds']+perf_counter()-start)
    info=dict(base=file.parent.name,original_open=len(opens),branch_visits=total,changed_prefixes=len(edits),
              replacements=len(new),center_queries=probes,added_centers=len(model.marks)-old_centers)
    rec['repair']=info
    if save:
        target.parent.mkdir(exist_ok=True)
        tmp=target.with_suffix('.part')
        with gzip.open(tmp,'wt',compresslevel=4) as stream:
            json.dump(rec,stream,separators=(',',':'))
        tmp.replace(target)
    return dict(file=file.name,nodes=rec['nodes'],repair=info,seconds=perf_counter()-start)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--dim',type=int,required=True)
    p.add_argument('--samples',type=int,default=18)
    p.add_argument('--depth',type=int,default=14)
    p.add_argument('--cap',type=int,default=500000)
    p.add_argument('--save',action='store_true')
    p.add_argument('files',nargs='+',type=Path)
    a=p.parse_args()
    for f in a.files:
        print(repair(a.dim,f,a.samples,a.depth,a.cap,a.save),flush=True)
