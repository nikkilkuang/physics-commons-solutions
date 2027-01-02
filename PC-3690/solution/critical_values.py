"""Certified lower bounds at prospective unrestricted global minimizers, by systole."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

from flint import arb,ctx

from axis_rectangles import label
from check_section_functional import Section
from flat_support import DATA
from local_minimum_bound import Proposal

OUT=DATA/'critical_values'


def prove(task):
    obj,o,l,h,other,target=task;ctx.prec=192
    name='_'.join([obj,str(o),label(l),label(h),label(other),label(target)])+'.json'
    f=OUT/name
    if f.exists():return [*task,'exists']
    start=perf_counter();fails=[]
    for n,d,k in ((9,4,-1),(11,5,2),(13,5,3),(15,5,3)):
        m=Proposal(obj,o,l,h,n,d,k,other,comparison=target)
        try:
            r=m.solve(margin=.0004,required=target+.004)
            pieces=[]
            def test(a,b,i):
                try:
                    proof=Section(r,a,b,other).cert(arb(str(target)))
                    pieces.append(dict(lo=a,hi=b,**proof))
                except ArithmeticError:
                    if i==0:raise
                    c=(a+b)/2;test(a,c,i-1);test(c,b,i-1)
            test(l,h,4)
            f.write_text(json.dumps(dict(objective=obj,orientation=o,lo=l,hi=h,other=other,
                                         target=target,spec=r,pieces=pieces),separators=(',',':'))+'\n')
            return [*task,n,k,len(pieces),round(perf_counter()-start,2)]
        except (ArithmeticError, ValueError) as exc:
            fails.append([n,d,k,str(exc)])
    f.with_suffix('.failed').write_text(json.dumps(fails)+'\n')
    return [*task,'unresolved',fails[-1][-1],round(perf_counter()-start,2)]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('rows',type=Path)
    p.add_argument('--jobs',type=int,default=5);args=p.parse_args();OUT.mkdir(exist_ok=True)
    rows=json.loads(args.rows.read_text())
    with ProcessPoolExecutor(args.jobs) as pool:
        for f in as_completed([pool.submit(prove,r) for r in rows]):
            print(f.result(),flush=True)
