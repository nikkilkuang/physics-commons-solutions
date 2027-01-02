"""Test the necessary marked gradient and Hessian inequalities at arbitrary energy."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
from time import perf_counter

from flint import ctx

from quotient_heat import MarkedSection, OUT
from local_section_counts import ReducedPacking
from audit_local_section_counts import CountReplay


def attempt(i,den,side,energy,goal,mode,recipe):
    ctx.prec=180
    l,h=Fraction(i,den),Fraction(i+1,den)
    assert Fraction(9,8)<=l<h<=Fraction(91,64) and l.denominator & (l.denominator-1)==0
    heat,k,mix,sd,ts,step,margin,slack=recipe
    spec=dict(objective='E3',orientation=side,lo=float(l),hi=float(h),other=float(l),heat=heat,order=k,
              mixed=mix,section=sd,scales=ts,local_ceiling=True,local_energy=energy,fibres=False,
              step=step,sub=4,margin=margin,goal=goal+slack)
    folder=OUT/'local_feasibility'
    folder.mkdir(exist_ok=True)
    tag='_'.join(map(str,(i,den,side,energy,goal,heat,k,mix,sd,len(ts),step,margin,slack)))
    wfile=folder/(tag+'_w.json');result=folder/(tag+'_r.json')
    t=perf_counter()
    if wfile.exists():w=json.loads(wfile.read_text())
    else:
        m=MarkedSection('E3',side,float(l),float(h),float(l),heat,k,mix,sd,ts,True,energy)
        w=m.fit(step,4,margin,goal+slack);w['parameters']=spec
        wfile.write_text(json.dumps(w)+'\n')
    assert w['parameters']==spec
    print('fit',tag,w.get('sampled_minimum'),w.get('error'),round(perf_counter()-t,1),flush=True)
    if 'error' in w or mode=='fit':return False
    if result.exists():
        v=json.loads(result.read_text())
        if v.get('closed'):return True
    v=dict(witness=wfile.name,closed=False)
    try:
        a=ReducedPacking(w).run_losses(goal,.000018,12)
        b=CountReplay(w).run(goal,.000015,13,False)
        v.update(closed=True,primary=a,independent=b,lower=min(a['lower'],b['lower']))
    except (ArithmeticError,AssertionError) as e:v['obstruction']=repr(e)
    result.write_text(json.dumps(v,separators=(',',':'))+'\n')
    print('checked',tag,v.get('lower'),v.get('obstruction'),round(perf_counter()-t,1),flush=True)
    return v['closed']


RECIPES=[
    (10,5,6,7,[1.,1.25],.12,.02,.08),
    (11,5,7,7,[1.,1.25],.10,.012,.065),
    (12,6,7,8,[1.,1.2,1.4],.075,.01,.05),
]


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--bins',type=int,nargs='+',default=[73]);a.add_argument('--den',type=int,default=64)
    a.add_argument('--side',type=int,choices=[0,1],required=True);a.add_argument('--energy',type=int,choices=[-1,0,1],default=0)
    a.add_argument('--goal',type=float,default=.01);a.add_argument('--fit',action='store_true')
    a.add_argument('--recipes',type=int,nargs='+',default=[0,1,2]);s=a.parse_args()
    for i in s.bins:
        for j in s.recipes:
            if attempt(i,s.den,s.side,s.energy,s.goal,'fit' if s.fit else 'check',RECIPES[j]):break
