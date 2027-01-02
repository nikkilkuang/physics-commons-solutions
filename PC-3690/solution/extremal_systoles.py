"""Value-aware axial certificates for the possible squared systoles of a global minimizer."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from time import perf_counter

from flint import arb,ctx
from flat_support import DATA
from check_section_functional import Section
from local_minimum_bound import Proposal

FOLDER=DATA/'extremal_systoles'
TARGET={'Wilson':'26.231529092','E3':'68.831070127'}


def run(obj,side,i,grid,other):
    ctx.prec=172
    lo=i/grid;hi=(i+1)/grid
    floor=lo if other is None else other
    out=FOLDER/f'{obj}_{side}_{i}_{grid}_{floor}.json'
    if out.exists():return out.name,'exists'
    target=arb(TARGET[obj]);start=perf_counter();errs=[]
    for n,d,k,margin in ((7,3,-1,.003),(9,4,-1,.002),(11,5,2,.002),(13,5,4,.002)):
        try:
            p=Proposal(obj,side,lo,hi,n,d,k,floor,comparison=TARGET[obj])
            w=p.solve(margin=margin,required=float(target)+.002)
            pieces=[]
            def verify(a,b,depth):
                try:
                    z=Section(w,a,b,floor).cert(target);pieces.append(dict(lo=a,hi=b,**z))
                except ArithmeticError:
                    if depth==0:raise
                    mid=(a+b)/2
                    verify(a,mid,depth-1);verify(mid,b,depth-1)
            verify(lo,hi,3)
            rec=dict(spec=w,pieces=pieces,seconds=perf_counter()-start)
            out.write_text(json.dumps(rec,separators=(',',':'))+'\n')
            return obj,side,lo,hi,min(v['minimum'] for v in pieces),len(pieces),round(rec['seconds'],1)
        except (ArithmeticError,ValueError) as e:errs.append([n,d,k,str(e)])
    out.with_suffix('.failed').write_text(json.dumps(errs)+'\n')
    return obj,side,lo,hi,'unresolved',errs[-1][-1],round(perf_counter()-start,1)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--obj',nargs='*',default=['E3','Wilson'])
    p.add_argument('--side',type=int,nargs='*',default=[0,1]);p.add_argument('--grid',type=int,default=64)
    p.add_argument('--first',type=int);p.add_argument('--last',type=int,default=77);p.add_argument('--other',type=float);p.add_argument('--jobs',type=int,default=3)
    v=p.parse_args();FOLDER.mkdir(exist_ok=True)
    tasks=[(f,s,i,v.grid,v.other) for i in range(v.first or min(69,71)*v.grid//64,v.last) for f in v.obj
           if i>=(69 if f=='E3' else 71)*v.grid//64 for s in v.side]
    with ProcessPoolExecutor(v.jobs) as pool:
        for res in as_completed([pool.submit(run,*t) for t in tasks]):print(res.result(),flush=True)
