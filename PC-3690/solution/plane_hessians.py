"""Ambient inertia, period representatives, and exact D matches on fixed planes."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction
from time import perf_counter
import numpy as np
import sympy as sp
from flint import arb,fmpz_mat
from ambient import certificate,am
from lines import ball
from plane_cover import rows,OUT,NAMES
from plane_roots import inside,middle,intersect
from plane_sums import Flat,bounds,factors
from planespace import models
from reduce_search import match_d
from optimize import integer_reduce

def surdball(x,d):
    x=sp.expand(x)
    if not d:return ball(x)
    a=x.coeff(sp.sqrt(d),0);b=x.coeff(sp.sqrt(d))
    assert x==a+b*sp.sqrt(d)
    return ball(a)+arb(d).sqrt()*ball(b)

def match(h,model,root):
    ranks,d,raw,_,_=model
    mid=np.array([[float(h[i,j].mid()) for j in range(5)] for i in range(5)])
    for dual in [False,True]:
        u,dist=match_d(mid,dual)
        if u is None:continue
        assert abs(fmpz_mat(u.tolist()).det())==1
        basis=sp.eye(5)
        for j in range(4):basis[j+1,j]=-1
        basis[:,4]=sp.Matrix([0,0,0,1,1])
        g=basis.T*basis;it=sp.Matrix(u).inv()
        target=it.T*(g.inv() if dual else g)*it
        ms=[a+sp.sqrt(d)*b for a,b in raw[0]];c=sum(ms,sp.zeros(5))
        aa=[sp.simplify(sp.trace(c.inv()*m*c.inv()*target)/r) for m,r in zip(ms,ranks)]
        assert (sum((m*v for m,v in zip(ms,aa)),sp.zeros(5))-target).applyfunc(sp.simplify)==sp.zeros(5)
        logs=[surdball(a,d).log() for a in aa]
        x=(logs[1]+logs[2]-2*logs[0])/4 if d else (logs[0]-logs[2])/2
        y=(logs[1]-logs[2])/2
        interval=[*bounds(x),*bounds(y)]
        assert inside(interval,root['rectangle'])
        return dict(dual=dual,basis=u.tolist(),coefficients=list(map(str,aa)),parameter=interval)
    return None

def period_ids(model,roots):
    if not model[-1]:return list(range(len(roots)))
    a,b,_=model[-1]
    period=2*((a+b*arb(model[1]).sqrt())/2).log()
    seen=[]
    for j,r in enumerate(roots):
        x0,x1,y0,y1=r['refined'];yy=arb(y0).union(arb(y1))
        if any(inside([x0,x1,*bounds(yy+k*period)],roots[i]['rectangle']) for i in seen for k in (-1,1)):continue
        seen.append(j)
    return seen

def reduced_ball(model,flat,box):
    from flint import arb_mat
    mid=flat.metric([v for a in middle(box) for v in (a,a)])
    h=np.array([[float(mid[i,j].mid()) for j in range(5)] for i in range(5)])
    u=sp.Matrix(integer_reduce(h)[1])
    assert abs(u.det())==1
    s=flat.data[0][0]
    return sum(((am(u.T*a*u)+arb(model[1]).sqrt()*am(u.T*b*u))*w*s
                for (a,b),w in zip(model[2][0],factors(model[3],box))),arb_mat(5,5))

def run(index,ambiguous_only=False):
    start=perf_counter()
    src=json.loads((OUT/f'roots_{index:02d}.json').read_text())
    m=models(rows()[index]);f=Flat(m)
    out=[];reps=[]
    existing={}
    if ambiguous_only:
        saved=json.loads((OUT/f'hess_{index:02d}.json').read_text())
        existing={(s['ob'],s['root']):s for s in saved['certificates']
                  if s['negative_interval'][0]==s['negative_interval'][1]}
    for ob,roots in enumerate(src['roots']):
        ids=period_ids(m,roots);reps.append(ids)
        for j in ids:
            if (ob,j) in existing:
                out.append(existing[ob,j]);continue
            r=roots[j];h=reduced_ball(m,f,r['refined'])
            v,a=13,5.5
            s=certificate(h,NAMES[ob],v,a,binned=True)
            l,u=s['negative_interval']
            if l!=u:
                from plane_roots import refine
                refine(f,r,ob)
                h=reduced_ball(m,f,r['refined'])
                for v,a in [(13,5.5),(15,6.5),(17,7.5)]:
                    s=certificate(h,NAMES[ob],v,a,binned=True)
                    l,u=s['negative_interval']
                    if l==u:break
            mt=match(f.metric(r['refined']),m,r) if l==0 else None
            out.append(dict(ob=ob,root=j,vc=v,rc=a,match=mt,refined=r['refined'],refinements=r['refinements'],**s))
    (OUT/f'hess_{index:02d}.json').write_text(json.dumps(dict(id=src['id'],period_representatives=reps,certificates=out),separators=(',',':'))+'\n')
    return index,[(s['ob'],s['root'],s['negative_interval']) for s in out],perf_counter()-start

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('indices',nargs='*',type=int);ap.add_argument('--jobs',type=int,default=5)
    ap.add_argument('--ambiguous',action='store_true')
    args=ap.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        jobs=[pool.submit(run,i,args.ambiguous) for i in (args.indices or range(39))]
        for fut in as_completed(jobs):print(fut.result(),flush=True)
