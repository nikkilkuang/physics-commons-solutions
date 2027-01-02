"""Recheck surviving three-parameter boxes with a finer ambient Hessian."""
import argparse
import gzip
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

from ambient import certificate
from binary_derivatives import interval
from binary_local_cover import DATA,MODELS,setup
from ewald import energy
from optimize import value_grad


def finish(src, vector, area):
    z=json.load(gzip.open(src,'rt'));unresolved=[r for r in z['records'] if r[1]=='open']
    if not unresolved:return None
    c=setup(z['family'],z['chart'])[0]
    span=np.array([r[2:] for r in unresolved]);lo=span[:,0].min(axis=0);hi=span[:,1].max(axis=0)
    from three_directional import propose,check
    S,ev,grad=propose(c,lo,hi)
    d=check(c,lo,hi,S,vc=vector,rc=area)
    out=dict(patch=src.name,region=[lo.tolist(),hi.tolist()],paths=[r[0] for r in unresolved],
             numeric_eigenvalue=ev,normal_gradient_norm=grad,certificate=d)
    print(src.name,len(unresolved),out['region'],ev,grad,d['interval'],flush=True)
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--vector',type=float,default=16);p.add_argument('--area',type=float,default=7)
    p.add_argument('--patch',nargs='*');p.add_argument('--out',type=Path,default=DATA/'three_fine_leaves.json');a=p.parse_args();ctx.prec=150
    paths=[MODELS/p for p in a.patch] if a.patch else sorted(MODELS.glob('*.gz'));rows=[]
    for path in paths:
        rec=finish(path,a.vector,a.area)
        if rec is not None:rows.append(rec)
    a.out.write_text(json.dumps(rows,separators=(',',':'))+'\n')
