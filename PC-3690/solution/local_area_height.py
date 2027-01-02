"""Marked-section height certificates with the reviewed 17/16 all-height area floor."""
from argparse import ArgumentParser
from fractions import Fraction as Q
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb,ctx

from audit_local_section_counts import CountReplay
from local_section_counts import ReducedPacking
from quotient_heat import MarkedSection

OUT=Path(__file__).resolve().parent/'data/local_area_height'


def run(side,i,den,cap,energy,dep,step,slack,recipe,action):
    ctx.prec=176
    L,H=float(Q(i,den)),float(Q(i+1,den))
    assert Q(73,64)<=Q(i,den)<Q(i+1,den)<=Q(91,64)
    heat,k,mix,sec,sc=[(9,4,5,6,[1.,1.25]),(10,5,6,7,[1.,1.25]),
                         (11,5,7,8,[1.,1.25]),(12,6,7,8,[1.,1.2,1.4])][recipe]
    goal=(-cap if energy==-1 else cap)
    margin=.065
    spec=dict(objective='E3',orientation=side,lo=L,hi=H,other=L,heat=heat,order=k,
              mixed=mix,section=sec,scales=sc,step=step,sub=4,margin=margin,goal=goal+slack,
              fibres=False,local_ceiling=True,local_energy=energy,plane_floor='17/16')
    tag='_'.join(map(str,(side,i,den,energy,cap,recipe,step,slack)))
    OUT.mkdir(exist_ok=True)
    dest=OUT/(tag+'_w.json')
    if dest.exists():w=json.loads(dest.read_text());assert w['parameters']==spec
    else:
        t=perf_counter()
        model=MarkedSection('E3',side,L,H,L,heat,k,mix,sec,sc,True,energy)
        model.polar.areas=np.maximum(model.polar.areas,17/16)
        w=model.fit(step,4,margin,goal+slack)
        w.update(parameters=spec,seconds=perf_counter()-t)
        dest.write_text(json.dumps(w,separators=(',',':'))+'\n')
    print('proposal',tag,w.get('sampled_minimum'),w.get('error'),w['seconds'],flush=True)
    if action=='fit' or 'error' in w:return
    result={}
    for name in ('primary','second'):
        t=perf_counter()
        obj=ReducedPacking(w) if name=='primary' else CountReplay(w)
        polar=obj if name=='primary' else obj.b
        polar.ar=[max(x,arb(17)/16) for x in polar.ar]
        try:
            out=(obj.run_losses(goal,.00003,dep) if name=='primary' else obj.run(goal,.00002,dep+1,False))
            result[name]=out
        except (ArithmeticError,AssertionError) as e:
            result[name]=dict(obstruction=repr(e))
        print('check',name,tag,result[name].get('lower'),result[name].get('obstruction'),perf_counter()-t,flush=True)
    result.update(source=dest.name,closed=all('lower' in result[k] and result[k]['lower']>goal for k in ('primary','second')))
    resultfile=OUT/(tag+f'_d{dep}.json')
    resultfile.write_text(json.dumps(result,separators=(',',':'))+'\n')


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('side',type=int,choices=[0,1]);p.add_argument('i',type=int);p.add_argument('cap',type=float)
    p.add_argument('--den',type=int,default=64);p.add_argument('--energy',type=int,choices=[-1,0,1],default=-1)
    p.add_argument('--depth',type=int,default=12);p.add_argument('--step',type=float,default=.09)
    p.add_argument('--slack',type=float,default=.30);p.add_argument('--recipe',type=int,default=1)
    p.add_argument('--fit',action='store_true')
    a=p.parse_args();run(a.side,a.i,a.den,a.cap,a.energy,a.depth,a.step,a.slack,a.recipe,'fit' if a.fit else 'check')
