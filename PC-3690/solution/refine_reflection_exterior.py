"""Refine lower tangents at positive mixtures of exterior metrics of box vertices."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from pathlib import Path
import json

import numpy as np
from flint import arb,ctx,fmpq_mat

from check_deep_reflection_values import (
    EDGES, GRID, NAMES, OUT, UNIT, basis, exact_extrema, inputs, tensors, upper, vertices,
)
from check_reflection_exterior_mix import find_weights, geometric_rows, numeric_columns
from ewald import compound


def averaged_norms(chart,lo,hi,piv,dual):
    shear=list(product(*zip(lo[5:],hi[5:],strict=True)))
    B=np.array(basis(chart).tolist(),float)
    mean=[np.zeros((n,n)) for n in (5,5,10,10)]
    for i,w in dual.items():
        s,k=divmod(i,len(piv))
        n=np.eye(5);n[tuple(np.array(EDGES).T)]=shear[s]
        z=n@B
        h=(z.T@(np.array(piv[k],float)[:,None]*z))*4**(-.2)
        v=np.linalg.inv(h)
        for dest,g in zip(mean,(h,v,compound(h),compound(v)),strict=True):
            dest+=w*g
    return mean


def strong_test(chart,lo,hi,steps):
    piv=vertices(lo,hi)
    if not piv:return 'determinant',{}
    m,c,_=tensors(chart,lo,hi)
    keys=geometric_rows(chart,lo,hi)
    geo=numeric_columns(lo,hi,piv,keys)
    levels=[arb('68.831070127')+arb(10773)/80000,arb('26.231529092')+arb(4023)/80000]
    passed={}
    for k,name in enumerate(NAMES):
        rows=list(keys)
        slacks=geo-np.asarray([q[2][k] for q in rows])/UNIT
        mat,intercept=m[name],c[name]
        refs=[]
        for j in range(steps+1):
            threshold=intercept-upper(UNIT*levels[k])
            row=([name,j],mat,[threshold]*2)
            rows.append(row)
            column=numeric_columns(lo,hi,piv,[row])-threshold/UNIT
            slacks=np.column_stack((slacks,column))
            result=find_weights(slacks,return_mixture=True)
            if result is None:break
            if isinstance(result,dict):
                if j==steps:break
                ref=averaged_norms(chart,lo,hi,piv,result)
                refs.append([v.tolist() for v in ref])
                nextmat,nextc,_=tensors(chart,lo,hi,ref)
                mat,intercept=nextmat[name],nextc[name]
                continue
            mixed=[None]*4;total=0;witness=[]
            for (label,matrix,cut),raw in zip(rows,result,strict=True):
                weight=int(raw)
                if weight<=0:continue
                total+=weight*cut[k]
                witness.append([label,weight])
                for slot,a in enumerate(matrix):
                    if a is not None:
                        term=fmpq_mat(a)*weight
                        mixed[slot]=term if mixed[slot] is None else mixed[slot]+term
            bound=exact_extrema(lo,hi,{name:mixed})[name]
            gap=total*GRID-bound
            if gap>0:
                passed[name]=dict(weights=witness,positive_integer_gap=gap,references=refs)
            break
    return ('mixed' if len(passed)==2 else 'open'),passed


def verify_input(index,job,steps,newdepth,force):
    chart,gen,src,signature,row,lo,hi=job
    data=OUT/'exterior_refinements';data.mkdir(exist_ok=True)
    path=data/f'box_{index:03d}.json'
    if path.exists():
        saved=json.loads(path.read_text())
        if 'open' not in saved['counts'] or (not force and saved['depth']>=newdepth):return saved
    records=[];splits={}
    def process(k,l,h):
        kind,w=strong_test(chart,l,h,steps)
        if kind!='open' or len(k)>=newdepth:
            records.append([k,kind,w]);return
        widths=np.r_[(h[:5]-l[:5])/l[:5],h[5:]-l[5:]]
        axis=int(np.argmax(widths));m=(h[axis]+l[axis])/2
        assert l[axis]<m<h[axis]
        splits[k]=[axis,float(m)]
        high=h.copy();high[axis]=m;low=l.copy();low[axis]=m
        process(k+'0',l,high);process(k+'1',low,h)
    process('',lo,hi)
    out=dict(chart=chart,generation=gen,file=src,source_sha256=signature,row=row,
             depth=newdepth,steps=steps,splits=splits,leaves=records,counts=dict(Counter(r[1] for r in records)))
    tmp=path.with_suffix('.new');tmp.write_text(json.dumps(out,separators=(',',':'))+'\n');tmp.replace(path)
    return out


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--indices',type=int,nargs='*');p.add_argument('--pilot',type=int,default=0)
    p.add_argument('--depth',type=int,default=0);p.add_argument('--steps',type=int,default=4);p.add_argument('--force',action='store_true')
    z=p.parse_args();ctx.prec=148
    jobs=inputs();ids=list(range(len(jobs))) if z.indices is None else z.indices
    if z.pilot:ids=np.linspace(0,len(jobs)-1,z.pilot,dtype=int).tolist()
    for i in ids:
        rec=verify_input(i,jobs[i],z.steps,z.depth,z.force)
        print(i,rec['chart'],rec['counts'],flush=True)
