"""Cover a closed squared-systole range in both orientations, retaining only directed proofs."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from time import perf_counter

from flint import ctx

from polar_boxes import fit
from polar_cells import BoxProof
from polar_heat import Polar, DATA


def job(v):
    obj,o,i,grid,goal,dest=v
    ctx.prec=192;l=i/grid;h=(i+1)/grid;at=perf_counter()
    name=f'{obj}_{o}_{i}_{grid}'
    path=dest/(name+'.json')
    if path.exists():return name,'exists'
    errs=[]
    def save(z):
        r=BoxProof(z).run(str(goal))
        out=dict(spec=z,goal=goal,certificate=r,seconds=perf_counter()-at)
        part=path.with_suffix('.part');part.write_text(json.dumps(out,separators=(',',':'))+'\n');part.replace(path)
        return name,'proved',r['lower'],z['degree'],sum(u['radial_cells'] for u in r['signs']),round(out['seconds'],2)
    trial=DATA/f'polar_cover_{goal:g}'/f'{obj}_{o}_{l:g}_{h:g}_{l:g}.json'
    if trial.exists():
        try:return save(json.loads(trial.read_text())['spec'])
        except ArithmeticError as exc:errs.append(str(exc))
    delta=.002 if obj=='Wilson' else .004
    settings=[(7,3,4,.48,5),(9,4,5,.36,6),(11,6,7,.23,7),(12,6,8,.20,8),(13,7,8,.16,8)]
    for deg,order,mix,step,sub in settings:
        m=Polar(obj,o,l,h,l,deg,order,mix)
        z=fit(m,goal+delta,step,sub)
        if 'error' in z:
            errs.append([deg,z['error']]);continue
        try:return save(z)
        except ArithmeticError as exc:
            errs.append([deg,str(exc)])
            z=fit(m,goal+delta,step*.65,sub+2)
            if 'error' in z:errs.append([deg,z['error']]);continue
            try:return save(z)
            except ArithmeticError as exc:errs.append([deg,str(exc)])
    path.with_suffix('.failed').write_text(json.dumps(errs)+'\n')
    return name,'unresolved',errs,round(perf_counter()-at,2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective',choices=('E3','Wilson'));p.add_argument('--goal',type=float,required=True)
    p.add_argument('--grid',type=int,default=64);p.add_argument('--first',type=int);p.add_argument('--end',type=int,default=91)
    p.add_argument('--sides',nargs='+',type=int,default=[0,1]);p.add_argument('--jobs',type=int,default=3);a=p.parse_args()
    first=a.first if a.first is not None else (74 if a.objective=='E3' else 75)*a.grid//64
    dest=DATA/f'polar_survey_{a.goal:g}';dest.mkdir(exist_ok=True)
    tasks=[(a.objective,o,i,a.grid,a.goal,dest) for i in range(first,a.end) for o in a.sides]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(job,t) for t in tasks]):print(f.result(),flush=True)
