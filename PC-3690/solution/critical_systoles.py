"""Generate and check stationary-point exclusions with no Hessian assumptions."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
import json
from pathlib import Path
from time import perf_counter

from flint import arb, ctx
from check_section_functional import Section
from flat_support import DATA
from local_minimum_bound import Proposal
from replay_axial import missing

OUT=DATA/'critical_systoles'
BASE=Fraction(3,32)

def solve_piece(args):
    obj,side,l,h,b,level=args
    name='_'.join(map(str,(obj,side,l,h,b)))
    file=OUT/(name+'.json')
    if file.exists():return ('existing',name)
    start=perf_counter();ctx.prec=160
    variants=[(7,3,-1),(6,3,2),(9,4,-1),(9,4,3),(11,5,4),(5,2,-1),(5,3,3)]
    attempted=[]
    for n,d,k in variants[:level]:
        t=DATA/'stationary_trials'/f'{obj}_{side}_{l}_{h}_{b}_{n}_{d}_{k}.json'
        try:
            spec=json.loads(t.read_text()) if t.exists() else Proposal(obj,side,l,h,n,d,k,b).solve(.001,required=.125,stationary_only=True)
            assert all(Fraction(str(x))==0 for x in spec['coefficients'][-3:])
            parts=[]
            def check(x,y,depth):
                try:
                    z=Section(spec,x,y,b).cert(arb(0))
                    parts.append(dict(lo=x,hi=y,**z))
                except ArithmeticError:
                    if not depth:raise
                    m=(x+y)/2
                    check(x,m,depth-1);check(m,y,depth-1)
            check(l,h,2)
            z=dict(objective=obj,orientation=side,lo=l,hi=h,other=b,spec=spec,pieces=parts)
            file.write_text(json.dumps(z,separators=(',',':'))+'\n')
            return ('closed',name,len(parts),sum(sum(s['leaves'] for s in p['signs']) for p in parts),round(perf_counter()-start,2))
        except (ValueError,ArithmeticError) as ex:
            attempted.append([n,d,k,repr(ex)])
    (OUT/(name+f'.failed{level}')).write_text(json.dumps(attempted)+'\n')
    return ('open',name,round(perf_counter()-start,2),attempted[-1])

def check_file(path):
    ctx.prec=192
    z=json.loads(path.read_text())
    spec=z['spec'];o=z['orientation'];obj=z['objective']
    assert spec['exclude'] and (o,obj)==(spec['orientation'],spec['objective'])
    assert spec['hessian'] and spec.get('fiber_degree',-1)==-1 and not any(Fraction(str(t)) for t in spec['coefficients'][-3:])
    rows=[];end=z['lo']
    for part in z['pieces']:
        assert part['lo']==end;end=part['hi']
        c=Section(spec,part['lo'],end,z['other']).cert(arb(0))
        mins=[s['minimum'] for s in c['signs']]
        assert c['minimum']>0 and len(mins)==6 and min(mins)>0
        rows.append(dict(objective=obj,orientation=o,lo=part['lo'],hi=end,other=z['other'],minimum=c['minimum'],radial=sum(s['leaves'] for s in c['signs']),file=path.name))
    assert end==z['hi']
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['run','check','gaps'])
    p.add_argument('--rows',type=Path);p.add_argument('--level',type=int,default=1)
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--goal',default='7/8')
    p.add_argument('--steps',nargs=3,type=int,default=[3,29,32])
    a=p.parse_args();OUT.mkdir(exist_ok=True)
    if a.action=='run':
        i,e,d=a.steps
        rows=json.loads(a.rows.read_text()) if a.rows else [(obj,side,j/d,(j+1)/d,j/d) for j in range(i,e) for obj in ('E3','Wilson') for side in (0,1)]
        with ProcessPoolExecutor(a.jobs) as pool:
            for f in as_completed([pool.submit(solve_piece,(*v,a.level)) for v in rows]):print(*f.result(),flush=True)
    else:
        if a.action=='check':
            allrows=[]
            with ProcessPoolExecutor(a.jobs) as pool:
                for f in as_completed([pool.submit(check_file,f) for f in sorted(OUT.glob('*.json')) if f.name.startswith(('Wilson_','E3_'))]):allrows.extend(f.result())
            allrows.sort(key=lambda v:(v['objective'],v['orientation'],v['lo'],v['hi'],v['other']))
            (OUT/'replay.json').write_text(json.dumps(allrows,separators=(',',':'))+'\n')
        else:
            allrows=[]
            for f in sorted(OUT.glob('*.json')):
                if f.name.startswith(('E3_','Wilson_')):
                    z=json.loads(f.read_text());allrows.extend(dict(objective=z['objective'],orientation=z['orientation'],lo=s['lo'],hi=s['hi'],other=z['other']) for s in z['pieces'])
        gaps={obj:[missing([z for z in allrows if z['objective']==obj],side,Fraction(a.goal),BASE) for side in (0,1)] for obj in ('Wilson','E3')}
        (OUT/'gaps.json').write_text(json.dumps(gaps,indent=1)+'\n')
        print(len(allrows),{obj:[len(x) for x in gg] for obj,gg in gaps.items()})
