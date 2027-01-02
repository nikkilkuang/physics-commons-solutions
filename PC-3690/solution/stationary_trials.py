"""Fit only first-variation certificates for the two PC-003690 objectives."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
from time import perf_counter

from local_minimum_bound import Proposal

OUT=Path(__file__).parent/'data'/'stationary_trials'

def one(args):
    obj,side,l,h,opp,n,d,k=args
    start=perf_counter()
    try:
        proposal=Proposal(obj,side,l,h,n,d,k,opp)
        result=proposal.solve(margin=.001,required=.125,stationary_only=True)
        assert not any(result['coefficients'][-3:])
        p=OUT/f'{obj}_{side}_{l}_{h}_{opp}_{n}_{d}_{k}.json'
        p.write_text(json.dumps(result)+'\n')
        return args,True,result['minimum_grid_constant'],perf_counter()-start
    except ArithmeticError as ex:
        return args,False,str(ex),perf_counter()-start

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--intervals',type=float,nargs='+',required=True)
    p.add_argument('--width',type=float,default=1/64)
    p.add_argument('--other',type=float,default=0)
    p.add_argument('--degree',type=int,default=7)
    p.add_argument('--radial-derivative',type=int,default=3)
    p.add_argument('--projection',type=int,default=-1)
    p.add_argument('--jobs',type=int,default=2)
    a=p.parse_args()
    OUT.mkdir(exist_ok=True)
    jobs=[(obj,side,l,l+a.width,max(a.other,l),a.degree,a.radial_derivative,a.projection) for l in a.intervals for obj in ['Wilson','E3'] for side in (0,1)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(one,z) for z in jobs]):print(f.result(),flush=True)
