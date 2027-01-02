"""Adaptive dyadic proof over the shorter squared systole in both possible orientations."""
import argparse
import json
import time
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path

from flint import arb,ctx

from check_section_functional import Section
from local_minimum_bound import Proposal

OUT=Path(__file__).resolve().parent/'data'/'local_systole'
EDGES=[3/128,1/32,3/64,1/16,3/32,1/8,5/32]+[i/32 for i in range(6,36)]


def check(r,l,h,split=1):
    pieces=[]
    def visit(a,b,d):
        try:
            result=Section(r,a,b,a).cert(arb(0));pieces.append(dict(lo=a,hi=b,**result))
        except ArithmeticError as exc:
            if d<=0:raise
            m=(a+b)/2;visit(a,m,d-1);visit(m,b,d-1)
    visit(l,h,split)
    return pieces


def family(obj,o,i,depth=3):
    ctx.prec=150;start=time.perf_counter();lo=EDGES[i];hi=EDGES[i+1]
    folder=OUT/f'{obj}_{o}_{i:02d}';folder.mkdir(exist_ok=True,parents=True)
    attempts=[];leaves=[]
    def visit(l,h,code):
        cp=folder/f'cert_{code or "root"}.json'
        if cp.exists():
            old=json.loads(cp.read_text());assert old['lo']==l and old['hi']==h
            leaves.append([code,l,h,len(old['pieces'])]);return
        extra={}
        # Try an ordinary angular separator, then the marked rank-four projection.
        if l<.07:choices=[(9,4,-1,.0004),(9,4,3,.0004),(11,5,3,.0003)]
        elif h<=1.015625:choices=[(9,4,-1,.001),(9,4,3,.002),(11,5,3,.0007)]
        else:choices=[(9,4,3,.001),(11,5,4,.001),(13,6,5,.0005)]
        for n,d,k,marg in choices:
            model=Proposal(obj,o,l,h,n,d,k)
            for t in range(2):
                try:
                    r=model.solve(marg,extra)
                except (ArithmeticError,ValueError) as e:
                    attempts.append([code,n,d,k,'proposal',str(e)]);break
                try:
                    pieces=check(r,l,h,1 if k>=0 else 0)
                    cov=dict(objective=obj,orientation=o,index=i,lo=l,hi=h,spec=r,pieces=pieces)
                    cp.write_text(json.dumps(cov,separators=(',',':'))+'\n')
                    leaves.append([code,l,h,len(pieces)]);return
                except ArithmeticError as e:
                    attempts.append([code,n,d,k,'verification',str(e)])
                    z=e.args[0]
                    if not isinstance(z,tuple) or z[0]!='residual' or t:
                        break
                    s,x=z[1:3];extra.setdefault(s,[]).extend(x+u for u in [-.04,-.01,-.003,0,.003,.01,.04])
        if len(code)<depth:
            m=(l+h)/2;visit(l,m,code+'0');visit(m,h,code+'1')
        else:leaves.append([code,l,h,0])
        (folder/'progress.json').write_text(json.dumps(dict(attempts=attempts,leaves=leaves),separators=(',',':'))+'\n')
    visit(lo,hi,'')
    z=dict(objective=obj,orientation=o,index=i,lo=lo,hi=hi,leaves=leaves,
           open=sum(v[-1]==0 for v in leaves),attempts=attempts,seconds=time.perf_counter()-start)
    (folder/'cover.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    return obj,o,i,lo,hi,len(leaves),z['open'],round(z['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--objectives',nargs='+',default=['E3','Wilson'])
    p.add_argument('--orientations',nargs='+',type=int,default=[0,1]);p.add_argument('--indices',nargs='+',type=int)
    p.add_argument('--jobs',type=int,default=6);p.add_argument('--depth',type=int,default=3)
    a=p.parse_args();ids=a.indices if a.indices is not None else list(range(len(EDGES)-1))
    with ProcessPoolExecutor(a.jobs) as pool:
        futures=[pool.submit(family,obj,o,i,a.depth) for i in ids for obj in a.objectives for o in a.orientations]
        for f in as_completed(futures):print(f.result(),flush=True)
