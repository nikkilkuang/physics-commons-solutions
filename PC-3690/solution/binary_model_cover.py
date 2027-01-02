"""Exhaust the preselected three-parameter patches by polynomial and direct interval tests."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import product
from math import comb
from time import perf_counter

import numpy as np
from flint import arb

from ambient import bounds
from binary_derivatives import BinaryJets
from binary_fast import FastJets,short_pool,short_box
from binary_local_cover import PRE,MODELS,TAU,RADIUS,HEIGHT,setup,write_record
from binary_model import kernel_mass,model,subdivide
from binary_support import poly_out,ball_test,low_bound,tangent
from cover_binary_minima import ambient_negative,halves
from cover_flat_minima import signed,tighten


@lru_cache(4)
def cached(i,j):
    c,_,_=setup(i,j)
    return c,short_pool(c),BinaryJets(c),FastJets(c)


def exact_split(lo,hi):
    j=int(np.argmax(hi-lo));mid=(lo[j]+hi[j])/2
    assert (arb(lo[j])+arb(hi[j]))/2==arb(mid)
    a=hi.copy();a[j]=mid;b=lo.copy();b[j]=mid
    return j,(lo,a),(b,hi)


def cast_bound(B,E,lo,hi):
    n=B.shape[:3]
    weights=[np.array([comb(s-1,j)*.5**(s-1) for j in range(s)]) for s in n]
    jac=[]
    for j in range(3):
        ww=weights.copy()
        ww[j]=np.array([comb(n[j]-2,k)*.5**(n[j]-2) for k in range(n[j]-1)])
        jac.append(np.einsum('a,b,c,abcd->d',*ww,np.diff(B,axis=j)*(n[j]-1),optimize=True))
    try:C=np.linalg.inv(np.array(jac).T)
    except np.linalg.LinAlgError:return lo,hi
    if not np.isfinite(C).all() or np.max(abs(C))>1e6:return lo,hi
    # All three components of y-C*g have Bernstein ordinates y_i - C*B.
    Y=np.moveaxis(np.indices(n),0,-1)/(np.array(n)-1)
    val=Y-B@C.T
    mag=np.max(abs(B),axis=(0,1,2))
    eps=(abs(C)@(E+2.**-44*mag)+2.**-44)*(1+2.**-43)+2.**-800
    low=val.min(axis=(0,1,2));high=val.max(axis=(0,1,2))
    a=[];b=[]
    for k in range(3):
        span=arb(hi[k])-arb(lo[k])
        a.append(max(lo[k],bounds(arb(lo[k])+span*(arb(low[k])-arb(eps[k])))[0]))
        b.append(min(hi[k],bounds(arb(lo[k])+span*(arb(high[k])+arb(eps[k])))[1]))
    return np.array(a),np.array(b)


def extended_packet(g,lo,hi):
    # Bound the omitted real gradient over an explicitly enumerated outer annulus.
    # Both cutoffs select from the same master with identical per-charge norm floors.
    high_v,high_a=14,6.5
    master=g.make(lo,hi,high_v,high_a,True)
    full,outer=g.select(master,lo,hi,high_v,high_a)
    small,coarse=g.select(master,lo,hi,10,4.75)
    mass=arb(outer[0])
    M=max(arb(1),((arb(hi[0])-arb(lo[1]))/2).exp().upper())
    for s,(_,_,w,_,floor) in enumerate(full):
        p=1+int(s>=2);below=floor<=(10 if p==1 else 4.75**2)
        assert np.array_equal(w[below],small[s][2]) and np.array_equal(floor[below],small[s][4])
        z=kernel_mass(g.table,g.kinds[s],g.weights[s],w[~below],floor[~below],1.)
        mass+=2*p*M*arb(z)
    limit=bounds(mass)[1]
    return (small,[min(limit,coarse[0]),coarse[1]]),dict(outer_cutoffs=[high_v,high_a],outer=outer[0],coarse=coarse[0],annular=limit)


def patch(i,j,code,pl,ph,extended=False,directional=False,target=MODELS):
    if (target/f'patch_{i}_{j}_{code}.json.gz').exists():return i,j,code,'already finished'
    start=perf_counter();c,pool,g,fg=cached(i,j)
    lo0,hi0=np.array(pl),np.array(ph)
    rows=[];negative=[];models=[];nn=0;nf=0
    raw=c.packet((lo0+hi0)/2,6,2.75)
    sup=tangent(c,raw,(lo0+hi0)/2)
    def geom(lo,hi,support=sup):
        if np.any(lo>hi):return ['empty']
        v=poly_out(c,lo,hi)
        if v>=0:return ['outside',v]
        z=short_box(c,pool,lo,hi,TAU)
        if z is not None:return ['short',*z]
        k,d=ball_test(c,lo,hi)
        if d<RADIUS:return ['D',k,d]
        e=low_bound(c,support,lo,hi)[0]
        if e>=HEIGHT:return ['height',float(e)]
        for ix,rec in enumerate(negative):
            if np.all(lo>=rec[0]) and np.all(hi<=rec[1]):return ['negative',ix]
        return None

    def direct(lo,hi,path,master=None,selected=None,swidth=0.,depth=0):
        nonlocal nf
        nf+=1
        ev=geom(lo,hi)
        if ev:rows.append([path,'direct_geometry',ev]);return
        wid=max(hi-lo)
        if master is None:
            master=fg.make(lo,hi,14,6,True)
        if selected is None or swidth>.01 and wid<.005:
            selected=fg.select(master,lo,hi,14,6);swidth=wid
        jet,pairs,tr=fg.values(selected,lo,hi,2,True)
        k=tr.argmin()
        if tr[k]<0:rows.append([path,'transverse',list(pairs[k]),float(tr[k])]);return
        s=signed(jet)
        if s:rows.append([path,'direct_gradient',s]);return
        mid=(lo+hi)/2
        cen=fg.eval(selected,mid,mid,1)
        s,curv,clip=tighten(lo,hi,cen,jet)
        if s:rows.append([path,'direct_mean',s]);return
        if curv is not None:rows.append([path,'restricted_negative',curv]);return
        if clip is None:sl,sh=lo,hi
        else:sl,sh=clip
        ev=geom(sl,sh)
        if ev:rows.append([path,'direct_clipped',ev]);return
        if max(sh-sl)<.002:
            for pad in (.00008,0.):
                a=sl-pad;b=sh+pad
                if directional:
                    from three_directional import check,propose
                    S,_,_=propose(c,a,b)
                    result=check(c,a,b,S,vc=12,rc=5.5)
                    cert=dict(negative_interval=[1,14],directional=result) if result['interval'][1]<0 else None
                else:
                    cert=ambient_negative(c,a,b)
                if cert is not None:
                    z=len(negative);negative.append([a.tolist(),b.tolist(),cert])
                    rows.append([path,'direct_clipped',['negative',z]]);return
        if depth>=26:
            rows.append([path,'open',sl.tolist(),sh.tolist()]);return
        if max(sh-sl)<.46*wid:
            rows.append([path,'direct_contract',sl.tolist(),sh.tolist()])
            direct(sl,sh,path+'c',master,selected,swidth,depth+1);return
        _,left,right=exact_split_general(lo,hi)
        direct(*left,path+'0',master,selected,swidth,depth+1)
        direct(*right,path+'1',master,selected,swidth,depth+1)

    def analyze(B,E,lo,hi,path,depth=0):
        nonlocal nn
        nn+=1
        l=B.min(axis=(0,1,2));r=B.max(axis=(0,1,2))
        for k in range(3):
            if l[k]>E[k] or r[k]<-E[k]:
                rows.append([path,'polynomial_sign',k,float(l[k]),float(r[k]),float(E[k])]);return
        sl,sh=cast_bound(B,E,lo,hi)
        ev=geom(sl,sh)
        if ev:rows.append([path,'polynomial_clipped',ev]);return
        if max(sh-sl)<.014 or depth>=12:
            rows.append([path,'use_direct',sl.tolist(),sh.tolist()])
            direct(sl,sh,path+'d');return
        j1,left,right=exact_split(lo,hi);a,b,e=subdivide(B,j1)
        error=np.nextafter(E+e,np.inf)
        analyze(a,error,*left,path+'0',depth+1);analyze(b,error,*right,path+'1',depth+1)

    # A cheap finite positive tangent often closes small boxes before interpolation.
    pending=[]
    def probe(lo,hi,path,depth):
        ev=geom(lo,hi)
        if ev:rows.append([path,'geometry',ev]);return
        if depth==4:
            supp=tangent(c,raw,(lo+hi)/2)
            v=low_bound(c,supp,lo,hi)[0]
            if v>=HEIGHT:rows.append([path,'retangent',float(v)]);return
            pending.append(path);return
        _,left,right=exact_split(lo,hi)
        probe(*left,path+'0',depth+1);probe(*right,path+'1',depth+1)
    probe(lo0,hi0,'',0)
    if pending:
        annulus=None
        if extended:pack,annulus=extended_packet(g,lo0,hi0)
        else:
            master=g.make(lo0,hi0,10,4.75,True)
            pack=g.select(master,lo0,hi0,10,4.75)
        ns=[(10 if u<=.19 else 12)+(2 if extended else 0) for u in hi0-lo0]
        B,E,rec=model(g,pack,lo0,hi0,ns,True)
        models.append(dict(n=ns,error=E.tolist(),annulus=annulus,**rec))
        # Descend through the same four dyadic levels with exact Bernstein subdivision.
        todo=set(pending)
        def run(B,E,lo,hi,path):
            if len(path)==4:
                if path in todo:analyze(B,E,lo,hi,path)
                return
            if not any(t.startswith(path) for t in todo):return
            ax,left,right=exact_split(lo,hi);a,b,e=subdivide(B,ax)
            error=np.nextafter(E+e,np.inf)
            run(a,error,*left,path+'0');run(b,error,*right,path+'1')
        run(B,E,lo0,hi0,'')
    data=dict(family=i,chart=j,code=code,lo=pl,hi=ph,records=rows,models=models,negative=negative,
              polynomial_nodes=nn,direct_nodes=nf,seconds=perf_counter()-start)
    write_record(target/f'patch_{i}_{j}_{code}.json.gz',data)
    return i,j,code,nn,nf,dict(Counter(r[1] for r in rows)),round(data['seconds'],2)


def exact_split_general(lo,hi):
    # The direct enclosure only needs two overlapping closed intervals covering
    # its input. A midpoint from a rounded Newton box can be any interior float.
    k=int(np.argmax(hi-lo));m=(lo[k]+hi[k])/2
    a=hi.copy();b=lo.copy();a[k]=m;b[k]=m
    return k,(lo,a),(b,hi)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--family',type=int,nargs='*');ap.add_argument('--chart',type=int,nargs='*')
    ap.add_argument('--code',nargs='*');ap.add_argument('--jobs',type=int,default=3);ap.add_argument('--limit',type=int)
    ap.add_argument('--reverse',action='store_true');ap.add_argument('--extended',action='store_true');ap.add_argument('--directional',action='store_true')
    a=ap.parse_args();jobs=[]
    for f in sorted(PRE.glob('chart_*.json.gz')):
        with gzip.open(f,'rt') as z:r=json.load(z)
        i,j=r['family'],r['chart']
        if a.family is not None and i not in a.family or a.chart is not None and j not in a.chart:continue
        for v in r['leaves']:
            code=v[0]
            if v[1]!='patch' or a.code is not None and code not in a.code:continue
            if not (MODELS/f'patch_{i}_{j}_{code}.json.gz').exists():jobs.append((i,j,code,*v[2:]))
    if a.reverse:jobs=jobs[::-1]
    if a.limit:jobs=jobs[:a.limit]
    failures=[]
    with ProcessPoolExecutor(a.jobs) as workers:
        futures={workers.submit(patch,*v,a.extended,a.directional):v[:3] for v in jobs}
        for f in as_completed(futures):
            try:print(f.result(),flush=True)
            except Exception as exc:
                failures.append(futures[f]);print('failed',futures[f],repr(exc),flush=True)
    if failures:raise RuntimeError(failures)
