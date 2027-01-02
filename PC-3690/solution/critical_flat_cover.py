"""Critical-point exclusion and root isolation on three-dimensional rational fixed flats."""
import argparse,gzip,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import combinations
from collections import Counter
from pathlib import Path
from time import perf_counter

from flint import arb,arb_mat,ctx
import numpy as np

from ambient import bounds
from cover_flat_minima import splitbox,signed
from flat_derivatives import Derivatives,interval,ranges
from flat_gradient_screen import fast_gradient,scalar_bounds
from flat_support import DATA,STABLE,Flat,outside_poly
from lines import ball

def allrows():
    ids={r['id'] for r in json.loads((DATA/'higher_flats.json').read_text()) if r['dim']==3}
    return [z for z in json.loads((DATA/'strata_catalogue.json').read_text()) if z['id'] in ids]

def domain(f,floor):
    s=arb(floor)
    l=[bounds((s/(ball(q)*f.raw[0][1])).log())[0] for q in f.pure[0]]
    h=[bounds((ball(q)*f.raw[1][1]/s).log())[1] for q in f.pure[1]]
    box=np.array([np.floor(np.array(l[:-1])*32)/32,np.ceil(np.array(h[:-1])*32)/32])
    rows=[];rhs=[]
    for side in (0,1):
        for n in range(1,4):
            for I in combinations(range(4),n):
                r=sum(f.ranks[j] for j in I)
                z=s if r in (1,4) else 3*s*s/4
                vec,b=f.poly[len(rows)];rows.append(vec)
                rhs.append(bounds(arb(b)+z.log()-2*STABLE.log())[0])
    return box,l[-1],h[-1],np.array(rows),np.array(rhs)

def newton(lo,hi,center,jet):
    mid=(lo+hi)/2
    dg=arb_mat([[interval(*v)] for v in center[:3]])
    hh=arb_mat(3,3);i=3
    for a in range(3):
        for b in range(a,3):hh[a,b]=hh[b,a]=interval(*jet[i]);i+=1
    v=arb_mat([[interval(x,y)-arb(z)] for x,y,z in zip(lo,hi,mid)])
    try:cc=np.linalg.inv(np.array([[float(hh[i,j].mid()) for j in range(3)] for i in range(3)]))
    except np.linalg.LinAlgError:return None
    if not np.isfinite(cc).all():return None
    C=arb_mat(cc.tolist())
    if not abs(C.det())>0:return None
    D=arb_mat(np.eye(3,dtype=int).tolist())-C*hh
    K=arb_mat(mid[:,None].tolist())-C*dg+D*v
    z=np.array([bounds(K[i,0]) for i in range(3)])
    norm=max(bounds(sum(abs(D[i,j]) for j in range(3)))[1] for i in range(3))
    return z[:,0],z[:,1],norm,cc.tolist()

def direct_hessian(z):
    ids=np.array([[3,4,5],[4,6,7],[5,7,8]])
    return z[ids].mean(axis=2)

def isolate(g,center,obj):
    width=.0078125
    trial=g.packet(center-width,center+width,15,6.5)
    x=center.copy()
    for _ in range(7):
        if max(abs(x-center))>width*.9:return None
        a=g.eval(trial,x,x,2)[obj]
        try:d=np.linalg.solve(direct_hessian(a),a[:3].mean(axis=1))
        except np.linalg.LinAlgError:return None
        if max(abs(d))<1e-10:break
        x-=d
    if max(abs(x-center))>width*.9:return None
    for rad in (.0009765625,.000244140625,.00006103515625):
        qlo=x-rad;qhi=x+rad
        if np.any(qlo<center-width) or np.any(qhi>center+width):continue
        c=g.eval(trial,x,x,1)[obj];jet=g.eval(trial,qlo,qhi,2)[obj]
        # The dyadic midpoint used by newton can differ by a rounding unit for large centers.
        mid=(qlo+qhi)/2
        if not np.array_equal(x,mid):c=g.eval(trial,mid,mid,1)[obj]
        im=newton(qlo,qhi,c,jet)
        if im is None:continue
        l,h,norm,C=im
        if norm>=1 or not np.all(l>qlo) or not np.all(h<qhi):continue
        origin=dict(lo=qlo.tolist(),hi=qhi.tolist(),image=[l.tolist(),h.tolist()],norm=norm,C=C)
        # Retain a fine Gram enclosure for the ambient Hessian calculation.
        pack=g.packet(l-1.e-10,h+1.e-10,18,8)
        history=[]
        for _ in range(5):
            m=(l+h)/2;c=g.eval(pack,m,m,1)[obj];jet=g.eval(pack,l,h,2)[obj]
            im=newton(l,h,c,jet)
            if im is None:break
            a,b,norm,C=im;nl=np.maximum(l,a);nh=np.minimum(h,b)
            assert np.all(nl<=nh)
            history.append([nl.tolist(),nh.tolist(),norm])
            before=max(h-l);l,h=nl,nh
            if max(h-l)<3.e-9 or max(h-l)>.9*before:break
        origin.update(refined=[l.tolist(),h.tolist()],history=history)
        return origin
    return None

