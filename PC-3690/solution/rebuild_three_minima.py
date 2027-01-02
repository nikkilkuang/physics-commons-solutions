"""Regenerate one chart or the full dimension-three raw certificates in a separate directory."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import gzip
from itertools import product
import json
from pathlib import Path

from binary_local_cover import MODELS,PRE,precover,representatives
from binary_model_cover import patch
from close_three_leaves import finish
from cover_flat_minima import work


def read(p):
    with gzip.open(p,'rt') as stream:return json.load(stream)


def tasks(rows,fn,jobs):
    with ProcessPoolExecutor(jobs) as pool:
        for f in as_completed([pool.submit(fn,*row) for row in rows]):
            print(f.result(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,required=True);p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--stage',choices=['binary','flat','all'],default='all')
    p.add_argument('--patch-name');a=p.parse_args()
    if a.out.resolve() in (PRE.parent.resolve(),MODELS.resolve(),PRE.resolve()):
        p.error('choose a separate reproduction directory')
    a.out.mkdir(parents=True,exist_ok=True)
    pre=a.out/'pre';mods=a.out/'models';fl=a.out/'flats'
    if a.stage in ('binary','all'):
        reps=representatives()
        if a.patch_name:
            _,i,j,code=a.patch_name.split('.')[0].split('_')
            reps=[(int(i),int(j))]
        tasks([(i,j,pre) for i,j in reps if not (pre/f'chart_{i}_{j}.json.gz').exists()],precover,a.jobs)
        todo=[];names=[]
        for i,j in reps:
            r=read(pre/f'chart_{i}_{j}.json.gz')
            for path,kind,*v in r['leaves']:
                if kind!='patch':continue
                name=f'patch_{i}_{j}_{path}.json.gz'
                if a.patch_name and a.patch_name!=name:continue
                names.append(name)
                original=read(MODELS/name)
                ex=any(m.get('annulus') for m in original['models'])
                direct=any('directional' in z for _,_,z in original['negative'])
                todo.append((i,j,path,*v,ex,direct,mods))
        assert names
        tasks(todo,patch,a.jobs)
        remainder=[]
        for name in names:
            one=finish(mods/name,14,6)
            if one:
                assert one['certificate']['interval'][1]<0
                remainder.append(one)
        (a.out/'repairs.json').write_text(json.dumps(remainder,separators=(',',':'))+'\n')
    if a.stage in ('flat','all'):
        todo=[(i,''.join(b),2000000,56,69/64,fl,True,True)
              for i in range(8,16) for b in product('01',repeat=5)]
        tasks(todo,work,a.jobs)
