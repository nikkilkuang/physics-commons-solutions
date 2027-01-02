"""Finish a reflection chart with integer area tangents recentered inside each subtree."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import numpy as np

from pivot_chart import OUT
from pivot_fronts import checked_run, inputs
from pivot_resume import BASE
from pivot_recenter_input import export

EXE=BASE.with_name('batch_rational')


def stored(p):return json.loads(p.read_text())


def finish(j,radius,bank_name,workers,cycles):
    origin=OUT/f'10_0_{j}_all_cert'
    bank=OUT/(f'10_0_{j}_all_'+bank_name)
    if not (bank/'physical_charges.txt').exists():export(bank)
    table=OUT/'tangent_table.txt';ip,pk=inputs(bank,radius)
    dest=origin/f'rational_{radius}';dest.mkdir(exist_ok=True)
    root=(origin/f'fronts_{radius}'/'coarse').with_suffix('.json')
    if not root.exists():
        root=dest/'coarse.json';rq,rp=inputs(origin,radius)
        checked_run(rq,rp,table,'ROOT',0,1,8,2000,root.with_suffix(''),100,BASE)
    record=[root];front=[(root,stored(root)['open'])];stage=[]
    for k in range(cycles):
        if not any(n for _,n in front):break
        chunk=8 if k==0 else 6144
        group=[]
        for p,n in front:
            for i in range(0,n,chunk):
                target=dest/f'{p.stem}c{k}_{i:07d}'
                group.append((ip,pk,table,p.with_suffix('.bin'),i,min(i+chunk,n),27 if k==0 else 25,65000 if k==0 else 32000,target,64,EXE))
        current=[];nnode=0;nopen=0;done=0
        with ThreadPoolExecutor(workers) as pool:
            futures={pool.submit(checked_run,*args):args[8].with_suffix('.json') for args in group}
            for f in as_completed(futures):
                q=f.result();path=futures[f];record.append(path);nnode+=q['nodes'];nopen+=q['open'];done+=1
                if q['open']:current.append((path,q['open']))
                if done%20==0:print('chart',j,'stage',k,'records',done,len(group),'nodes',nnode,'retained',nopen,flush=True)
        stage.append(dict(stage=k,records=len(group),nodes=nnode,open=nopen));front=sorted(current)
        print('stage',j,stage[-1],flush=True)
        (dest/'progress.json').write_text(json.dumps(stage)+'\n')
    z=dict(dim=10,fam=0,chart=j,radius=radius,open=sum(n for _,n in front),records=list(map(str,record)),inputs=list(map(str,{origin,bank})),frontier=[str(p.with_suffix('.bin')) for p,n in front],stages=stage,empty=False)
    (origin/f'rational_completion_{radius}.json').write_text(json.dumps(z)+'\n');print('result',j,z['open'],len(record),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart',type=int);p.add_argument('--bank',default='cert');p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--cycles',type=int,default=8);p.add_argument('--radius',type=int,default=300);a=p.parse_args();finish(a.chart,a.radius,a.bank,a.jobs,a.cycles)
