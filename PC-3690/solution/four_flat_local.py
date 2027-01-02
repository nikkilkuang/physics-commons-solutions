"""Exclude ambient local minima by first variations, second variations, and integral mirrors."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
from time import perf_counter
import numpy as np
from flint import arb

from four_flat_cover import DEN,OUT,chart,read,split,write
from four_flat_jets import PAIRS,feasible_point,jet as direct_jet,mean_value,subset,toward_mirror
from four_flat_fast import jet as fast_jet

KEYS={tuple(p):k for k,p in enumerate(PAIRS)}


def master(c,l,h,vc,rc):
    a=l.copy();b=h.copy();choices=[]
    for pair in c.mirrors:
        i,j=pair
        t=max(abs(h[i]-l[j]),abs(h[j]-l[i]))
        choices.append((t,pair))
    for t,pair in sorted(choices):
        if t>DEN*3/4:break
        u,v=toward_mirror(l,h,*pair);a=np.minimum(a,u);b=np.maximum(b,v)
    return a,b,c.charges(a,b,vc,rc)


def signs(z):
    k=np.flatnonzero((z[0,:,0]>0)|(z[0,:,1]<0))
    if len(k):return ['gradient',int(k[0]),z[0,k[0]].tolist()]
    for r in (1,2):
        k=np.flatnonzero(z[r,:,1]<0)
        if len(k):return ['scale_curvature' if r==1 else 'shear_curvature',int(k[0]),float(z[r,k[0],1])]
    return None


def solve(args):
    i,head,left,right,depth,cap,force,quick,target=args
    c=chart(i);start=perf_counter();where=target/f'flat_{i}'/((head or 'root')+'.json.gz')
    if where.exists() and not force:return i,head,'saved'
    l,h=np.asarray(left,np.int64),np.asarray(right,np.int64)
    vc,rc=12,5.5;ml,mh,data=master(c,l,h,vc,rc)
    packet=subset(data,ml,mh,vc,rc)
    records=[];nodes=0
    jet=fast_jet if quick else direct_jet
    def visit(l,h,path,inherited,bank_bounds):
        nonlocal nodes
        nodes+=1;l,h,why=c.geometry(l,h)
        if why is not None:records.append([path,*why]);return
        if l.sum()>0 or h.sum()<0:records.append([path,'sum']);return
        weak=signs(z:=jet(inherited,l,h))
        if weak:records.append([path,*weak]);return
        pairs=sorted(c.mirrors,key=lambda ij:max(abs(h[ij[0]]-l[ij[1]]),abs(h[ij[1]]-l[ij[0]])))
        for pair in pairs:
            k=KEYS[pair];u,v=toward_mirror(l,h,*pair)
            if np.any(u<bank_bounds[0]) or np.any(v>bank_bounds[1]):continue
            if z[1,k,0]<=0 and z[1,k,1]>=0:continue
            # Every point of every segment connecting a box point to this
            # mirror is bounded by u,v, including its reflected endpoint at the mirror.
            s=(fast_jet(inherited,u,v,k) if quick else direct_jet(inherited,u,v))[1,k]
            if s[0]>0 or s[1]<0:
                records.append([path,'mirror',k,s.tolist()]);return
        point=feasible_point(l,h)
        mean=mean_value(jet(inherited,point,point),z,l,h,point)
        if mean:records.append([path,*mean]);return
        if len(path)>=depth or nodes>=cap:
            records.append([path,'open',l.tolist(),h.tolist()]);return
        (a,b),(x,y)=split(l,h)
        visit(a,b,path+'0',inherited,bank_bounds);visit(x,y,path+'1',inherited,bank_bounds)
    visit(l,h,'',packet,(ml,mh))
    tally=Counter(x[1] for x in records)
    info=dict(i=i,head=head,box=[left,right],master=[ml.tolist(),mh.tolist()],cut=[vc,rc],fast=quick,rows=[len(a[1]) for a in packet[0]],errors=packet[1].tolist(),
              records=records,nodes=nodes,tally=tally,seconds=perf_counter()-start)
    write(where,info);return i,head,nodes,dict(tally),round(info['seconds'],3)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('indices',type=int,nargs='*');p.add_argument('--depth',type=int,default=21)
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--cap',type=int,default=12000)
    p.add_argument('--limit',type=int,default=0);p.add_argument('--force',action='store_true');p.add_argument('--reopen',action='store_true');p.add_argument('--head')
    p.add_argument('--fast',action='store_true');p.add_argument('--out',type=Path,default=OUT)
    a=p.parse_args();work=[]
    for i in a.indices or range(8):
        rows=read(OUT/f'manifest_{i}.json.gz')['rows']
        patches=[(path,*v) for path,k,*v in rows if k=='patch' and (not a.head or path==a.head)]
        for path,l,h in patches:
            f=a.out/f'flat_{i}'/((path or 'root')+'.json.gz')
            retry=a.force or (a.reopen and f.exists() and read(f)['tally'].get('open',0))
            if not f.exists() or retry:work.append((i,path,l,h,a.depth,a.cap,bool(retry),a.fast,a.out))
    if a.limit and len(work)>a.limit:work=[work[j] for j in np.linspace(0,len(work)-1,a.limit,dtype=int)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(solve,t) for t in work]):print(f.result(),flush=True)
