"""Exclude additional ambient minima of the third weight on a reduced three-dimensional binary chart."""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import product
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb

from ambient import am,certificate
from binary_support import Chart,ball_test,poly_out
from binary_derivatives import BinaryJets,interval
from cover_flat_minima import signed,tighten
from flat_support import DATA
from optimize import integer_reduce

TAU=69/64
OUT=DATA/'binary_minima_local'


@lru_cache(5)
def lookup(i,j,fast=False):
    rows=json.loads((DATA/'binary_factors.json').read_text())
    c=Chart(rows[i],j,local_systole=TAU)
    if fast:
        from binary_fast import FastJets,short_pool
        c.short_pool=short_pool(c)
        return c,FastJets(c)
    return c,BinaryJets(c)


def halves(chart,lo,hi):
    f=np.array([np.sqrt(chart.r+chart.r**2/chart.s)]*2+[np.sqrt(2*chart.r)])
    j=int(np.argmax((hi-lo)*f));mid=(lo[j]+hi[j])/2
    b=hi.copy();b[j]=mid;a=lo.copy();a[j]=mid
    return (lo,b),(a,hi)


def ambient_negative(chart,lo,hi):
    h=chart.metric(*[interval(l,h) for l,h in zip(lo,hi)],0)
    v=np.array([[float(h[j,k].mid()) for k in range(5)] for j in range(5)])
    u=sp.Matrix(integer_reduce(v)[1])
    assert abs(u.det())==1
    t=am(u)
    h=t.transpose()*h*t
    try:
        z=certificate(h,'E3',10,4.75,True,True)
    except (ArithmeticError,ValueError,AssertionError,MemoryError,np.linalg.LinAlgError):
        return None
    return z if z['negative_interval'][0]>0 else None


def work(i,j,prefix,cap,depth,target=OUT,fast=False,staged=False):
    c,g=lookup(i,j,fast);start=perf_counter()
    rows=[];hess=[];neg=[];nodes=0;packets=0
    radius=51/256 if fast else 5/128
    def visit(code,lo,hi,master=None,packet=None,pw=1.e100):
        nonlocal nodes,packets
        nodes+=1
        if poly_out(c,lo,hi)>=0:
            rows.append([code,'outside']);return
        if fast:
            from binary_fast import short_box
            short=short_box(c,c.short_pool,lo,hi)
            if short is not None:
                rows.append([code,'short',*short]);return
        idx,rad=ball_test(c,lo,hi)
        if rad<radius:
            rows.append([code,'D',idx]);return
        wid=max(hi-lo)
        if wid<.30:
            if master is None and not staged:
                master=g.make(lo,hi,14,6)
            if packet is None or wid<.06 and pw>.095 or wid<.014 and pw>.025:
                vc,rc=(8,3.5) if wid>.12 else (10,4.75) if wid>.035 else (14,6)
                if staged and (master is None or master[0]<rc):
                    master=(rc,g.make(lo,hi,vc,rc,True))
                packet=g.select(master[1] if staged else master,lo,hi,vc,rc);packets+=1;pw=wid
            if fast:
                jet,pairs,tr=g.values(packet,lo,hi,1 if wid>.11 else 2,True)
                k=np.argmin(tr)
                if tr[k]<0:
                    rows.append([code,'transverse',list(pairs[k]),tr[k]]);return
            else:jet=g.eval(packet,lo,hi,1 if wid>.11 else 2)
            sg=signed(jet)
            if sg:
                rows.append([code,'gradient',sg]);return
            if wid<=.11:
                m=(lo+hi)/2
                dg=g.eval(packet,m,m,1)
                sg,curv,prop=tighten(lo,hi,dg,jet)
                if sg:
                    rows.append([code,'mean',sg]);return
                if curv is not None:
                    rows.append([code,'restricted_negative',curv]);return
                if prop is not None:
                    sl,sh=prop
                    if np.any(sl>sh):
                        rows.append([code,'Newton_empty']);return
                    idx,rad=ball_test(c,sl,sh)
                    if rad<radius:
                        rows.append([code,'Newton_D',idx]);return
                    for b,(u,v) in enumerate(neg):
                        if np.all(sl>=u) and np.all(sh<=v):
                            rows.append([code,'Newton_negative',b]);return
                    if max(sh-sl)<.0006:
                        pad=max(.000002,max(sh-sl)/4)
                        for delta in (max(.00008,pad),0.):
                            u=sl-delta;v=sh+delta
                            z=ambient_negative(c,u,v)
                            if z is not None:
                                b=len(neg);hess.append(dict(lo=u.tolist(),hi=v.tolist(),**z))
                                neg.append((u,v));rows.append([code,'Newton_negative',b]);return
        if len(code)>=depth or nodes>=cap:
            rows.append([code,'open']);return
        for n,(a,b) in enumerate(halves(c,lo,hi)):
            visit(code+str(n),a,b,master,packet,pw)
    lo,hi=c.box
    for bit in prefix:lo,hi=halves(c,lo,hi)[int(bit)]
    if np.all(c.box[0]<=c.box[1]):visit(prefix,lo,hi)
    target.mkdir(exist_ok=True,parents=True)
    path=target/f'chart_{i:02d}_{j:02d}_{prefix or "root"}.json.gz'
    data=dict(family=i,chart=j,prefix=prefix,fast=fast,staged=staged,radius=radius,box=c.box.tolist(),candidates=c.candidates,
              nodes=nodes,packets=packets,leaves=rows,hessians=hess,seconds=perf_counter()-start)
    with gzip.open(path,'wt') as fp:json.dump(data,fp,separators=(',',':'))
    from collections import Counter
    return i,j,prefix,nodes,dict(Counter(x[1] for x in rows)),round(data['seconds'],2)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('families',type=int,nargs='*')
    a.add_argument('--charts',type=int,nargs='*');a.add_argument('--prefix',type=int,default=3)
    a.add_argument('--codes',nargs='*');a.add_argument('--jobs',type=int,default=4)
    a.add_argument('--depth',type=int,default=55);a.add_argument('--cap',type=int,default=1000000)
    a.add_argument('--out',type=type(OUT),default=OUT);a.add_argument('--fast',action='store_true')
    a.add_argument('--staged',action='store_true')
    t=a.parse_args()
    if t.fast and t.out==OUT:a.error('choose a separate directory for the fast cover')
    rows=json.loads((DATA/'binary_factors.json').read_text())
    codes=t.codes if t.codes else [''.join(c) for c in product('01',repeat=t.prefix)]
    tasks=[(i,j,p,t.cap,t.depth,t.out,t.fast,t.staged) for i in (t.families or range(len(rows))) for j in (t.charts or range(len(rows[i]['orbit'])))
           for p in codes if not (t.out/f'chart_{i:02d}_{j:02d}_{p or "root"}.json.gz').exists()]
    with ProcessPoolExecutor(t.jobs) as pool:
        for job in as_completed([pool.submit(work,*v) for v in tasks]):print(job.result(),flush=True)
