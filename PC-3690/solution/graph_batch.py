"""Certify every proposed terminal-pair witness and check the closed systole partition."""
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from pathlib import Path
import argparse,json
from time import perf_counter
from flint import ctx
from flat_support import DATA
from graph_certificate import cert

def certify(args):
    path,target,mesh,pieces=args;ctx.prec=180
    z=json.loads(path.read_text());t=perf_counter()
    r=cert(z,mesh,pieces);r.update(proposal=path.name,seconds=perf_counter()-t)
    (target/path.name).write_text(json.dumps(r,separators=(',',':'))+'\n')
    return path.name,r['minimum'],r['seconds']

def census(source,target):
    rows=[]
    for obj,goal in [('E3',68.831070127),('Wilson',26.231529092)]:
        for side in (0,1):
            cells=[]
            for p in source.glob(f'{obj}_{side}_*.json'):
                z=json.loads(p.read_text());r=json.loads((target/p.name).read_text())
                assert z['obj']==obj and z['orientation']==side and len(r['signs'])==4
                cells.append((Q(str(z['lo'])),Q(str(z['hi'])),p.name,r['minimum']))
            at=Q(39,32)
            for lo,hi,p,b in sorted(cells):
                assert lo==at and hi>lo and b>goal,(p,lo,hi,b)
                at=hi
            assert at==Q(21,16)
            rows.append(dict(obj=obj,side=side,cells=len(cells),minimum=min(z[-1] for z in cells)))
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=DATA/'graph_survey');p.add_argument('--target',type=Path,default=DATA/'graph_certificates')
    p.add_argument('--jobs',type=int,default=3);p.add_argument('--mesh',type=int,default=128);p.add_argument('--pieces',type=int,default=8)
    p.add_argument('--replay',action='store_true');a=p.parse_args();a.target.mkdir(exist_ok=True)
    if not a.replay:
        jobs=[(q,a.target,a.mesh,a.pieces) for q in a.source.glob('*.json') if not (a.target/q.name).exists()]
        with ProcessPoolExecutor(a.jobs) as pool:
            for x in as_completed([pool.submit(certify,j) for j in jobs]):print(x.result(),flush=True)
    z=census(a.source,a.target);print(z,flush=True)
    (a.target/'census.json').write_text(json.dumps(z,indent=2)+'\n')
