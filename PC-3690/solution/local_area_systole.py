"""Bounds at a shortest line conditional on the joint least-plane area."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path
import json

from flint import arb, ctx
import numpy as np

from audit_local_section_counts import CountReplay
from local_section_counts import ReducedPacking
from quotient_heat import MarkedSection

BASE=Path(__file__).resolve().parent/'data'/'plane_local_traces'/'line'
RECIPES=[(7,3,4,4,[1.,1.25],.26,.02,.15),
         (9,4,5,6,[1.,1.25],.16,.025,.22),
         (10,5,6,7,[1.,1.25],.10,.025,.25)]


def case(i,den,o,area,sign,goal,recipe,check):
    stem=f'{i}_{den}_{o}_{area.numerator}_{area.denominator}_{sign}_{goal}_{recipe}'
    dest=BASE/(stem+'_w.json')
    lo,hi=Q(i,den),Q(i+1,den)
    assert den&(den-1)==0 and Q(9,8)<=lo<hi<=Q(91,64) and 1<=area<=Q(4,3)
    heat,order,mixed,sd,ts,step,margin,slack=RECIPES[recipe]
    spec=dict(objective='E3',orientation=o,lo=float(lo),hi=float(hi),other=float(lo),
              heat=heat,order=order,mixed=mixed,section=sd,scales=ts,local_ceiling=True,
              local_energy=sign,area_floor=str(area),fibres=False,goal=goal+slack,step=step,margin=margin)
    if dest.exists():
        w=json.loads(dest.read_text());assert w['parameters']==spec
    else:
        m=MarkedSection('E3',o,float(lo),float(hi),float(lo),heat,order,mixed,sd,ts,True,sign)
        m.polar.areas=np.maximum(m.polar.areas,float(area))
        w=m.fit(step,4,margin,goal+slack)
        w['parameters']=spec
        dest.write_text(json.dumps(w)+'\n')
    print(stem,w.get('sampled_minimum'),w.get('error'),flush=True)
    if 'error' in w or not check:return False
    out=BASE/(stem+'_checked.json')
    if out.exists():return json.loads(out.read_text())['closed']
    a=arb(area.numerator)/area.denominator
    try:
        m=ReducedPacking(w);m.ar=[max(a,t) for t in m.ar]
        f=m.run_losses(goal,.00005,11)
        n=CountReplay(w);n.b.ar=[max(a,t) for t in n.b.ar]
        g=n.run(goal,.00004,12,False)
        result=dict(closed=True,witness=dest.name,primary=f,second=g,lower=min(f['lower'],g['lower']))
    except (AssertionError,ArithmeticError) as e:
        result=dict(closed=False,witness=dest.name,obstruction=repr(e))
    out.write_text(json.dumps(result)+'\n')
    print('verified',stem,result.get('lower'),result.get('obstruction'),flush=True)
    return result['closed']


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--bins',nargs='+',type=int,default=[73,74,75,76])
    p.add_argument('--sides',nargs='+',type=int,default=[0,1])
    p.add_argument('--den',type=int,default=64);p.add_argument('--area',type=Q,default=Q(17,16))
    p.add_argument('--sign',type=int,choices=[-1,0,1],default=-1)
    p.add_argument('--goal',type=float,default=-68.3);p.add_argument('--check',action='store_true')
    p.add_argument('--recipes',nargs='+',type=int,default=[0,1,2])
    args=p.parse_args();BASE.mkdir(parents=True,exist_ok=True);ctx.prec=180
    for i in args.bins:
        for o in args.sides:
            for r in args.recipes:
                if case(i,args.den,o,args.area,args.sign,args.goal,r,args.check):break
