"""Assemble pure binary and ternary minimum-plane certificates in separate jobs."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter
from flat_support import DATA
from plane_shape_check import apply


def run(task):
    f,d,loss,den,cap,out=task
    z=json.loads(f.read_text())
    dest=out/f'{f.stem}_d{d}.json'
    goal=F(str(z['parts'][d-2]))-loss
    if dest.exists():
        old=json.loads(dest.read_text())
        if old.get('version')==2 and old.get('goal')==str(goal) and old.get('table_grid')==den and all('open' not in r for r in old['orders']):
            return dest.name,'already covered'
    t=perf_counter();res=apply(z,d,goal,den,cap)
    res.update(source=f.name,seconds=perf_counter()-t)
    dest.write_text(json.dumps(res)+'\n')
    return dest.name,[r['index'] for r in res['orders'] if 'open' in r],sum(r['nodes'] for r in res['orders']),res['seconds']


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('files',type=Path,nargs='+');ap.add_argument('--dimensions',type=int,nargs='+',default=[2,3])
    ap.add_argument('--loss',type=F,nargs=2,default=[F(5,100),F(7,100)])
    ap.add_argument('--den',type=int,default=512);ap.add_argument('--cap',type=int,default=400000)
    ap.add_argument('--jobs',type=int,default=3);ap.add_argument('--out',type=Path,default=DATA/'plane_shape_covers')
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    tasks=[(f,d,a.loss[d-2],a.den,a.cap,a.out) for f in a.files for d in a.dimensions]
    with ProcessPoolExecutor(a.jobs) as p:
        for t in as_completed([p.submit(run,task) for task in tasks]):
            print('FINISHED',t.result(),flush=True)
