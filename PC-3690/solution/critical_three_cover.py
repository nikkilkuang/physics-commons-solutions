"""Cover all three-dimensional critical loci in directed interpolation and Newton patches."""
import argparse
import gzip
import json
import os
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from pathlib import Path
from time import perf_counter

from flint import arb,ctx
import numpy as np

from binary_model import subdivide
from binary_fast import midrad
from binary_model_cover import cast_bound
from critical_flat_cover import direct_hessian,newton
from critical_three_jets import Fast
from critical_three_models import Space,model
from flat_support import DATA

OUT=DATA/'critical_three'
FLOOR=.875


def write(file,row):
    file.parent.mkdir(parents=True,exist_ok=True)
    tmp=file.with_name(file.name+f'.{os.getpid()}.partial')
    with gzip.open(tmp,'wt') as h:json.dump(row,h,separators=(',',':'),default=int)
    tmp.replace(file)


def read(file):
    with gzip.open(file,'rt') as h:return json.load(h)


@lru_cache(3)
def setup(mode,i,j):
    ctx.prec=128
    return Space(mode,i,j,FLOOR)


def split(lo,hi):
    j=int(np.argmax(hi-lo));m=(lo[j]+hi[j])/2
    l=lo.copy();h=hi.copy();h[j]=m;l[j]=m
    return j,((lo,h),(l,hi))


def key(mode,i,j):
    return f'{mode}_{i:02}_{j:02}'


def prepare(args):
    mode,i,j,span,target=args
    file=target/(key(mode,i,j)+'.json.gz')
    if file.exists():return mode,i,j,'saved'
    sp=setup(mode,i,j)
    rows=[]
    def visit(l,h,path):
        e=sp.geometry(l,h)
        if e:rows.append([path,*e]);return
        if np.max(h-l)<=span:rows.append([path,'patch',l.tolist(),h.tolist()]);return
        _,boxes=split(l,h)
        for bit,(a,b) in enumerate(boxes):visit(a,b,path+str(bit))
    visit(*sp.box,'')
    write(file,dict(mode=mode,i=i,j=j,span=span,floor=FLOOR,name=sp.name,domain=sp.box.tolist(),records=rows))
    return mode,i,j,len(rows),sum(r[1]=='patch' for r in rows)


def locate(g,x,obj,existing=()):
    x=np.asarray(x);width=1/64
    l0=x-width;h0=x+width;trial=g.packet(l0,h0,12,5.25);v=x.copy()
    for _ in range(8):
        if np.any(v<=l0) or np.any(v>=h0):return None
        jet=g.eval(trial,v,v,2)[obj]
        try:step=np.linalg.solve(direct_hessian(jet),jet[:3].mean(axis=1))
        except np.linalg.LinAlgError:return None
        if max(abs(step))<2.e-9:break
        v-=step
    for k,root in enumerate(existing):
        if np.all(v>=root['lo']) and np.all(v<=root['hi']):return k
    # A shallow critical direction magnifies the constant error in the gradient.
    # Build the certificate on the new small box, independently of the coarse
    # packet used to obtain the floating proposal.
    maxrad=1/256
    full=g.packet(v-maxrad,v+maxrad,16,7.)
    for rad in (maxrad,1/512,1/1024,1/2048,1/4096,1/16384,1/65536):
        l=v-rad;h=v+rad
        m=(l+h)/2
        c=g.eval(full,m,m,1)[obj];jet=g.eval(full,l,h,2)[obj]
        im=newton(l,h,c,jet)
        if im is None:continue
        a,b,norm,C=im
        if norm>=1 or np.any(a<=l) or np.any(b>=h):continue
        origin=dict(lo=l.tolist(),hi=h.tolist(),image=[a.tolist(),b.tolist()],norm=norm,C=C)
        # Higher precision is needed only in the small isolating box, once per root.
        fine=g.packet(a,b,14,6.25);history=[]
        for _ in range(6):
            m=(a+b)/2;c=g.eval(fine,m,m,1)[obj];jt=g.eval(fine,a,b,2)[obj]
            im=newton(a,b,c,jt)
            if im is None:break
            sl,sh,k,C=im;l=np.maximum(a,sl);h=np.minimum(b,sh)
            assert np.all(l<=h)
            prev=max(b-a);a,b=l,h
            history.append([a.tolist(),b.tolist(),k])
            if max(b-a)<1.e-7 or max(b-a)>.85*prev:break
        origin.update(refined=[a.tolist(),b.tolist()],history=history)
        return origin
    return None


