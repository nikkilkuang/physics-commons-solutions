"""Energy upper bounds using stationary and nonnegative second variations of the original objective."""
import argparse,json
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import ctx
from polar_heat import Polar
from polar_boxes import fit
from flat_support import DATA


def ceiling(obj,o,l,h,b,degree,order,mixed):
    return Polar(obj,o,l,h,b,degree,order,mixed,local_ceiling=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('objective');a.add_argument('side',type=int);a.add_argument('lo',type=float)
    a.add_argument('--hi',type=float);a.add_argument('--other',type=float)
    a.add_argument('--degree',type=int,default=9);a.add_argument('--order',type=int,default=4);a.add_argument('--mixed',type=int,default=5)
    a.add_argument('--goal',type=float);a.add_argument('--out',type=Path);z=a.parse_args();t=perf_counter()
    m=ceiling(z.objective,z.side,z.lo,z.hi or z.lo,z.other or z.lo,z.degree,z.order,z.mixed)
    ans=m.fit(None,.24,5,margin=.008,limit=20000) if z.goal is None else fit(m,-z.goal)
    ans.update(ceiling=True,seconds=perf_counter()-t)
    print({k:v for k,v in ans.items() if k!='coeff'},flush=True)
    if z.out:z.out.write_text(json.dumps(ans)+'\n')
