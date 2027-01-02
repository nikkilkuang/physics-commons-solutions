"""Propose paired-matrix bounds in prescribed shape intervals and retain all solver statuses."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from time import perf_counter

from matrix_conic import solve
from matrix_variation import VariationalMatrix
from matrix_gaps import run
from flat_support import DATA


def work(t):
    chart,obj,rev,lo,hi,floors,folder,grid,marks,sp=t
    name=f'{chart}_{obj}_{rev}_{lo:g}_{hi:g}'+('' if not floors else '_'+'_'.join(map(str,floors)))
    path=folder/(name+'.json')
    witness=folder/(name+'_dual.json')
    try:
        start=perf_counter()
        if not witness.exists():
            M=VariationalMatrix(chart,obj,rev,lo,hi,marks,grid,floors,sp,None,7,2)
            res=solve(M,False,witness)
            path.write_text(json.dumps(res)+'\n')
        r=run(json.loads(witness.read_text()),g=503)
        (folder/(name+'_gaps.json')).write_text(json.dumps(r)+'\n')
        return name,r['partial'],r['absolute_moment_loss'],r['shell_loss'],[t[0] for t in r['unmarked']],round(perf_counter()-start,2)
    except (ArithmeticError,AssertionError,ValueError,RuntimeError,IndexError,ZeroDivisionError) as e:
        return name,type(e).__name__,str(e)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('chart');p.add_argument('obj');p.add_argument('rev',type=int);p.add_argument('bands',nargs='+')
    p.add_argument('--floor',nargs=2,type=float);p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--grid',type=int,default=49);p.add_argument('--marks',type=int,default=12)
    p.add_argument('--spectral',type=int,default=4)
    a=p.parse_args();folder=DATA/'matrix_survey';folder.mkdir(exist_ok=True)
    tasks=[(a.chart,a.obj,a.rev,*map(float,b.split(',')),a.floor,folder,a.grid,a.marks,a.spectral) for b in a.bands]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(work,t) for t in tasks]):print(f.result(),flush=True)