def cover(args):
    mode,i,j,head,pl,ph,target,n,force,*flags=args
    nested=flags[0] if flags else True
    direct_cutoffs=(14,6.25) if len(flags)<2 or flags[1] else (11,5.)
    file=target/key(mode,i,j)/((head or 'root')+'.json.gz')
    if file.exists() and not force:return mode,i,j,head,'saved'
    start=perf_counter();sp=setup(mode,i,j);g=Fast(sp);pl=np.array(pl);ph=np.array(ph)
    records=[[],[]];roots=[[],[]];models=[]
    def known(o,l,h):
        for ix,r in enumerate(roots[o]):
            if np.all(l>=r['lo']) and np.all(h<=r['hi']):return ix
        return -1
    def put(o,path,kind,*data):records[o].append([path,kind,*data])
    def direct(l,h,path,o,pack=None,depth=0):
        ev=sp.geometry(l,h)
        if ev:put(o,path,'geometry',ev);return
        idx=known(o,l,h)
        if idx>=0:put(o,path,'root',idx);return
        if pack is None:pack=g.packet(l,h,*direct_cutoffs)
        m=(l+h)/2;c=g.eval(pack,m,m,1)[o];jet=g.eval(pack,l,h,2)[o]
        for k in range(3):
            if jet[k,0]>0 or jet[k,1]<0:put(o,path,'jet_sign',k,jet[k].tolist());return
        im=newton(l,h,c,jet)
        if im is not None:
            a,b,_,_=im;sl=np.maximum(a,l);sh=np.minimum(b,h)
            if np.any(sl>sh):put(o,path,'Newton_empty');return
            idx=known(o,sl,sh)
            overlap=any(np.all(sl<=r['hi']) and np.all(sh>=r['lo']) for r in roots[o])
            if idx<0 and np.max(sh-sl)<.009 and (not overlap or not nested):
                z=locate(g,(sl+sh)/2,o,roots[o] if nested else ())
                if isinstance(z,int):idx=z
                elif z is not None:
                    idx=known(o,*map(np.asarray,z['refined']))
                    if idx<0:idx=len(roots[o]);roots[o].append(z)
            if idx>=0 and np.all(sl>=roots[o][idx]['lo']) and np.all(sh<=roots[o][idx]['hi']):
                put(o,path,'Newton_root',idx);return
            if np.max(sh-sl)<.48*np.max(h-l) and depth<24:
                put(o,path,'contract',sl.tolist(),sh.tolist())
                direct(sl,sh,path+'c',o,pack,depth+1);return
        if depth>=24 or len(records[o])>15000:
            put(o,path,'open',l.tolist(),h.tolist());return
        _,children=split(l,h)
        for s,(a,b) in enumerate(children):direct(a,b,path+str(s),o,pack,depth+1)

    def analyze(B,E,l,h,path,active,depth=0,fine=False):
        rest=[]
        for o in active:
            bb=B[:,:,:,o,:];ee=E[o]
            lower=bb.min(axis=(0,1,2));upper=bb.max(axis=(0,1,2))
            signed=np.flatnonzero((lower>ee)|(upper<-ee))
            if len(signed):put(o,path,'model_sign',int(signed[0]));continue
            a,b=cast_bound(bb,ee,l,h);z=sp.geometry(a,b)
            if z:put(o,path,'model_geometry',z);continue
            idx=known(o,a,b)
            if idx>=0:put(o,path,'model_root',idx);continue
            if max(b-a)<(.0009 if fine else .018) or depth>=(8 if fine else 10):
                if nested and not fine and np.max(b-a)>.001 and np.max(b-a)<.068:
                    # Pad to a dyadic grid so every subsequent Bernstein half is exact.
                    scale=2**19;al=np.floor(a*scale)/scale;bh=np.ceil(b*scale)/scale
                    bh=np.maximum(bh,al+1/scale)
                    assert np.all(al<=a) and np.all(bh>=b)
                    t2=perf_counter();small=sp.small(al,bh,14,6.25,9.5,4.5)
                    local,err,details=model(sp,small,al,bh,6)
                    put(o,path,'fine_model',al.tolist(),bh.tolist())
                    models.append(dict(path=path,objective=o,n=6,cutoffs=[14,6.25,9.5,4.5],
                                       rows=[len(z[2]) for z in small[0]],details=details,seconds=perf_counter()-t2))
                    analyze(local,err,al,bh,path+'f',(o,),0,True)
                else:
                    put(o,path,'direct',a.tolist(),b.tolist())
                    direct(a,b,path+'d',o)
                continue
            rest.append(o)
        if rest:
            axis,children=split(l,h)
            assert (arb(l[axis])+arb(h[axis]))/2==arb(children[0][1][axis])
            A,D,er=subdivide(B,axis);er=np.nextafter(E+er,np.inf)
            for bit,(X,(l1,h1)) in enumerate(zip((A,D),children)):
                analyze(X,er,l1,h1,path+str(bit),rest,depth+1,fine)
    # All path coordinates are relative to this saved patch.
    t=perf_counter()
    data=sp.small(pl,ph,11,5.25,6.5,3.)
    rough=[]
    for a,b,w,pos,floor in data[0]:
        m,e=midrad(a,b);rough.append((m,np.abs(m),e,w,pos,floor))
    rough_errors=np.stack([data[1],data[1]],axis=1)
    rough_jet=g.eval((rough,rough_errors),pl,ph,1)
    active=[]
    for o,jt in enumerate(rough_jet):
        ix=np.flatnonzero((jt[:,0]>0)|(jt[:,1]<0))
        if len(ix):put(o,'','coarse_sign',int(ix[0]),jt[ix[0]].tolist())
        else:active.append(o)
    made=perf_counter()-t;t=perf_counter()
    if active:
        B,E,d=model(sp,data,pl,ph,n)
        models.append(dict(n=n,cutoffs=[11,5.25,6.5,3.],rows=[len(z[2]) for z in data[0]],
                           details=d,build=made,seconds=perf_counter()-t))
        analyze(B,E,pl,ph,'',active)
    unresolved=sum(r[1]=='open' for row in records for r in row)
    z=dict(mode=mode,i=i,j=j,head=head,format=4 if nested else 2,direct_cutoffs=direct_cutoffs,floor=FLOOR,box=[pl.tolist(),ph.tolist()],models=models,
           records=records,roots=roots,open=unresolved,seconds=perf_counter()-start)
    write(file,z)
    return mode,i,j,head,[len(v) for v in records],[len(v) for v in roots],unresolved,round(z['seconds'],2)


