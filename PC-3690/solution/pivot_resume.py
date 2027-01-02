"""Complete saved fixed-locus frontiers with an energy tangent on each resumed root."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace

import numpy as np

from pivot_chart import OUT
from pivot_fronts import checked_run, inputs
from pivot_production import prepare

EXE=OUT.parents[2]/'.build'/'pivot'/'batch_resume'
BASE=OUT.parents[2]/'.build'/'pivot'/'batch_v2'


def read(p):
    return json.loads(p.read_text())


def finish(dim,fam,j,radius,workers,cycles,points):
    src=OUT/f'{dim}_{fam}_{j}_all_cert'
    r=src/f'fronts_{radius}';r.mkdir(exist_ok=True)
    dst=src/f'resume_{radius}';dst.mkdir(exist_ok=True)
    summary=src/f'fast_completion_{radius}.json'
    if summary.exists() and read(summary)['open']==0:
        return read(summary)
    if radius:
        for direct in sorted((src/f'tube{radius}').glob('*.json')):
            rec=read(direct)
            if rec['command'][4]=='ROOT' and rec['open']==0:
                result=dict(dim=dim,fam=fam,chart=j,radius=radius,open=0,records=[str(direct)],inputs=[str(src)],frontier=[],empty=False)
                summary.write_text(json.dumps(result)+'\n')
                return result
    table=OUT/'tangent_table.txt';root=r/'coarse'
    inp,pack=inputs(src,radius)
    if not root.with_suffix('.json').exists():
        checked_run(inp,pack,table,'ROOT',0,1,7 if dim==8 else 8,2000,root,100,BASE)
    files=[root.with_suffix('.json')];refs=[str(src)];rem=[]
    count=read(files[0])['open']
    initial=[]
    for a in range(0,count,4):
        name=f'p{a:04d}'
        old=r/name
        if old.with_suffix('.json').exists():
            f=old.with_suffix('.json');files.append(f)
            if read(f)['open']:rem.append((f,read(f)['open']))
        else:
            # These can run in parallel with the older traversal because their destinations differ.
            initial.append((inp,pack,table,root.with_suffix('.bin'),a,min(count,a+4),32,300000,dst/name,80,EXE))

    def collect(jobs):
        pending=[]
        with ThreadPoolExecutor(workers) as pool:
            fut={pool.submit(checked_run,*args):args[8] for args in jobs}
            for finished in as_completed(fut):
                z=finished.result();f=fut[finished].with_suffix('.json');files.append(f)
                if z['open']:pending.append((f,z['open']))
        return sorted(pending)
    rem.extend(collect(initial));rem.sort()
    print('initial',dim,fam,j,radius,sum(n for _,n in rem),flush=True)
    for cycle in range(cycles):
        if not rem:break
        # Both old and new candidates pass independent charge and centering checks.
        old=OUT/f'{dim}_{fam}_{j}_all_bank{radius}_{cycle}'
        bank=old if (old/'charges.npz').exists() else OUT/f'{dim}_{fam}_{j}_all_fast{radius}_{cycle}'
        if not (bank/'charges.npz').exists():
            sampled=[]
            for file,n in rem:
                s=file.with_suffix('.samples')
                if s.stat().st_size:
                    t=np.loadtxt(s,ndmin=2)
                    sampled.extend(t[np.linspace(0,len(t)-1,min(len(t),40),dtype=int)])
            assert sampled
            t=np.array(sampled);t=t[np.linspace(0,len(t)-1,min(points,len(t)),dtype=int)]
            extra=dst/f'templates_{cycle}.txt';np.savetxt(extra,t)
            prepare(dim,fam,j,'',f'fast{radius}_{cycle}',100,16+4*cycle,6.75,min(3.5,3+.2*cycle),[extra],True)
        refs.append(str(bank));inp,pack=inputs(bank,radius)
        jobs=[]
        for f,n in rem:
            for a in range(0,n,4096):
                where=dst/f'{f.stem}z{cycle}_{a:07d}'
                jobs.append((inp,pack,table,f.with_suffix('.bin'),a,min(a+4096,n),25,60000,where,50,EXE))
        rem=collect(jobs)
        print('cycle',cycle,dim,fam,j,radius,len(jobs),sum(n for _,n in rem),flush=True)
    z=dict(dim=dim,fam=fam,chart=j,radius=radius,open=sum(n for _,n in rem),records=list(map(str,files)),inputs=refs,frontier=[str(f.with_suffix('.bin')) for f,n in rem],empty=False)
    summary.write_text(json.dumps(z)+'\n');return z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dim',type=int);p.add_argument('family',type=int);p.add_argument('charts',nargs='+',type=int)
    p.add_argument('--radius',type=int,default=0);p.add_argument('--jobs',type=int,default=3);p.add_argument('--cycles',type=int,default=3);p.add_argument('--points',type=int,default=400)
    p.add_argument('--chart-jobs',type=int,default=1)
    a=p.parse_args()
    def one_chart(j):
        z=finish(a.dim,a.family,j,a.radius,a.jobs,a.cycles,a.points)
        print('result',j,z['open'],len(z['records']),flush=True)
    if len(set(a.charts))!=len(a.charts):
        p.error('each chart must appear once')
    with ThreadPoolExecutor(a.chart_jobs) as pool:list(pool.map(one_chart,a.charts))
