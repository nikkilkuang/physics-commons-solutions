"""Cover the compact local-minimum candidates of the eight remaining four-dimensional families."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
from pathlib import Path
from time import perf_counter

from flint import arb,ctx
import numpy as np

from critical_three_cover import read,write
from flat_support import DATA
from hermitian_local_jets import PAIRS,iv
from hermitian_local_space import model

OUT=DATA/'hermitian_local'


def name(i,j):return f'chart_{i:02d}_{j:02d}'


def prepare(arg):
    i,j,span,force=arg;ctx.prec=144;c=model(i,j)
    path=OUT/(name(i,j)+'.json.gz')
    if path.exists() and not force:return i,j,'saved'
    start=perf_counter();rows=[]
    def visit(p,l,h):
        if np.any(l>h):rows.append([p,'empty']);return
        geo=c.geometry(l,h)
        if geo:rows.append([p,*geo]);return
        if max(h-l)<=span:
            rows.append([p,'patch',l.tolist(),h.tolist()]);return
        for bit,(a,b) in enumerate(c.split(l,h)):visit(p+str(bit),a,b)
    visit('',*c.box);tally=dict(Counter(z[1] for z in rows))
    rec=dict(i=i,j=j,name=c.name,span=span,domain=c.box.tolist(),mirrors=c.mirrors,
             shear_cuts=c.shear_cuts,tally=tally,rows=rows,seconds=perf_counter()-start)
    write(path,rec);return i,j,tally,len(c.mir),round(rec['seconds'],2)


def hessian(jet):
    H=[[None]*4 for _ in range(4)]
    for (i,j),(l,h) in zip(PAIRS,jet[4:]):H[i][j]=H[j][i]=iv(l,h)
    return H


def normal_sign(H,V,offset):
    out=[[sum(int(x)*int(y)*H[offset+i][offset+j] for i,x in enumerate(v) for j,y in enumerate(w))
          for v in V] for w in V]
    a=out[0][0]
    if not (a>0 or a<0):return False
    return len(V)==1 or out[1][1]*a-out[0][1]**2>0


def mean_or_negative(H,center,l,h,mid):
    m=np.array([[float(y.mid()) for y in v] for v in H])
    eig,V=np.linalg.eigh(m)
    if eig[0]<0:
        w=[arb(x) for x in V[:,0]]
        if sum(x*y*H[i][j] for i,x in enumerate(w) for j,y in enumerate(w))<0:
            return ['saddle',V[:,0].tolist()]
    delta=[iv(a,b)-float(t) for a,b,t in zip(l,h,mid)]
    for i,(a,b) in enumerate(center):
        g=iv(a,b)+sum(z*v for z,v in zip(H[i],delta))
        if g>0 or g<0:return ['mean',i]
    return None


def cover(arg):
    i,j,head,l,h,vc,rc,depth,cap,force=arg
    ctx.prec=144;c=model(i,j);path=OUT/name(i,j)/((head or 'root')+'.json.gz')
    if path.exists() and not force:return i,j,head,'saved'
    start=perf_counter();rows=[];packets=0;nodes=0;l=np.asarray(l);h=np.asarray(h)
    def visit(p,a,b,bank=None,domain=None):
        nonlocal packets,nodes
        nodes+=1
        geo=c.geometry(a,b)
        if geo:rows.append([p,*geo]);return
        mid=(a+b)*.5
        if bank is None or max(b-a)<.42*max(domain[1]-domain[0]):
            # Pad a little beyond the patch when possible so that the
            # segment to a neighboring symmetry plane can use the same packet.
            pad=.08*(b-a);bl=a-pad;bh=b+pad
            try:
                bank=c.region_packet(bl,bh,vc,rc)
            except AssertionError as error:
                if not error.args or not isinstance(error.args[0],tuple) or len(error.args[0])!=2:raise
                if len(p)>=depth or nodes>=cap:rows.append([p,'open',a.tolist(),b.tolist()]);return
                for bit,(nl,nh) in enumerate(c.split(a,b)):visit(p+str(bit),nl,nh)
                return
            domain=(bl,bh);packets+=1
        jet=c.jet(bank,a,b,2);g=jet[:4]
        ids=np.flatnonzero((g[:,0]>0)|(g[:,1]<0))
        if len(ids):rows.append([p,'gradient',int(ids[0])]);return
        H=hessian(jet)
        for z,(_,_,V) in enumerate(c.mir):
            if not normal_sign(H,V,c.n):continue
            ml,mh,_=c.mirror_hull(a,b,z)
            if np.any(ml<domain[0]) or np.any(mh>domain[1]):continue
            if normal_sign(hessian(c.jet(bank,ml,mh,2)),V,c.n):
                rows.append([p,'mirror',z]);return
        out=mean_or_negative(H,c.jet(bank,mid,mid,1),a,b,mid)
        if out:rows.append([p,*out]);return
        if len(p)>=depth or nodes>=cap:
            rows.append([p,'open',a.tolist(),b.tolist()]);return
        for bit,(nl,nh) in enumerate(c.split(a,b)):visit(p+str(bit),nl,nh,bank,domain)
    visit('',l,h);tally=dict(Counter(x[1] for x in rows))
    z=dict(i=i,j=j,head=head,box=[l.tolist(),h.tolist()],vc=vc,rc=rc,depth=depth,cap=cap,
           nodes=nodes,packets=packets,tally=tally,rows=rows,seconds=perf_counter()-start)
    write(path,z);return i,j,head,nodes,tally,round(z['seconds'],2)


def charts(families):
    maps=json.loads((DATA/'four_isometries.json').read_text())
    return [(i,j) for i in families or range(8) for j in sorted({r['representative'] for r in maps[i]})]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','cover']);p.add_argument('families',type=int,nargs='*')
    p.add_argument('--span',type=float,default=.33);p.add_argument('--jobs',type=int,default=1);p.add_argument('--force',action='store_true')
    p.add_argument('--charts',nargs='+',type=int);p.add_argument('--limit',type=int);p.add_argument('--head');p.add_argument('--cap',type=int,default=2048)
    p.add_argument('--depth',type=int,default=20);p.add_argument('--vector',type=float,default=9.5);p.add_argument('--area',type=float,default=4.5)
    a=p.parse_args();refs=[(i,j) for i,j in charts(a.families) if not a.charts or j in a.charts]
    jobs=[(i,j,a.span,a.force) for i,j in refs];fn=prepare
    if a.action=='cover':
        jobs=[];fn=cover
        for i,j in refs:
            f=OUT/(name(i,j)+'.json.gz')
            if not f.exists():continue
            tasks=[(i,j,p,l,h,a.vector,a.area,a.depth,a.cap,a.force)
                   for p,k,*rest in read(f)['rows'] if k=='patch' and (not a.head or a.head==p)
                   for l,h in [rest] if a.force or not (OUT/name(i,j)/((p or 'root')+'.json.gz')).exists()]
            if a.limit and len(tasks)>a.limit:tasks=[tasks[k] for k in np.linspace(0,len(tasks)-1,a.limit,dtype=int)]
            jobs.extend(tasks)
    with ProcessPoolExecutor(a.jobs) as ex:
        for ft in as_completed([ex.submit(fn,t) for t in jobs]):print(ft.result(),flush=True)
