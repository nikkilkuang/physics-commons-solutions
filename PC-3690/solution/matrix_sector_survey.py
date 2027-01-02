"""Fit and test ordered spectral subdomains for the physical-matrix comparison."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import product
from pathlib import Path
from time import perf_counter
from matrix_variation import VariationalMatrix
from matrix_conic import solve
from matrix_gaps import run
from flat_support import DATA


def work(t):
    code,c,obj,rev,l,h,qs,n,grid=t
    folder=DATA/'matrix_sector';folder.mkdir(exist_ok=True)
    tag=f'{c}_{obj}_{rev}_{l:g}_{h:g}_{code or "all"}'+('' if not qs else '_'+'_'.join(map(str,qs)))
    p=folder/(tag+'_dual.json');g=folder/(tag+'_gaps.json');at=perf_counter()
    try:
        if not p.exists():
            M=VariationalMatrix(c,obj,rev,l,h,12,grid,qs,4,code,n,2,True)
            rec=solve(M,False,p)
            (folder/(tag+'.json')).write_text(json.dumps(rec)+'\n')
        gap=run(json.loads(p.read_text()),601);g.write_text(json.dumps(gap)+'\n')
        return tag,gap['partial'],gap['absolute_moment_loss'],gap['shell_loss'],min(v[0] for v in gap['unmarked']),perf_counter()-at
    except (ValueError,ArithmeticError,AssertionError) as e:return tag,type(e).__name__,str(e)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('objective');p.add_argument('rev',type=int)
    p.add_argument('lo',type=float);p.add_argument('hi',type=float);p.add_argument('--depth',type=int,default=3)
    p.add_argument('--codes',nargs='*');p.add_argument('--floor',type=float,nargs=2);p.add_argument('--degree',type=int,default=7)
    p.add_argument('--grid',type=int,default=57);p.add_argument('--jobs',type=int,default=2);a=p.parse_args()
    codes=[''.join(v) for v in product('01',repeat=a.depth)] if a.codes is None else a.codes
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(work,(c,a.chart,a.objective,a.rev,a.lo,a.hi,a.floor,a.degree,a.grid)) for c in codes]):print(f.result(),flush=True)
