"""Fit paired matrix inequalities with the global systole and area constraints."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
from time import perf_counter

from flat_support import DATA
from matrix_conic import solve
from matrix_gaps import run
from matrix_variation import VariationalMatrix


def fit(task):
    obj,rev,lo,hi,frame,marks,grid,heat,chart,qs=task
    folder=DATA/'frame_matrix'
    folder.mkdir(exist_ok=True)
    stem=f'{chart}_{obj}_{rev}_{lo:g}_{hi:g}_{int(frame)}_{marks}_{grid}_{heat}'+('_'+'_'.join(map(str,qs)) if qs else '')
    path=folder/(stem+'_dual.json')
    floors=qs or [39/32]*2
    start=perf_counter()
    if not path.exists():
        prob=VariationalMatrix(chart,obj,rev,lo,hi,marks,grid,floors,4,None,heat,2,False,151/128,frame)
        rec=solve(prob,False,path)
        (folder/(stem+'.json')).write_text(json.dumps(rec)+'\n')
    z=run(json.loads(path.read_text()),g=801)
    (folder/(stem+'_gaps.json')).write_text(json.dumps(z)+'\n')
    return stem,z['partial'],z['absolute_moment_loss'],z['shell_loss'],min(t[0] for t in z['unmarked']),perf_counter()-start


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3']);p.add_argument('--reverse',nargs='+',type=int,default=[0,1])
    p.add_argument('--bands',nargs='+',default=['.68,.76']);p.add_argument('--chart',default='D5')
    p.add_argument('--floor',nargs=2,type=float)
    p.add_argument('--frame',nargs='+',type=int,default=[1]);p.add_argument('--marks',type=int,default=12)
    p.add_argument('--grid',type=int,default=49);p.add_argument('--heat',type=int,default=7);p.add_argument('--jobs',type=int,default=2)
    a=p.parse_args()
    files=[(o,r,*map(float,b.split(',')),f,a.marks,a.grid,a.heat,a.chart,a.floor) for b in a.bands for f in a.frame for o in a.objectives for r in a.reverse]
    with ProcessPoolExecutor(a.jobs) as pool:
        for fut in as_completed([pool.submit(fit,t) for t in files]):print(fut.result(),flush=True)