def run(index,floor,maxnodes,depth,out,prefix):
    f=Flat(allrows()[index]);g=Derivatives(f);tab=scalar_bounds(g)
    root,l,h,mat,req=domain(f,floor);ctx.prec=128
    pl,ph=root
    for bit in prefix:pl,ph=splitbox(f,pl,ph)[int(bit)]
    timer=perf_counter();roots=[[],[]];trees=[[],[]];n=0;packets=0
    def contained(o,a,b):
        for i,z in enumerate(roots[o]):
            if np.all(a>=z['lo']) and np.all(b<=z['hi']):return i
        return -1
    def visit(lo,hi,path,reqs,packet=None):
        nonlocal n,packets
        n+=1;alive=set(reqs)
        def put(o,k,*v):trees[o].append([path,k,*v]);alive.discard(o)
        w=max(hi-lo);a,b=ranges(f,lo,hi)[-1]
        if b<l or a>h:
            for o in list(alive):put(o,'pure')
            return
        ind=outside_poly(mat,req,lo,hi)
        if ind>=0:
            for o in list(alive):put(o,'volume',int(ind))
            return
        for o in list(alive):
            j=contained(o,lo,hi)
            if j>=0:put(o,'root',j)
        if not alive:return
        if packet is None and w<=.69:
            packet=g.packet(lo,hi,8,3.75);packets+=1
        if packet is not None:
            val=fast_gradient(g,tab,packet,lo,hi)
            for o in list(alive):
                for k,(a,b) in enumerate(val[o]):
                    if a>0 or b<0:
                        put(o,'gradient',k,float(a),float(b));break
            if not alive:return
        if w<=.032:
            # Re-enumerate the small box for a sharper tail and interval Jacobian.
            more=g.packet(lo,hi,12,5);packets+=1
            jet=g.eval(more,lo,hi,2);m=(lo+hi)/2;cen=g.eval(more,m,m,1)
            for o in list(alive):
                z=signed(jet[o])
                if z:put(o,'fine',*z);continue
                image=newton(lo,hi,cen[o],jet[o])
                if image is None:continue
                a,b,_,_=image;sl=np.maximum(lo,a);sh=np.minimum(hi,b)
                if np.any(sl>sh):put(o,'empty');continue
                j=contained(o,sl,sh)
                if j>=0:put(o,'Newton_root',j);continue
                if max(sh-sl)<.006:
                    r=isolate(g,(sl+sh)/2,o)
                    if r:
                        idx=contained(o,*map(np.array,r['refined']))
                        if idx<0:idx=len(roots[o]);roots[o].append(r)
                        if np.all(sl>=roots[o][idx]['lo']) and np.all(sh<=roots[o][idx]['hi']):
                            put(o,'Newton_root',idx)
            if not alive:return
        if n>=maxnodes or len(path)>=depth:
            for o in list(alive):put(o,'open',lo.tolist(),hi.tolist())
            return
        for d,(a,b) in enumerate(splitbox(f,lo,hi)):visit(a,b,path+str(d),alive,packet)
    visit(pl,ph,prefix,{0,1})
    result=dict(index=index,id=f.id,floor=floor,domain=root.tolist(),prefix=prefix,leaves=trees,roots=roots,nodes=n,
                packets=packets,seconds=perf_counter()-timer)
    out.mkdir(exist_ok=True,parents=True)
    with gzip.open(out/f'flat_{index:02d}_{prefix or "all"}.json.gz','wt') as z:json.dump(result,z,separators=(',',':'))
    return index,prefix,n,[dict(Counter(r[1] for r in t)) for t in trees],list(map(len,roots)),packets,round(result['seconds'],2)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('indices',nargs='+',type=int);p.add_argument('--prefix',default='')
    p.add_argument('--floor',type=float,default=.75);p.add_argument('--nodes',type=int,default=160000);p.add_argument('--depth',type=int,default=60)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(run,i,a.floor,a.nodes,a.depth,a.out,a.prefix) for i in a.indices]):print(f.result(),flush=True)
