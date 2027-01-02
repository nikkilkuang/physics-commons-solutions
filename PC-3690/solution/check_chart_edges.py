"""Independent Arb enclosures on the strict comparison leaves nearest each target."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
from pathlib import Path

import numpy as np
from flint import arb

from check_four import TARGET, direct, region, split
from flat_support import DATA
from four_cover import get


def run(task):
    dim,i,j=task
    tag='five' if dim==5 else 'four'
    file=DATA/(tag+'_covers')/f'chart_{i:02d}_{j:02d}_root.json.gz'
    with gzip.open(file,'rt') as src:
        tree=json.load(src)
    vals=[z for z in tree['leaves'] if z[1]=='value']
    if not vals:
        return dict(family=i,chart=j,leaves=[])
    selected={min(vals,key=lambda v:v[2+s])[0] for s in (0,1)}
    model=get(i,j,dim)
    result=[]
    for code in sorted(selected):
        lo,hi=region(model,code);stack=[(lo,hi,0)];cert=[];deep=0
        while stack:
            l,h,d=stack.pop();lb=direct(model,l,h)
            if all(arb(x)>t for x,t in zip(lb,TARGET)):
                cert.append(lb);deep=max(deep,d);continue
            if d>=11:
                raise ArithmeticError((dim,i,j,code,d,lb))
            stack.extend((u,v,d+1) for u,v in split(model,l,h))
        result.append(dict(code=code,subboxes=len(cert),depth=deep,lower=np.min(cert,axis=0).tolist()))
    return dict(family=i,chart=j,leaves=result)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--dim',type=int,choices=[4,5],default=5)
    ap.add_argument('--jobs',type=int,default=2);ap.add_argument('--out',type=Path)
    a=ap.parse_args();tag='five' if a.dim==5 else 'four'
    census=json.loads((DATA/(tag+'_comparison_check.json')).read_text())
    tasks=[(a.dim,r['family'],r['chart']) for r in census['records']]
    rows=[]
    with ProcessPoolExecutor(a.jobs) as pool:
        for row in pool.map(run,tasks):
            print(row['family'],row['chart'],[(r['subboxes'],r['depth']) for r in row['leaves']],flush=True)
            rows.append(row)
    (a.out or DATA/(tag+'_edge_check.json')).write_text(json.dumps(rows,indent=2)+'\n')
