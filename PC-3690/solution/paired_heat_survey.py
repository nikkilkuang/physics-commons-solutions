"""Propose two-axis heat multipliers on closed squared-systole rectangles."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import product
import json
from time import perf_counter

from flint import ctx
import numpy as np

from flat_support import DATA
from paired_polar import Paired

ROOT=DATA/'pair_heat_global'


def job(task):
    obj,k,i,j,grid,step,settings,goal,how=task
    ctx.prec=168;l=np.array([i,j])/grid;h=(np.array([i,j])+1)/grid
    low=39/32;high=11313/8000;l=np.maximum(l,low);h=np.minimum(h,high)
    if np.any(l>h) or l.prod()>=49/25:return None
    band=f'{obj}_{k}_{i}_{j}_{grid}_{settings[0]}_{goal or 0:g}'
    path=ROOT/(band+'.json')
    if path.exists():return band,'saved'
    t=perf_counter();m=Paired(obj,l,h,k,*settings);m.area=np.maximum(m.area,151/128)
    z=m.fit(goal,step,how,3)
    z.update(seconds=perf_counter()-t,band=band,area_floor='151/128')
    tmp=path.with_suffix('.part');tmp.write_text(json.dumps(z)+'\n');tmp.replace(path)
    return band,z.get('proposal'),z.get('error'),round(z['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj',choices=('Wilson','E3'))
    p.add_argument('--grid',type=int,default=16);p.add_argument('--i',nargs='*',type=int)
    p.add_argument('--j',nargs='*',type=int);p.add_argument('--k',nargs='+',type=int,default=[0,1])
    p.add_argument('--step',type=float,default=.38);p.add_argument('--how',type=int,default=3)
    p.add_argument('--degree',type=int,default=9);p.add_argument('--order',type=int,default=4)
    p.add_argument('--mix',type=int,default=5);p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--goal',type=float)
    a=p.parse_args();ROOT.mkdir(exist_ok=True)
    starts=list(range(int(39/32*a.grid),int(11313/8000*a.grid)+1))
    tasks=[(a.obj,k,i,j,a.grid,a.step,(a.degree,a.order,a.mix),a.goal,a.how)
           for k,i,j in product(a.k,a.i or starts,a.j or starts)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(job,t) for t in tasks]):print(f.result(),flush=True)
