"""Independent full 14 by 14 numerical Hessian checks at candidate critical forms."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json

import numpy as np
from optimize import FRAME, normal_eval
from ewald import examples

DATA=Path(__file__).parent/'data'
def analyze(arg):
    tag,name,h=arg
    h=np.array(h)
    root=np.linalg.cholesky(h).T
    z=np.zeros(14);area=4.6;vq=12.
    v,g,_=normal_eval(z,root,name,area,vq)
    mats=[]
    for eps in [0.0004,0.00016]:
        rows=[]
        for i in range(14):
            d=z.copy()
            d[i]=eps
            _,hi,_=normal_eval(d,root,name,area,vq)
            _,lo,_=normal_eval(-d,root,name,area,vq)
            rows.append((hi-lo)/(2*eps))
        m=np.array(rows)
        mats.append((m+m.T)/2)
    w=np.linalg.eigvalsh(mats[-1]);delta=np.linalg.norm(mats[-1]-mats[0],ord=2)
    return dict(tag=tag,objective=name,H=h.tolist(),value=v,gradnorm=np.linalg.norm(g),
                eigenvalues=w.tolist(),numerical_negative=int(sum(w<0)),step_change=delta)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('files',type=Path,nargs='*')
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--jobs',type=int,default=5)
    args=ap.parse_args()
    tasks={}
    for label,h in examples().items():
        for o in ['E3','Wilson']:
            tasks[(o,label)]=(label,o,h)
    strata={}
    for f in args.files:
        for line in f.read_text().splitlines():
            r=json.loads(line)
            key=(r['objective'],round(r['fine']['value'],5))
            if key not in strata or r['fine']['norm']<strata[key]['fine']['norm']:
                strata[key]=r
    for key,r in strata.items():
        tasks[key]=(r['id']+'/trial'+str(r['trial']),r['objective'],r['H'])
    with ProcessPoolExecutor(args.jobs) as pool,args.out.open('w',buffering=1) as out:
        for r in pool.map(analyze,tasks.values()):
            out.write(json.dumps(r)+'\n')
