"""Check or regenerate both degree-40 catalogues and their involution exclusions."""
from collections import Counter
from pathlib import Path
from subprocess import run
from tempfile import NamedTemporaryFile
import argparse
import json
import os
import shutil
import sys

ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'search/forty_gluings'
sys.path.insert(0,str(ROOT/'search/small_degree'))
from geometry_export import records

def call(*cmd,file=None,env=None):
    if file is None:run(cmd,cwd=ROOT,env=env,check=True)
    else:
        with file.open('w') as f:run(cmd,stdout=f,cwd=ROOT,env=env,check=True)

def build():
    env=os.environ.copy()
    env.update(ZIG_GLOBAL_CACHE_DIR=str(ROOT/'.software/zigcache'),
               ZIG_LOCAL_CACHE_DIR=str(ROOT/'.software/zig-local'))
    cxx=shutil.which('c++');cc=[cxx] if cxx else [ROOT/'.software/zigstore/ziglang/zig','c++']
    for name in ('fast_mates','partition_audit'):
        call(*cc,'-std=c++17','-O3','-UNDEBUG',BASE/(name+'.cpp'),'-o',BASE/name,env=env)

def complete(jobs):
    build()
    gap=ROOT/'.software/gapsite/gap'
    with NamedTemporaryFile('w',suffix='.g',dir=BASE) as inp:
        print('DEGREES:=[40];; Read("search/small_degree/export.g");',file=inp,flush=True)
        call(gap/'gap','-l',gap,'-A','-q','-T',inp.name)
    call(sys.executable,BASE/'catalogue.py',str(jobs),'--rerun',file=BASE/'product-progress.txt')
    call(sys.executable,BASE/'partition_batches.py',str(jobs),'--rerun',file=BASE/'partition-progress.txt')
    call(sys.executable,BASE/'involution_check.py',file=BASE/'involution-orders.txt')
    with NamedTemporaryFile('w',suffix='.g',dir=BASE) as inp:
        print('SizeScreen([4096,100]);; Read("search/forty_gluings/generation.g");',file=inp)
        cases=[]
        for f in sorted((BASE/'batches').glob('*.txt')):
            for n,i,order,actions in records(f):
                if len(actions)>=3:cases.append((i,order,actions[0]))
        for i,order,a in sorted(cases):
            data=[[x+1 for x in p] for p in a]
            print(f'GenerationTest({i},{order},{json.dumps(data)});',file=inp)
        print('QUIT;',file=inp,flush=True)
        call(gap/'gap','-l',gap,'-A','-q','-T',inp.name,file=BASE/'generation.txt')

def check():
    total=Counter();multiple=set();number=0
    for first in range(1,315843,300):
        end=min(first+299,315842)
        path=BASE/'batches'/f'{first:06d}.txt'
        lengths={i:1 for i in range(first,end+1)}
        for n,i,order,a in records(path):
            assert n==40 and i in lengths and lengths[i]==1 and len(a)>1
            assert all(sorted(p)==list(range(40)) for g in a for p in g)
            lengths[i]=len(a)
            if len(a)>2:multiple.add(i)
        rows={int(i):int(m) for i,m in (s.split() for s in (BASE/'partitions'/path.name).read_text().splitlines())}
        assert rows==lengths
        count=Counter(rows.values())
        words=path.with_suffix('.log').read_text().split()
        assert words[:3]==['groups',str(end-first+1),'multiplicities']
        assert count==Counter({int(k):int(v) for k,v in (s.split('=') for s in words[3:])})
        total.update(count);number+=1
    gap={int(s.split()[0]):s.split() for s in (BASE/'generation.txt').read_text().splitlines()}
    assert set(gap)==multiple
    orders=(BASE/'involution-orders.txt').read_text().splitlines()
    direct={};ratios=Counter()
    for i,order,invol,sub in (map(int,s.split()) for s in orders[:-1]):
        assert i not in direct and invol>0 and sub<order and order%sub==0
        direct[i]=sub
        ratios[order//sub]+=1
        assert int(gap[i][1])==order
        if gap[i][2]=='generated':assert int(gap[i][3])==sub
        else:assert gap[i][2]=='abelian'
    assert set(direct)==multiple and number==1053
    assert total=={1:310507,2:5290,3:39,4:6}
    print('catalogue groups',sum(total.values()),'model-by-model equal sizes',sorted(total.items()))
    print('involution subgroup indices',sorted(ratios.items()),'full-group cases',ratios[1])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--full',action='store_true')
    p.add_argument('--jobs',type=int,default=6);args=p.parse_args()
    if args.full:complete(args.jobs)
    check()
