"""Validated isolation and exclusion for the finite two-dimensional rectangles."""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from time import perf_counter
import argparse,json,math
import numpy as np
from flint import arb,arb_mat
from plane_cover import (OUT,NAMES,rows,rectangle,split,size,middle,point,coarse,
                         sign_exclusion,taylor_tighten)
from planespace import models
from plane_sums import Flat,derivative,direct_gradient,whole,bounds

def interval_hess(z):
    a,b,c=[whole(*t) for t in z[2:]]
    return arb_mat([[a,b],[b,c]])

def hull(rects):
    return [min(r[0] for r in rects),max(r[1] for r in rects),
            min(r[2] for r in rects),max(r[3] for r in rects)]

def inside(r,box,strict=False):
    if strict:return box[0]<r[0] and r[1]<box[1] and box[2]<r[2] and r[3]<box[3]
    return box[0]<=r[0] and r[1]<=box[1] and box[2]<=r[2] and r[3]<=box[3]

def intersect(a,b):
    c=[max(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),min(a[3],b[3])]
    return c if c[0]<=c[1] and c[2]<=c[3] else None

def hfloat(z):
    a,b,c=z[2:].mean(axis=1)
    return np.array([[a,b],[b,c]])

def kraw(rect,z,center,full=False):
    x,y=middle(rect)
    h=interval_hess(z)
    try:c=np.linalg.inv(hfloat(z))
    except np.linalg.LinAlgError:return None
    if not np.isfinite(c).all():return None
    C=arb_mat(c.tolist())
    if not abs(C.det())>0:return None
    r=arb_mat([[whole(*rect[:2])-arb(x)],[whole(*rect[2:])-arb(y)]])
    g=arb_mat([[whole(*v)] for v in center[:2]])
    D=arb_mat([[1,0],[0,1]])-C*h
    K=arb_mat([[x],[y]])-C*g+D*r
    image=[*bounds(K[0,0]),*bounds(K[1,0])]
    norm=max(bounds(sum(abs(D[i,j]) for j in range(2)))[1] for i in range(2))
    if full:
        return dict(rectangle=list(rect),center=[x,y],gradient=center[:2].tolist(),hessian=z[2:].tolist(),
                    preconditioner=c.tolist(),image=image,contraction=norm)
    return image,norm

def around(center,r):
    x,y=center
    return (x-r,x+r,y-r,y+r)

def tentative(flat,p,rect,obj):
    xy=np.array(middle(rect))
    for _ in range(8):
        d=derivative(flat.table,p,point(*xy))[obj]
        try:step=np.linalg.solve(hfloat(d),d[:2].mean(axis=1))
        except np.linalg.LinAlgError:return None
        if not np.isfinite(step).all() or np.linalg.norm(step,np.inf)>.12:return None
        xy-=step
        if np.linalg.norm(xy-middle(rect),np.inf)>.12:return None
        if np.linalg.norm(step,np.inf)<2e-9:return xy
    return xy if np.linalg.norm(step,np.inf)<1e-5 else None

def find_isolator(flat,xy,ob):
    seed=around(xy,.003)
    pack=flat.packet(seed,14,6)
    # Recenter on the finer finite sums. Existence is checked below.
    new=tentative(flat,pack,point(*xy),ob)
    if new is None or np.linalg.norm(new-xy,np.inf)>.0005:return None
    for rad in [.0024,.0008,.00025,.00008,.00002]:
        box=around(new,rad)
        if not inside(box,seed):continue
        ctr=derivative(flat.table,pack,point(*middle(box)),1)[ob]
        d=derivative(flat.table,pack,box)[ob]
        k=kraw(box,d,ctr,True)
        if k and k['contraction']<1 and inside(k['image'],box,True):
            return k
    return None

def refine(flat,root,ob):
    box=root['image'];extra=1e-12
    init=[box[0]-extra,box[1]+extra,box[2]-extra,box[3]+extra]
    p=flat.packet(init,18,8)
    history=[]
    for _ in range(8):
        d=derivative(flat.table,p,box)[ob]
        ctr=direct_gradient(p,middle(box))[ob] if size(box)<2e-5 else derivative(flat.table,p,point(*middle(box)),1)[ob]
        k=kraw(box,d,ctr,True)
        if not k:break
        sub=intersect(k['image'],box)
        assert sub is not None
        history.append(k)
        old=size(box);box=sub
        if size(box)<2e-10 or size(box)>.98*old:break
    root.update(refined=box,refinements=history)

