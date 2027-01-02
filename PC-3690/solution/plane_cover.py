"""Cover a fixed two-dimensional CARAT flat by derivative exclusions and root boxes."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
from time import perf_counter
import numpy as np
from flint import arb
from planespace import DATA,models,all_ends,r_vertices
from plane_sums import Flat,derivative,whole,bounds

OUT=DATA/'planes'
NAMES=['E3','Wilson']

def rows():
    return [r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==2]

def middle(rect):
    l,r,b,t=rect
    return (l+r)/2,(b+t)/2

def point(x,y):return (x,x,y,y)

def split(rect):
    l,r,b,t=rect
    x,y=middle(rect)
    return [(l,x,b,y),(x,r,b,y),(l,x,y,t),(x,r,y,t)]

def size(rect):return max(rect[1]-rect[0],rect[3]-rect[2])

def sign_exclusion(d,mask):
    done=[]
    for ob in mask:
        g=d[ob,:2]
        s=next((i for i in range(2) if g[i,0]>0 or g[i,1]<0),None)
        if s is not None:done.append((ob,[s,*map(float,g[s])]))
    return done

def taylor_tighten(z,center,rect):
    x,y=middle(rect)
    xx=whole(*rect[:2])-arb(x);yy=whole(*rect[2:])-arb(y)
    for ob in range(2):
        for i,(j,k) in enumerate([(2,3),(3,4)]):
            d=whole(*center[ob,i])+whole(*z[ob,j])*xx+whole(*z[ob,k])*yy
            l,r=bounds(d)
            z[ob,i,0]=max(z[ob,i,0],l);z[ob,i,1]=min(z[ob,i,1],r)
            assert z[ob,i,0]<=z[ob,i,1]

def cusp(ends,lam,rect,mask):
    vs=r_vertices(lam,rect)
    # Strongest physical gaps usually agree with the center's ordering.
    order=sorted(ends,key=lambda key:-float(ends[key].geometry(vs)[0].mid()))
    hits={}
    for key in order:
        w=ends[key].test(vs)
        for o in mask:
            if o not in hits and w[o]>0:hits[o]=[list(key),float(w[o])]
        if len(hits)==len(mask):break
    return hits

def coarse(index,trace=False):
    t0=perf_counter();row=rows()[index]
    model=models(row);flat=Flat(model);ends=all_ends(model)
    box=json.loads((DATA/'plane_domains.json').read_text())[row['id']]['box']
    cover=[[],[]];packets=0
    def add(code,o,kind,evidence):
        cover[o].append((code,kind,evidence))
    def finite(rect,code,active,pack):
        z=derivative(flat.table,pack,rect,1)
        for o,ev in sign_exclusion(z,active):
            add(code,o,'g',ev);active=active-{o}
        if not active:return
        if size(rect)<=.024:
            for o in active:add(code,o,'?',None)
            return
        for i,sub in enumerate(split(rect)):
            finite(sub,code+str(i),active,pack)

    def visit(rect,code,active):
        nonlocal packets
        # Cusp tests can dispose of roots for the two objectives independently.
        if size(rect)>.18:
            for o,ev in cusp(ends,model[3],rect,active).items():
                add(code,o,'c',ev);active=active-{o}
        if not active:return
        if size(rect)>.49:
            for i,sub in enumerate(split(rect)):
                visit(sub,code+str(i),active)
            return
        if trace:print(index,'packet',packets,rect,perf_counter()-t0,flush=True)
        pack=flat.packet(rect,8,3.5);packets+=1
        finite(rect,code,active,pack)

    visit(tuple(box),'',{0,1})
    out=dict(id=row['id'],box=box,cover=cover,packets=packets,seconds=perf_counter()-t0)
    OUT.mkdir(exist_ok=True)
    (OUT/f'coarse_{index:02d}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    return index,packets,[len(c) for c in cover],[sum(v[1]=='?' for v in c) for c in cover],out['seconds']

def rectangle(box,code):
    for c in code:box=split(box)[int(c)]
    return box

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--start',type=int,default=0);ap.add_argument('--count',type=int,default=39)
    ap.add_argument('--jobs',type=int,default=8);ap.add_argument('--trace',action='store_true')
    args=ap.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        jobs={pool.submit(coarse,i,args.trace):i for i in range(args.start,args.start+args.count)}
        for fut in as_completed(jobs):
            print(fut.result(),flush=True)
