"""Try consecutive binary-area cells for either comparison or the local energy exclusion."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter
from flint import ctx
from flat_support import DATA
from plane_bernstein_fit import fit
from plane_angle_check import cert


def solve(task):
    a,i,o=task
    dest=Path(a['out'])
    obj=a['objective'];q=a['q'];g=a['goal'];sgn=a['sign']
    key=f"{obj}_{o}_{i}_{a['grid']}"
    out=dest/(key+'.json');chk=dest/(key+'_sign.json')
    if chk.exists():
        return key,'exists'
    l,h=i/a['grid'],(i+1)/a['grid']
    errors=[];ctx.prec=170
    for degree,order,mixed,sp,sub in [(5,2,2,.34,2),(7,3,4,.34,2),(9,4,5,.25,3),(11,4,6,.18,4)]:
        z=dict(objective=obj,orientation=o,lo=l,hi=h,q=float(q),sign=sgn,degree=degree,
               order=order,mixed=mixed,cutv=4.,cutp=2.6)
        t=perf_counter()
        z.update(fit(z,a['samples'],sp,sub,72,.035,float(g)))
        if 'error' in z:
            errors.append((degree,z['error']));continue
        z.update(seconds=perf_counter()-t,attempts=errors);out.write_text(json.dumps(z)+'\n')
        try:
            result=cert(out,72,'.006')
        except ArithmeticError as exc:
            errors.append((degree,str(exc)));continue
        chk.write_text(json.dumps(result)+'\n')
        return key,degree,z['parts'],result['loss'],errors
    (dest/(key+'.failed')).write_text(json.dumps(errors)+'\n')
    return key,'failed',errors


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('objective',choices=['E3','Wilson']);ap.add_argument('q',type=F);ap.add_argument('goal',type=F)
    ap.add_argument('--grid',type=int,default=128);ap.add_argument('--first',type=int,required=True);ap.add_argument('--end',type=int,required=True)
    ap.add_argument('--samples',type=int,default=4);ap.add_argument('--sign',type=int,default=1)
    ap.add_argument('--orientations',nargs='+',type=int,default=[0,1]);ap.add_argument('--jobs',type=int,default=2)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    tasks=[(vars(a),i,o) for i in range(a.first,a.end) for o in a.orientations]
    with ProcessPoolExecutor(a.jobs) as p:
        for f in as_completed([p.submit(solve,t) for t in tasks]):
            print('RECORD',f.result(),flush=True)
