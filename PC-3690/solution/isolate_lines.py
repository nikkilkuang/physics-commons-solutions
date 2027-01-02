"""Interval subdivision on each closed CARAT fixed line, with certified cusp ends."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
import json,math,time

import numpy as np
from flint import arb

from certify import PI,X4,X5
from kernel_table import FILE,sum_derivatives
from line_sums import components,bound_sums
from lines import line,DATA

def pair(x):
    return [np.nextafter(float(x.lower()),-np.inf),np.nextafter(float(x.upper()),np.inf)]


def calculate(comp,tail,lo,hi,table):
    e1=[arb(0),arb(0)]
    e3=[arb(0),arb(0)]
    for co,wt,scale,lams,dual,p in comp:
        factors=np.empty((len(lams),3,2))
        for j,t in enumerate(lams):
            e=arb(t.numerator)/t.denominator
            a,b=(e*arb(lo)).exp(),(e*arb(hi)).exp()
            v=a.union(b)*scale
            for deriv in range(3):
                factors[j,deriv]=pair(v*e**deriv)
        def eval_kind(kind):
            o=sum_derivatives(table,co,wt,factors,kind)
            return [arb(float(o[j])).union(arb(float(o[j+1]))) for j in (0,2)]
        if p==2:
            val=eval_kind(5 if dual else 4)
            for i in (0,1):e3[i]+=val[i]
        else:
            a,b=eval_kind(1),eval_kind(2)
            z=eval_kind(0 if dual else 3)
            for i in (0,1):
                e1[i]+=z[i]
                e3[i]+=(b[i]-a[i]/4) if dual else (a[i]-b[i]/4)
    e3=[z/(X4*X5) for z in e3]
    w=[arb(5).zeta()*(a/X5+PI*b/15) for a,b in zip(e1,e3)]
    return np.array([[pair(x+arb(0,float(t))) for x,t in zip(series,et)] for series,et in zip([e3,w],tail)])


def union_pieces(pieces):
    result=[]
    for a,b in sorted(pieces):
        if result and a<=result[-1][1]:
            result[-1][1]=max(result[-1][1],b)
        else:result.append([a,b])
    return result


def segment(data,info,table,left,right,vc,rc,stop,which):
    c,errors=components(data,info,left,right,vc,rc)
    @lru_cache(None)
    def bounds(l,r):
        return calculate(c,errors,l,r,table)
    stack=[(left,right,which)]
    leaves={j:[] for j in which}
    while stack:
        l,r,targets=stack.pop()
        mid=(l+r)/2
        bb=bounds(l,r)
        pending=[]
        for obj in targets:
            g,h=bb[obj]
            if g[0]<=0<=g[1]:
                # Tighten the derivative by the verified mean-value theorem.
                center=bounds(mid,mid)[obj,0]
                rad=np.nextafter(np.nextafter(max(abs(h))*(r-l),np.inf)/2,np.inf)
                g=[max(g[0],np.nextafter(center[0]-rad,-np.inf)),min(g[1],np.nextafter(center[1]+rad,np.inf))]
            assert g[0]<=g[1] and h[0]<=h[1]
            sign=1 if g[0]>0 else (-1 if g[1]<0 else 0)
            if sign or r-l<=stop:
                leaves[obj].append([l,r,sign,list(map(float,g)),h.tolist()])
            else:
                pending.append(obj)
        if pending:
            stack.extend([(mid,r,pending),(l,mid,pending)])
    return leaves


def partition(l,r,width):
    n=1
    while (r-l)/n>width:n*=2
    return [(l+(r-l)*i/n,l+(r-l)*(i+1)/n) for i in range(n)]


def run(arg):
    index,outdir=arg
    rows=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==1]
    r=rows[index];name=r['id']
    t=time.perf_counter()
    data=line(r);info=bound_sums(data)
    ends=[v['edge'] for v in json.loads((DATA/'line_ends.json').read_text())[name]]
    table=np.load(FILE,mmap_mode='r')
    cover={0:[],1:[]}
    for l,h in partition(*ends,.46):
        leaves=segment(data,info,table,l,h,10,4.5,.025,[0,1])
        for o in [0,1]:cover[o]+=leaves[o]
    # Rebuild only uncertain regions with smaller truncation bounds.
    for o in [0,1]:
        coarse=union_pieces([[l,h] for l,h,sg,_,_ in cover[o] if sg==0])
        cover[o]=[c for c in cover[o] if c[2]]
        for l,rh in coarse:
            for a,b in partition(l,rh,.15):
                new=segment(data,info,table,a,b,16,7.,2**-14,[o])
                cover[o]+=new[o]
    out={'id':name,'ends':ends,'objectives':{}}
    for o,ob in enumerate(['E3','Wilson']):
        cov=sorted(cover[o]);assert cov[0][0]==ends[0] and cov[-1][1]==ends[1]
        assert all(a[1]==b[0] for a,b in zip(cov,cov[1:]))
        roots=[];unresolved=[]
        for l,rh in union_pieces([[c[0],c[1]] for c in cov if c[2]==0]):
            flags=[p for p in cov if p[0]>=l and p[1]<=rh]
            hess=[min(p[4][0] for p in flags),max(p[4][1] for p in flags)]
            sleft=next((p[2] for p in cov if p[1]==l),-1)
            sright=next((p[2] for p in cov if p[0]==rh),1)
            if hess[0]>0 or hess[1]<0:
                if sleft!=sright:
                    assert (hess[0]>0)==(sright>sleft)
                    roots.append(dict(interval=[l,rh],second=hess))
            else:unresolved.append(dict(interval=[l,rh],second=hess,signs=[sleft,sright]))
        out['objectives'][ob]=dict(roots=roots,unresolved=unresolved,cells=cov)
    out['seconds']=time.perf_counter()-t
    path=Path(outdir)/f'line_{index:02d}.json'
    path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    return name,out['seconds'],[(len(v['roots']),len(v['unresolved'])) for v in out['objectives'].values()]


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--start',type=int,default=0)
    ap.add_argument('--count',type=int,default=22)
    ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--outdir',type=Path,default=DATA/'lines')
    args=ap.parse_args()
    args.outdir.mkdir(exist_ok=True,parents=True)
    with ProcessPoolExecutor(args.jobs) as pool:
        for s in pool.map(run,[(i,args.outdir) for i in range(args.start,args.start+args.count)]):
            print(s,flush=True)
