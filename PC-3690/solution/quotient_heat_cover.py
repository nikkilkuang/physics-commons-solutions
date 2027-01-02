"""Fit and certify marked-line lower bounds across the remaining squared systoles."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
from time import perf_counter

from flint import ctx

from quotient_heat import MarkedSection, OUT
from quotient_heat_loss import LossProof


def targets(i,obj):
    # The smaller of the two squared lengths is below 7/5 by the product bound.
    edges=[(157,26.232,68.832),(159,26.19,68.74),(163,26.16,68.62),
           (167,26.12,68.51),(171,26.09,68.43),(175,26.062,68.36),
           (179,26.044,68.31)]
    return next((w if obj=='Wilson' else e for k,w,e in edges if i<=k))


def record(args):
    obj,o,i,lo,hi,other,goal,where,force=args
    ctx.prec=164;tag=f'{obj}_{o}_{i}_{lo}_{hi}_{other}'
    out=where/(tag+'.json')
    if out.exists() and not force:
        z=json.loads(out.read_text())
        if z.get('verified') and z['certificate']['lower']>goal:
            return tag,z['certificate']['lower'],'saved'
    start=perf_counter();errors=[]
    for heat,order,mix,degree,scales,step,margin,buffer in [
        (9,4,5,6,[1.],.08,.057,.009),
        (11,6,7,7,[1.,1.25],.085,.05,.009),
        (11,6,7,7,[1.,1.25],.05,.029,.004),
        (12,6,7,8,[1.,1.15,1.4],.055,.025,.0035)]:
        spec=dict(objective=obj,orientation=o,lo=lo,hi=hi,other=other,heat=heat,
                  order=order,mixed=mix,section=degree,scales=scales,
                  step=step,sub=3,margin=margin,goal=goal+buffer,fibres=False)
        m=MarkedSection(obj,o,lo,hi,other,heat,order,mix,degree,scales)
        z=m.fit(step,3,margin,goal+buffer);z['parameters']=spec
        if 'error' in z:
            errors.append(dict(parameters=spec,message=z['error']));continue
        try:
            proof=LossProof(z).run_losses(goal,.000045,12)
        except (AssertionError,ArithmeticError) as e:
            errors.append(dict(parameters=spec,message=str(e)));continue
        result=dict(witness=z,certificate=proof,verified=True,attempts=errors,seconds=perf_counter()-start)
        out.write_text(json.dumps(result,separators=(',',':'))+'\n')
        return tag,proof['lower'],round(result['seconds'],2)
    out.write_text(json.dumps(dict(verified=False,attempts=errors))+'\n')
    return tag,'open',round(perf_counter()-start,2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--objective',choices=['Wilson','E3'],nargs='+',default=['Wilson','E3'])
    p.add_argument('--orient',type=int,nargs='+',default=[0,1]);p.add_argument('--bins',type=int,nargs='+',default=list(range(156,180)))
    p.add_argument('--goal',type=float);p.add_argument('--jobs',type=int,default=2);p.add_argument('--force',action='store_true')
    p.add_argument('--out',type=Path,default=OUT/'cover');p.add_argument('--split',type=int,default=1)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);work=[]
    for i in a.bins:
        for k in range(a.split):
            lo=(i+k/a.split)/128;hi=min(1.4,(i+(k+1)/a.split)/128)
            if lo>=hi:continue
            for obj in a.objective:
                for o in a.orient:
                    work.append((obj,o,i,lo,hi,lo,a.goal or targets(i,obj),a.out,a.force))
    with ProcessPoolExecutor(a.jobs) as ex:
        for ft in as_completed([ex.submit(record,j) for j in work]):print('result',*ft.result(),flush=True)
