"""Conic comparison proposals on frame shapes with bounded coordinate lengths."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json

from flat_support import DATA
from matrix_conic import solve
from matrix_gaps import run
from matrix_variation import VariationalMatrix


def trial(task):
    lo,hi,lower,upper,obj,rev,grid,heat,other=task
    fdir=DATA/'equal_matrix'
    fdir.mkdir(exist_ok=True)
    name=f'{obj}_{rev}_{lo:g}_{hi:g}_{lower:g}_{upper:g}_{grid}_{heat}_{other:g}'
    f=fdir/(name+'_dual.json')
    floors=[lower,other]
    if rev:floors.reverse()
    if not f.exists():
        m=VariationalMatrix('D5',obj,rev,lo,hi,12,grid,floors,5,None,heat,2,False,151/128,dict(axis_cap=upper))
        z=solve(m,False,f)
        (fdir/(name+'.json')).write_text(json.dumps(z)+'\n')
    r=run(json.loads(f.read_text()),g=1201)
    (fdir/(name+'_gaps.json')).write_text(json.dumps(r)+'\n')
    return name,r['partial'],r['absolute_moment_loss'],r['shell_loss'],min(v[0] for v in r['unmarked'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3']);p.add_argument('--orientations',type=int,nargs='+',default=[0,1])
    p.add_argument('--bands',nargs='+',default=['.68,.76','.76,.905']);p.add_argument('--z',type=float,nargs=2,default=[1.393,1.414125])
    p.add_argument('--grid',type=int,default=63);p.add_argument('--heat',type=int,default=7);p.add_argument('--other',type=float,default=39/32)
    p.add_argument('--jobs',type=int,default=2);a=p.parse_args()
    args=[(*map(float,b.split(',')),*a.z,o,r,a.grid,a.heat,a.other) for b in a.bands for r in a.orientations for o in a.objectives]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(trial,t) for t in args]):print(f.result(),flush=True)
