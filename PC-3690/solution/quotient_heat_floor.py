"""Fit the narrower lower-systole comparison directly at the two proposed D values."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
from math import ceil
from time import perf_counter

from flint import ctx
from audit_quotient_heat import case as audit_one
from quotient_heat import MarkedSection,OUT
from quotient_heat_loss import PackingProof
from quotient_heat_repair import read,save


def run(arg):
    obj,o,lo,hi,custom_goal=arg
    goal=(26.23154 if obj=='Wilson' else 68.83108) if custom_goal is None else custom_goal
    ctx.prec=170
    folder=OUT/('floor' if custom_goal is None else 'extra')
    folder.mkdir(exist_ok=True)
    prefix='floor' if custom_goal is None else f'packing_{goal}'
    path=folder/f'{prefix}_{obj}_{o}_{lo}_{hi}.json'
    rec=read(path) if path.exists() else {}
    if rec.get('verified'):
        a=audit_one((path,goal,.000018,13,False))
        if a[1]!='open':return path.name,'saved',min(a[1],rec['certificate']['lower'])
    seed=[]
    for f in (OUT/'cover').glob(f'{obj}_{o}_*.json'):
        z=read(f)
        if not z.get('verified'):
            alt=OUT/'repairs'/f.name
            if alt.exists():z=read(alt)
        if z.get('verified'):
            s=z['witness']['parameters']
            if s['lo']<=lo and hi<=s['hi'] and z['witness']['sampled_minimum']>=goal:
                # Keeping the original wider proof is valid; use its actual parameters in the join.
                seed.append(z['witness'])
    start=perf_counter();fail=[]
    settings=[(10,5,6,7,[1.,1.25],.085,.054,.016),
              (11,6,7,7,[1.,1.25],.065,.042,.010),
              (12,6,7,8,[1.,1.2,1.4],.07,.030,.007),
              (13,7,8,8,[1.,1.15,1.4],.055,.023,.005)]
    for k in range(-len(seed),len(settings)):
        if k<0:w=seed[k]
        else:
            heat,order,mixed,section,scales,step,margin,slack=settings[k]
            model=MarkedSection(obj,o,lo,hi,lo,heat,order,mixed,section,scales)
            w=model.fit(step,3,margin,goal+slack)
            if 'error' in w:
                fail.append(w['error']);continue
            w['parameters']=dict(objective=obj,orientation=o,lo=lo,hi=hi,other=lo,heat=heat,order=order,
                                 mixed=mixed,section=section,scales=scales,step=step,sub=3,margin=margin,
                                 goal=goal+slack,fibres=False)
        try:c=PackingProof(w).run_losses(goal,.00002,12)
        except (AssertionError,ArithmeticError) as e:
            fail.append(str(e));continue
        z=dict(verified=True,witness=w,certificate=c,count='packing',attempts=fail,seconds=perf_counter()-start)
        save(path,z)
        a=audit_one((path,goal,.000018,13,False))
        if a[1]!='open':return path.name,'both',min(c['lower'],a[1])
        fail.append(str(a))
    return path.name,'open',fail


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('bins',type=int,nargs='+');p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--objectives',nargs='+',default=['E3','Wilson']);p.add_argument('--orient',type=int,nargs='+',default=[0,1]);p.add_argument('--split',type=int,default=1)
    p.add_argument('--goal',type=float)
    a=p.parse_args()
    tasks=[(o,k,(b+j/a.split)/128,min(1.4,(b+(j+1)/a.split)/128),a.goal) for b in a.bins for j in range(a.split) for o in a.objectives for k in a.orient if (b+j/a.split)/128<1.4]
    with ProcessPoolExecutor(a.jobs) as ex:
        for f in as_completed([ex.submit(run,t) for t in tasks]):print('floor',*f.result(),flush=True)
