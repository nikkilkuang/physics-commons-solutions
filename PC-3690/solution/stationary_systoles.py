"""Scalar heat certificates on the full comparison sublevel using at most first derivatives."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
import json

from check_polar_survey import verify_file
from flat_support import DATA
from polar_cover import one


GOALS={'E3':Q('68.83108'),'Wilson':Q('26.23154')}


def run(mode,level,action,jobs):
    label=['pointwise','stationary'][mode]
    data=DATA/(label+'_floor');data.mkdir(exist_ok=True)
    checked=DATA/(label+'_floor_check');checked.mkdir(exist_ok=True)
    if action=='generate':
        tasks=[(o,side,i/64,(i+1)/64,i/64,float(g),data,mode)
               for i in range(64,level) for o,g in GOALS.items() for side in (0,1)]
        with ProcessPoolExecutor(jobs) as pool:
            for f in as_completed([pool.submit(one,t) for t in tasks]):print(f.result(),flush=True)
        return
    source=[]
    for f in sorted(data.glob('*.json')):
        z=json.loads(f.read_text())['spec'];i=Q(str(z['lo']))*64
        if i>=level:continue
        assert i.denominator==1 and int(i)>=64
        assert Q(str(z['hi']))==(i+1)/64 and z['other']==z['lo']
        assert all(Q(str(x))==0 for x in z['coeff'][-(4-mode):])
        source.append((f,z))
    if action=='verify':
        with ProcessPoolExecutor(jobs) as pool:
            fs={pool.submit(verify_file,(f,GOALS[z['obj']])):f.name for f,z in source if not (checked/f.name).exists()}
            failures=[]
            for k in as_completed(fs):
                try:
                    r=k.result()
                except ArithmeticError as exc:
                    failures.append((fs[k],str(exc)))
                    print('unresolved',fs[k],str(exc),flush=True)
                    continue
                f=checked/fs[k];tmp=f.with_suffix('.part')
                tmp.write_text(json.dumps(r,separators=(',',':'))+'\n');tmp.replace(f)
                print(r['file'],r['value'],sum(z['radial'] for z in r['signs']),flush=True)
            if failures:raise ArithmeticError(failures)
        return
    rows=[json.loads((checked/f.name).read_text()) for f,z in source]
    import hashlib
    for (f,z),r in zip(source,rows,strict=True):
        assert r['source_sha256']==hashlib.sha256(f.read_bytes()).hexdigest()
    report={}
    for obj,g in GOALS.items():
        own=[r for r in rows if r['obj']==obj]
        for side in (0,1):
            by=sorted([r for r in own if r['orientation']==side],key=lambda z:Q(z['lo']))
            assert len(by)==level-64
            for i,r in enumerate(by,64):
                assert Q(r['lo'])==Q(i,64) and Q(r['other'])==Q(i,64) and Q(r['hi'])==Q(i+1,64)
                assert Q(r['value'])>g
        report[obj]=dict(files=len(own),least=min(r['value'] for r in own),
                         radial=sum(s['radial'] for r in own for s in r['signs']),
                         angular=sum(s['angular'] for r in own for s in r['signs']))
    result=dict(derivatives=mode,squared_floor=str(Q(level,64)),objectives=report)
    (DATA/f'{label}_systole_{level}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['generate','verify','report'])
    p.add_argument('--derivatives',default=1,choices=[0,1],type=int);p.add_argument('--level',type=int,default=76)
    p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    run(a.derivatives,a.level,a.action,a.jobs)
