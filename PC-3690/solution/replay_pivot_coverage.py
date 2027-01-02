"""Recompile all four fixed-locus certificate drivers and compare their full regenerated frontiers."""
import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
import filecmp
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from pivot_chart import OUT


ROOT=OUT.parents[2]
BUILD=ROOT/'.build'/'pivot_replay'
FLAGS={'certify':[], 'phase_cert':['PIVOT_GEOM','PIVOT_MIX'], 'batch_v2':['PIVOT_GEOM','PIVOT_MIX'],
       'batch_resume':['PIVOT_GEOM','PIVOT_MIX','PIVOT_RESUME'],
       'batch_rational':['PIVOT_GEOM','PIVOT_MIX','PIVOT_RESUME','PIVOT_RATIONAL'],
       'batch_vertices':['PIVOT_GEOM','PIVOT_MIX','PIVOT_RESUME','PIVOT_RATIONAL','PIVOT_ALL_VERTICES']}


def compile(exe):
    BUILD.mkdir(parents=True,exist_ok=True)
    src=ROOT/'solution'/('pivot_batch.cpp' if exe.startswith('batch') else 'pivot_cover.cpp')
    cmd=[str(ROOT/'.build/compiler/ziglang/zig'),'c++','-std=c++17','-O3','-UNDEBUG','-ffp-contract=off','-DPIVOT_CERTIFY',*['-D'+f for f in FLAGS[exe]],str(src),'-o',str(BUILD/exe)]
    subprocess.run(cmd,check=True)


def replay(path):
    original=json.loads(path.read_text());cmd=original['command'].copy()
    exe=Path(cmd[0]).name
    cmd[0]=str(BUILD/exe)
    with TemporaryDirectory(dir=BUILD,prefix='rect-') as temp:
        temp=Path(temp)
        if exe.startswith('batch'):
            new=temp/'replayed';old=Path(cmd[9]);cmd[9]=str(new)
        else:
            new=temp/'samples';old=Path(cmd[5]);cmd[5]=str(new)
        run=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True)
        assert run.stdout==path.with_suffix('.log').read_bytes(),path
        if exe.startswith('batch'):
            for ext in ('.txt','.bin','.samples'):
                assert filecmp.cmp(new.with_suffix(ext),old.with_suffix(ext),shallow=False),(path,ext)
        else:assert filecmp.cmp(new,old,shallow=False),path
    return original['nodes']


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dim',type=int);p.add_argument('--radius',type=int,default=0)
    p.add_argument('--jobs',type=int,default=4);p.add_argument('--build',action='store_true')
    a=p.parse_args()
    if a.build:
        for n in FLAGS:compile(n)
    census=json.loads((OUT/f'census_{a.dim}_{a.radius}.json').read_text())
    cases=[Path(f) for z in census['closed'] if z['nodes'] for f in z['files']]
    assert len(cases)==len(set(cases))
    total=0;done=0
    with ThreadPoolExecutor(a.jobs) as pool:
        fut={pool.submit(replay,f):f for f in cases}
        for res in as_completed(fut):
            total+=res.result();done+=1
            if done%40==0:print(done,len(cases),total,flush=True)
    assert total==census['nodes']
    z=dict(dimension=a.dim,radius=a.radius,closed_charts=len(census['closed']),total_nodes=total,matching_records=done)
    (OUT/f'full_replay_{a.dim}_{a.radius}.json').write_text(json.dumps(z)+'\n');print(z,flush=True)
