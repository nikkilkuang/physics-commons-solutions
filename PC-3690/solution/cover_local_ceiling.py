"""Directed coverage of all shorter systoles at a local minimum of the third weight."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

from flint import ctx
from flat_support import DATA
from local_ceiling import ceiling
from polar_boxes import fit
from polar_cells import BoxProof
from check_polar_survey import verify_file


def compute(task):
    o,i,den,dest,goal=task;ctx.prec=192;t=perf_counter()
    l=i/den;h=(i+1)/den
    out=dest/f'E3_{o}_{i}_{den}.json'
    if out.exists():return out.name,'exists'
    fail=[]
    for deg,k,mix,step,sub in [(7,3,4,.46,5),(9,4,5,.34,6),(11,5,7,.24,7),(13,6,8,.18,8)]:
        m=ceiling('E3',o,l,h,l,deg,k,mix)
        z=fit(m,-goal+.018,step,sub)
        if 'error' in z:
            fail.append([deg,z['error']]);continue
        z['ceiling']=True
        try:
            result=BoxProof(z).run(str(-goal))
        except ArithmeticError as er:
            fail.append([deg,str(er)]);continue
        row=dict(spec=z,certificate=result,goal=goal,attempts=fail,seconds=perf_counter()-t)
        temp=out.with_suffix('.part');temp.write_text(json.dumps(row,separators=(',',':'))+'\n');temp.replace(out)
        return out.name,-result['lower'],deg,round(row['seconds'],2)
    out.with_suffix('.failed').write_text(json.dumps(fail)+'\n')
    return out.name,'open',fail


def audit(task):
    f,dest,force=task
    out=dest/f.name
    if out.exists() and not force:return f.name,'exists'
    raw=json.loads(f.read_text());z=raw['spec']
    assert z['ceiling'] and z['obj']=='E3' and z['other']==z['lo']
    result=verify_file((f,-F(str(raw['goal']))));result['ceiling']=-result['value']
    out.write_text(json.dumps(result,separators=(',',':'))+'\n')
    return f.name,result['ceiling']


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--goal',type=float,default=73.);ap.add_argument('--grid',type=int,default=64)
    ap.add_argument('--first',type=int,default=69);ap.add_argument('--end',type=int,default=91);ap.add_argument('--job',type=int,default=3)
    ap.add_argument('--sides',nargs='+',type=int,default=[0,1]);ap.add_argument('--audit',action='store_true');ap.add_argument('--force',action='store_true')
    args=ap.parse_args();d=DATA/f'local_ceiling_{args.goal:g}';d.mkdir(exist_ok=True)
    if args.audit:
        c=DATA/f'local_ceiling_{args.goal:g}_checked';c.mkdir(exist_ok=True)
        fn=audit;tasks=[(f,c,args.force) for f in sorted(d.glob('E3*.json'))]
    else:
        fn=compute;tasks=[(o,i,args.grid,d,args.goal) for i in range(args.first,args.end) for o in args.sides]
    with ProcessPoolExecutor(args.job) as p:
        for f in as_completed([p.submit(fn,t) for t in tasks]):print(f.result(),flush=True)
