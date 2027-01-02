"""Complete unresolved marked-line bins using the same fitted witness at separate verification goals."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
from time import perf_counter

from flint import ctx
from audit_quotient_heat import case as audit_one
from quotient_heat import MarkedSection, OUT
from quotient_heat_cover import targets
from quotient_heat_loss import LossProof


def read(path):
    return json.loads(path.read_text())


def save(path, data):
    tmp=path.with_suffix('.partial')
    tmp.write_text(json.dumps(data,separators=(',',':'))+'\n')
    tmp.replace(path)


def repair(path):
    ctx.prec=164
    raw=read(path)
    obj,o,i,*_=path.stem.split('_')
    floor=26.044 if obj=='Wilson' else 68.31
    preferred=targets(int(i),obj)
    primary=OUT/'cover'/path.name
    alternate=OUT/'repairs'/path.name
    if raw.get('verified'):
        src=primary
    elif alternate.exists() and read(alternate).get('verified'):
        src=alternate
    else:
        src=alternate
        start=perf_counter()
        primary_errors=[]
        for old in raw['attempts']:
            spec=old['parameters']
            if 'marked' not in old['message']:
                continue
            m=MarkedSection(obj,int(o),spec['lo'],spec['hi'],spec['other'],
                            spec['heat'],spec['order'],spec['mixed'],spec['section'],spec['scales'])
            z=m.fit(spec['step'],spec['sub'],spec['margin'],spec['goal'])
            if 'error' in z:continue
            z['parameters']=spec
            for goal in dict.fromkeys([max(floor,preferred-.025),floor]):
                try:
                    proof=LossProof(z).run_losses(goal,.000045,12)
                except (ArithmeticError,AssertionError) as exc:
                    primary_errors.append(str(exc));continue
                data=dict(witness=z,certificate=proof,verified=True,attempts=primary_errors,seconds=perf_counter()-start)
                save(src,data)
                break
            if src.exists() and read(src).get('verified'):
                break
        else:
            return path.name,'primary open',primary_errors
    data=read(src)
    dest=OUT/'audit'/path.name
    if dest.exists():
        audit=read(dest)
        if audit['lower']>floor and audit['parameters']==data['witness']['parameters'] and audit['witness']==data['witness']['coefficients']:
            return path.name,'both saved',min(data['certificate']['lower'],audit['lower'])
    for depth,goal in [(10,None),(12,max(floor,preferred-.025)),(13,floor)]:
        outcome=audit_one((src,goal,.00004,depth,False))
        if outcome[1]!='open':
            return path.name,'both',min(data['certificate']['lower'],outcome[1])
    return path.name,'audit open',outcome


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--bin',type=int,nargs='*')
    p.add_argument('--objective',choices=['Wilson','E3'])
    a=p.parse_args()
    (OUT/'repairs').mkdir(parents=True,exist_ok=True)
    files=[f for f in sorted((OUT/'cover').glob('*.json')) if (a.objective is None or f.stem.startswith(a.objective)) and (not a.bin or int(f.stem.split('_')[2]) in a.bin)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for ft in as_completed([pool.submit(repair,f) for f in files]):
            print('repair',*ft.result(),flush=True)
