"""Propose marked-charge witnesses on the small r interval of the A5 chart."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
from time import perf_counter
from graph_marks import fit, DATA

def run(arg):
    obj,o,i,h,stage,folder=arg;f=folder/f'{obj}_{o}_{i}_{h}.json'
    configs=[(9,4,5,False),(11,5,6,False),(11,5,6,True),(13,6,7,True)]
    goal={'E3':68.843,'Wilson':26.237}[obj]
    for heat,order,mixed,parts in configs[:stage]:
        t=perf_counter();z=fit(obj,o,i/256,h/256,39/32,goal,parts,heat,order,mixed,
                               20 if not parts else 12,.34,6)
        if 'proposal' in z:
            z['goal']=goal;z['seconds']=perf_counter()-t
            f.write_text(json.dumps(z)+'\n');return f.name,parts,heat,z['proposal'],z['seconds']
        if z.get('infeasible_poly'):return f.name,'empty',0,None,perf_counter()-t
    return f.name,'open',0,None,perf_counter()-t

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=4);p.add_argument('--stage',type=int,default=2)
    p.add_argument('--step',type=int,default=4);p.add_argument('--objective',nargs='+',default=['Wilson','E3']);p.add_argument('--sides',type=int,nargs='+',default=[0,1])
    p.add_argument('--indices',type=int,nargs='*');p.add_argument('--out',type=Path,default=DATA/'graph_survey')
    a=p.parse_args();a.out.mkdir(exist_ok=True)
    tasks=[(obj,o,i,min(i+a.step,336),a.stage,a.out) for obj in a.objective for o in a.sides for i in (a.indices or range(312,336,a.step)) if not (a.out/f'{obj}_{o}_{i}_{min(i+a.step,336)}.json').exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        for future in as_completed([pool.submit(run,t) for t in tasks]):print(future.result(),flush=True)
