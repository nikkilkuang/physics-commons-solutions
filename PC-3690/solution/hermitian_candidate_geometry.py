"""All-height length, area and reference-ball tests on the certified four-locus patches."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from itertools import product
from hashlib import sha256
from pathlib import Path
from time import perf_counter
import json

import numpy as np
import sympy as sp
from flint import arb, ctx

from ambient import bounds
from check_four import check_centers
from check_hermitian_local import saved
from critical_three_cover import read,write
from hermitian_local_cover import charts,name,OUT
from hermitian_local_space import model
from hermitian_packets import sparse_packet

DEST=OUT/'candidate'
SYSTOLE=73/64
LENGTH_CAP=14523/10000
AREA_SQUARED=(17/16)**2
AREA_CAP=(21/16)**2
VC=2.0
RC=1.625


@lru_cache(16)
def initial(i,j):
    c=model(i,j)
    marks=check_centers(c,c.marks)
    values=[(z,x,5/8 if r['dual'] else 19/32) for (z,x),r in zip(marks,c.marks)]
    return c,values


def paired_trace(c,marks,l,h):
    if not marks:return None
    logs=[arb(a).union(arb(b)) for a,b in zip(l[:c.n],h[:c.n])]
    logs.append(-sum(int(r)*w for r,w in zip(c.ranks,logs)))
    for k,(w,shift,r) in enumerate(marks):
        tr=sum(int(n)*2*((v-t).cosh()-1) for n,v,t in zip(c.ranks,logs,w))
        if tr.lower()>r*r:continue
        upper=arb(0)
        for corner in product(*zip(l[c.n:],h[c.n:])):
            v=[arb(z)-s for z,s in zip(corner,shift)]
            q=sum(t*t for t in v)-(v[0]*v[1] if c.omega else arb(0))
            upper=max(upper,q.upper())
        tr+=int(c.r)*upper*((logs[0]-w[1]).exp()+(w[0]-logs[1]).exp())
        if tr<r*r:return ['trace_D',k,bounds(tr)[1]]
    return None


def packet(c,l,h):
    mats,_=c.lower_metrics(l,h)
    slots=sparse_packet(c,mats,VC,RC)
    return [(lab,np.abs(lab),bounds(scale),counts,None) for lab,counts,_,_,scale,_ in slots]


class Cell:
    def __init__(self,c,rows,marks):
        self.c=c;self.rows=rows;self.marks=marks
    def test(self,l,h):
        d=paired_trace(self.c,self.marks,l,h)
        if d:return d
        mins=[]
        for s,src in enumerate(self.rows):
            a,b=self.c.enclose(src,self.c.factors(s,l,h,0))
            cut=SYSTOLE if s<2 else AREA_SQUARED
            hi=b[:,0];idx=int(np.argmin(hi))
            if hi[idx]<=cut:return ['short_candidate',s,idx,float(hi[idx])]
            m=min(float(a[:,0].min()),VC if s<2 else RC*RC);mins.append(m)
            # Use exact comparison with a rational decimal or a dyadic endpoint.
            if s<2 and m>=LENGTH_CAP+1.e-12:return ['long_candidate',s,m]
        if min(mins[2:])>=AREA_CAP:return ['both_areas',mins[2:]]
        if min(mins[:2])>0 and mins[0]*mins[1]>=1.99+1.e-12:return ['product',mins[:2]]
        return None


def scan(job):
    i,j,depth,limit=job
    ctx.prec=144;t0=perf_counter();c,marks=initial(i,j);target=DEST/f'depth_{depth}'
    mfile=OUT/(name(i,j)+'.json.gz');man=read(mfile)
    patches=[(key,np.array(l),np.array(h)) for key,k,*s in man['rows'] if k=='patch' for l,h in [s]]
    if limit and len(patches)>limit:
        patches=[patches[k] for k in np.linspace(0,len(patches)-1,limit,dtype=int)]
    entries=[];tally=Counter();pending=0;done=0
    for key,l0,h0 in patches:
        rec=[];p=packet(c,l0,h0);g=Cell(c,p,marks)
        def visit(path,l,h):
            d=g.test(l,h)
            if d:
                rec.append([path,*d]);return
            if len(path)==depth:
                rec.append([path,'remain']);return
            for bit,(a,b) in enumerate(c.split(l,h)):visit(path+str(bit),a,b)
        visit('',l0,h0)
        nr=sum(q[1]=='remain' for q in rec);pending+=nr
        tally.update(q[1] for q in rec);done+=int(not nr)
        entries.append([key,rec])
    result=dict(family=i,chart=j,source=sha256(mfile.read_bytes()).hexdigest(),limit=limit,
                depth=depth,patches=len(entries),closed_patches=done,pending=pending,tally=dict(tally),
                seconds=perf_counter()-t0,entries=entries)
    tag=name(i,j)+(f'_pilot{limit}' if limit else '')+'.json.gz'
    write(target/tag,result)
    return {k:v for k,v in result.items() if k not in ('source','entries')}


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('families',type=int,nargs='+')
    ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--depth',type=int,default=2)
    ap.add_argument('--limit',type=int,default=0);a=ap.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        futures=[pool.submit(scan,(i,j,a.depth,a.limit)) for i,j in charts(a.families)]
        for f in as_completed(futures):print(f.result(),flush=True)
