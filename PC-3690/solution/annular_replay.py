"""Replay selected full-direction annuli, including zero-radius intervals."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path

from flat_support import DATA
from geodesic_outward import run


def case(path):
    folder=DATA/'annular'; check=folder/'checked'/path.name
    dest=folder/'outward'/path.name
    z=json.loads(path.read_text());a,b=z['annulus']
    if dest.exists():
        rec=json.loads(dest.read_text())
    else:
        rec=run(path,1024,256,22,max(2,round((b-a)*160)+1),check if check.exists() else None)
        dest.write_text(json.dumps(rec)+'\n')
    return path.name,rec['lower'],rec['nodes']


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',nargs='+',type=Path);p.add_argument('--jobs',type=int,default=2)
    a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(case,v) for v in a.file]):
            try:print(f.result(),flush=True)
            except (ArithmeticError,AssertionError) as e:print(type(e).__name__,e,flush=True)
