"""Certified compact four-gap coverage using radial Fourier comparisons."""
import argparse,gzip,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from time import perf_counter
from pathlib import Path
import numpy as np
from flint import arb,ctx

from ambient import bounds
from certify import CFP,XI2DER,PI,X2,X4,X5
from compact_stationary import LOG_D2
from cover_frequency import branch,domain,faces,systoles,TH
from diagonal_packets import upper
from flat_support import DATA
from frequency_faces import mode_sum
from uniform_faces import average,extreme,lin

SCALES=[F(11,16),F(9,16),F(13,16),F(7,16),F(15,16)]
FOL=DATA/'frequency_cover'/'0.09375'
ARC=lambda x:arb(x.numerator)/x.denominator

def pivot_bounds(box):
    return [(extreme(v,box,False),extreme(v,box,True)) for v in LOG_D2]

def diagonal_test(k,box,scale,vc=8,rc=4):
    f=faces()[k-1].f
    t=ARC(scale)
    ratio=lin((1,average(tuple(range(k,5)))),(-1,average(tuple(range(k)))))
    loghi=extreme(ratio,box,True)
    logs=[arb(k)/(5*X5),arb([3,6,4,2][k-1])*X2/(5*X5*X4)]
    l=5-k
    const=[arb(0) if l==1 else (-arb(1)/l-CFP)/X5,
           [X2/X5*(-arb(1)/4-CFP)/X4,arb(0),X2/(X5*X4)*(-arb(1)/3-CFP),
            (-X2*(arb(1)/4+CFP)-XI2DER-arb(2)/3)/(X5*X4)][k-1]]
    deriv=[];lower=[];C=[]
    for o,p in enumerate((1,3)):
        es=[j*(5-k-p+j) for j in range(max(0,p-5+k),min(k,p)+1) if j*(5-k-p+j)>0]
        c=const[o]-logs[o]*(loghi+t.log());d=-logs[o]
        for (co,lin0),(un,lin1),e in zip(f.target[o],f.uniform[o],es,strict=True):
            num=max((co*extreme(lin0[0],box,False).exp()).lower(),(un*extreme(lin1,box,False).exp()).lower())
            d+=num;c+=num*t**e/e
        deriv.append(d);lower.append(c)
        maxe=0 if o==0 or k in (1,4) else k-1
        a=1-t*t
        C.append(2*t**(-maxe)*(-1-a*maxe/2).exp()/a)
    pp=pivot_bounds(box)
    here=[]
    for i,(a,b) in enumerate(pp):
        delta=arb(-2*(5-k) if i<k else 2*k)/5*t.log()
        here.append(((a+delta).exp(),(b+delta).exp()))
    en=upper(here,vc,rc)
    return [bounds(d-e*max((u-c).upper(),arb(0)))[0] for d,e,u,c in zip(deriv,C,en,lower)]

def old_test(k,ch,box):
    f=faces()[k-1].f
    lt,vm,pm=f.quantities(box)
    row,j=divmod(ch,6);rad=f.frequencies(box)[row]
    theta=arb(TH[j])
    alpha=max(abs(arb(2*k*p)/5-2*i).upper() for p in range(1,5) for i in range(max(0,p-5+k),min(k,p)+1))
    loss=3*alpha*(1+theta**2)/(1-theta**2)**4*mode_sum(rad,theta)
    return [bounds(lt[0]-(arb(k)/5+loss*vm)/X5)[0],
            bounds(lt[1]-(arb([3,6,4,2][k-1])*X2/5+loss*(5*vm/4+pm))/(X4*X5))[0]]

def objectives(z):
    w=arb(5).zeta()*(arb(z[0])+PI*arb(z[1])/15)
    return [*z,bounds(w)[0]]

def produce(pref,threshold,depth,folder,cap,only=None):
    ctx.prec=112
    with gzip.open(FOL/f'{pref}.json.gz','rt') as f:r=json.load(f)
    coarse=[c for c,i,*other in r['complete'] if i==-1 and (only is None or only==c)]
    out=[];roots=[];t0=perf_counter();n=0;calls=[0,0,0];lim=arb(threshold)
    def visit(lo,hi,path,mask):
        nonlocal n
        n+=1;box=list(zip(lo,hi));p=pivot_bounds(box)
        if p[0][0].exp()>lim and (-max(y.upper() for _,y in p)).exp()>lim:
            out.append([path,'inside',mask]);return
        # Save each objective independently when a derivative is strictly positive.
        order=np.argsort(-(hi+lo))
        for j in order:
            if mask==0:return
            f=faces()[j];_,ch,vals=f.evaluate(lo,hi)
            if not any(mask>>i&1 and v>1.e-8 for i,v in enumerate(objectives(vals))):continue
            z=objectives(old_test(int(j)+1,ch,box));calls[0]+=1
            ok=mask & sum(1<<i for i,v in enumerate(z) if v>0)
            if ok:out.append([path,'frequency',ok,int(j)+1,ch,z]);mask&=~ok
        if not mask:return
        if max(hi-lo)<.43 and min(systoles(lo,hi))<threshold*1.03:
            for j in order:
                for it,t in enumerate(SCALES[:3]):
                    z=objectives(diagonal_test(int(j)+1,box,t));calls[1]+=1
                    ok=mask & sum(1<<i for i,v in enumerate(z) if v>0)
                    if ok:out.append([path,'diagonal',ok,int(j)+1,it,z]);mask&=~ok
                    if not mask:return
                if max(hi-lo)>.16:break
        if len(path)>=depth or n>=cap:
            out.append([path,'open',mask]);return
        for bit,(l,h) in enumerate(branch(lo,hi)):visit(l,h,path+str(bit),mask)
    for c in coarse:
        lo,hi=domain(pref+c);roots.append(pref+c)
        visit(lo,hi,pref+c,7)
    z=dict(prefix=pref,threshold=threshold,roots=roots,records=out,nodes=n,calls=calls,seconds=perf_counter()-t0)
    dest=folder/f'{pref}{"_"+only if only is not None else ""}.json.gz'
    with gzip.open(dest,'wt') as f:json.dump(z,f,separators=(',',':'))
    print(pref,only,n,len(roots),len(out),sum(r[1]=='open' for r in out),calls,round(z['seconds'],2),flush=True)
    return pref

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('prefix',nargs='*')
    a.add_argument('--only');a.add_argument('--bound',type=float,default=.3125)
    a.add_argument('--depth',type=int,default=48);a.add_argument('--nodes',type=int,default=60000)
    a.add_argument('--folder',type=Path,required=True);a.add_argument('--jobs',type=int,default=2)
    a.add_argument('--leaf-tasks',action='store_true',
                   help='Process each interior leaf of the reviewed contour cover separately.')
    p=a.parse_args();p.folder.mkdir(exist_ok=True,parents=True)
    names=p.prefix or [''.join(b) for b in product('01',repeat=6)]
    jobs=[]
    for s in names:
        if p.leaf_tasks:
            with gzip.open(FOL/f'{s}.json.gz','rt') as src:r=json.load(src)
            jobs.extend((s,c) for c,i,*_ in r['complete'] if i==-1
                        and not (p.folder/f'{s}_{c}.json.gz').exists())
        else:
            jobs.append((s,p.only))
    with ProcessPoolExecutor(p.jobs) as pool:
        fs=[pool.submit(produce,s,p.bound,p.depth,p.folder,p.nodes,c) for s,c in jobs]
        for f in as_completed(fs):f.result()