def jobs(mode,ids):
    M=json.loads((DATA/'critical_binary_maps.json').read_text())
    if mode=='flat':return [(mode,i,0) for i in (ids or range(24))]
    return [(mode,i,j) for i in (ids or range(17)) for j,m in enumerate(M[i]) if m['rep']==j]


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('action',choices=['prepare','run']);a.add_argument('mode',choices=['flat','binary'])
    a.add_argument('ids',nargs='*',type=int);a.add_argument('--charts',nargs='*',type=int)
    a.add_argument('--span',type=float,default=.28);a.add_argument('--n',type=int,default=11)
    a.add_argument('--jobs',type=int,default=2);a.add_argument('--out',type=Path,default=OUT)
    a.add_argument('--limit',type=int,default=0);a.add_argument('--head');a.add_argument('--force',action='store_true')
    a.add_argument('--legacy',action='store_true')
    a.add_argument('--coarse-direct',action='store_true')
    a.add_argument('--reopen',action='store_true')
    p=a.parse_args();tasks=[]
    for m,i,j in jobs(p.mode,p.ids):
        if p.charts and j not in p.charts:continue
        if p.action=='prepare':tasks.append((m,i,j,p.span,p.out));continue
        manifest=read(p.out/(key(m,i,j)+'.json.gz'))
        for head,kind,*coordinates in manifest['records']:
            if kind=='patch' and (p.head is None or head==p.head):
                file=p.out/key(m,i,j)/((head or 'root')+'.json.gz')
                retry=p.force or (p.reopen and file.exists() and read(file)['open']>0)
                if not file.exists() or retry:tasks.append((m,i,j,head,*coordinates,p.out,p.n,retry,not p.legacy,not p.coarse_direct))
    if p.limit:tasks=tasks[:p.limit]
    with ProcessPoolExecutor(p.jobs) as pool:
        fn=prepare if p.action=='prepare' else cover
        for f in as_completed([pool.submit(fn,v) for v in tasks]):print(f.result(),flush=True)