def run(index,trace=False):
    start=perf_counter()
    src=json.loads((OUT/f'coarse_{index:02d}.json').read_text())
    f=Flat(models(rows()[index]))
    base=src['box']
    covers=[[],[]];roots=[[],[]];unresolved=[]
    # An existing scalar-gradient or cusp leaf can be replayed in the coarse file.
    buckets=defaultdict(lambda:defaultdict(set))
    for ob,cover in enumerate(src['cover']):
        for code,kind,_ in cover:
            if kind!='?':continue
            parent=code
            while parent and size(rectangle(base,parent[:-1]))<=.15:parent=parent[:-1]
            buckets[parent][code].add(ob)

    def process(rect,code,mask,pack,level):
        active=set(mask)
        def save(o,kind,value):
            covers[o].append([code,kind,value]);active.remove(o)
        for o in list(active):
            for i,rt in enumerate(roots[o]):
                if inside(rect,rt['rectangle']):
                    save(o,'in',i);break
        if not active:return
        d=derivative(f.table,pack,rect)
        for o,ev in sign_exclusion(d,active):save(o,'g',ev)
        if not active:return
        center=derivative(f.table,pack,point(*middle(rect)),1)
        taylor_tighten(d,center,rect)
        for o,ev in sign_exclusion(d,active):save(o,'t',ev)
        if not active:return
        for o in list(active):
            k=kraw(rect,d[o],center[o])
            sub=intersect(k[0],rect) if k else rect
            if sub is None:save(o,'empty',k[0]);continue
            idx=next((i for i,rt in enumerate(roots[o]) if inside(sub,rt['rectangle'])),None)
            if idx is None and (level==0 or size(rect)<.001):
                xy=tentative(f,pack,sub,o)
                if xy is not None and not any(inside(point(*xy),rt['rectangle']) for rt in roots[o]):
                    rt=find_isolator(f,xy,o)
                    if rt is not None:
                        if not any(inside(rt['image'],old['rectangle']) for old in roots[o]):
                            roots[o].append(rt)
                            if trace:print(index,'root',o,rt['center'],rt['contraction'],flush=True)
                idx=next((i for i,rt in enumerate(roots[o]) if inside(sub,rt['rectangle'])),None)
            if idx is not None:
                save(o,'root',[idx,list(sub),None if k is None else k[0]])
        if not active:return
        if level==4:
            # Only the numerically difficult low-gradient cells reach this stage.
            pack=f.packet(rect,16,7)
        if level>=12:
            for o in active:
                unresolved.append([o,code,rect]);covers[o].append([code,'?',None])
            return
        for i,sub in enumerate(split(rect)):
            process(sub,code+str(i),active,pack,level+1)
    for parent,units in buckets.items():
        rects=[rectangle(base,c) for c in units];packet=f.packet(hull(rects),12,5)
        broad=hull(rects)
        d=derivative(f.table,packet,broad)
        g=derivative(f.table,packet,point(*middle(broad)),1)
        taylor_tighten(d,g,broad)
        direct=dict(sign_exclusion(d,{0,1}))
        possible=[kraw(broad,d[o],g[o]) for o in (0,1)]
        for code,rect in zip(units,rects):
            act=set(units[code])
            for o in list(act):
                if o in direct:
                    covers[o].append([code,'parent_g',[broad,direct[o]]]);act.remove(o)
                elif possible[o] and intersect(possible[o][0],rect) is None:
                    covers[o].append([code,'parent_empty',[broad,possible[o][0]]]);act.remove(o)
            if act:process(rect,code,act,packet,0)
    for ob,rs in enumerate(roots):
        for rt in rs:refine(f,rt,ob)
        for i,r in enumerate(rs):
            for s in rs[i+1:]:
                assert intersect(r['refined'],s['refined']) is None
    out=dict(id=src['id'],box=base,cover=covers,roots=roots,unresolved=unresolved,seconds=perf_counter()-start)
    (OUT/f'roots_{index:02d}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    return index,[len(x) for x in roots],len(unresolved),[len(a) for a in covers],out['seconds']

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('indices',nargs='*',type=int)
    ap.add_argument('--jobs',type=int,default=5);ap.add_argument('--trace',action='store_true')
    args=ap.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        jobs=[pool.submit(run,i,args.trace) for i in (args.indices or range(39))]
        for fut in as_completed(jobs):print(fut.result(),flush=True)
