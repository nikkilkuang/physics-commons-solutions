"""Restricted normal-coordinate search on the CARAT fixed-form spaces."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json

import numpy as np
from scipy.linalg import expm
from optimize import FRAME, integer_reduce, minimize, value_grad
from ewald import normalize

DATA=Path(__file__).parent/'data'


def fixed_frame(h,forms):
    root=np.linalg.cholesky(h).T
    inv=np.linalg.inv(root)
    phys=inv.T@forms@inv
    coords=np.einsum('aij,bij->ab',phys,FRAME)
    _,_,vt=np.linalg.svd(coords,full_matrices=False)
    return np.einsum('ab,bij->aij',vt[:len(forms)-1],FRAME)


def base_frame(row):
    h,u=integer_reduce(normalize(np.array(row['base'],float)))
    forms=u.T@np.array(row['forms'],float)@u
    frame=fixed_frame(h,forms)
    return h,forms,frame


def run(arg):
    index,tr,ob=arg
    row=json.loads((DATA/'strata_catalogue.json').read_text())[index]
    h,forms,frame=base_frame(row)
    if tr:
        rng=np.random.default_rng(np.random.SeedSequence([3690,189,index,tr]))
        x=rng.normal(size=len(frame))
        x*=rng.uniform(.3,1.4)/np.linalg.norm(x)
        v=np.linalg.cholesky(h).T
        h=v.T@expm(np.einsum('a,aij->ij',x,frame))@v
    rec={}
    for stage,area,vq,tol in [('coarse',3.15,8,3e-4),('fine',4.5,11.,1e-6)]:
        h,u=integer_reduce(h)
        forms=u.T@forms@u
        h,r=minimize(h,ob,area,vq,75,tol,fixed_frame(h,forms))
        rec[stage]=r
    return dict(id=row['id'],dim=row['dim'],trial=tr,objective=ob,H=h.tolist(),**rec)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--dim',type=int,default=14)
    ap.add_argument('--trials',type=int,default=3)
    ap.add_argument('--jobs',type=int,default=7)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    rows=json.loads((DATA/'strata_catalogue.json').read_text())
    tasks=[(i,s,o) for i,r in enumerate(rows) if 0<r['dim']<=args.dim
           for s in range(args.trials) for o in ['E3','Wilson']]
    with ProcessPoolExecutor(args.jobs) as pool,args.out.open('w',buffering=1) as f:
        for result in pool.map(run,tasks,chunksize=1):
            f.write(json.dumps(result)+'\n')
