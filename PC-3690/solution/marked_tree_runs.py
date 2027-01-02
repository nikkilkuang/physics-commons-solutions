"""Time complete or node-capped subtrees at stratified marked-plane frontier indices."""
import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np
from pivot_chart import OUT


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--exe',type=Path,default=OUT.parents[2]/'.build'/'pivot'/'marked_tree_pilot')
    p.add_argument('--count',type=int,default=16);p.add_argument('--cap',type=int,default=36000)
    p.add_argument('--jobs',type=int,default=3);p.add_argument('--seed',type=int,default=369021)
    p.add_argument('--mask',type=int,default=12);p.add_argument('--rounds',type=int,default=20)
    p.add_argument('--split',type=int,default=3);p.add_argument('--period',type=int,default=2)
    p.add_argument('--linear',type=int,default=2);p.add_argument('--area',type=float,default=2.6)
    p.add_argument('--tolerance',type=float,default=.17);p.add_argument('--depth',type=int,default=62)
    a=p.parse_args();total,remainder=divmod(a.parent.stat().st_size,244);assert remainder==0 and a.count<=total
    a.out.mkdir(exist_ok=True,parents=True);rng=np.random.default_rng(a.seed)
    indices=[int(rng.integers(i*total//a.count,(i+1)*total//a.count)) for i in range(a.count)]
    def run(i):
        base=a.out/f'parent_{i:05d}'
        cmd=[a.exe,OUT/'14_0_0_least',a.parent,i,i+1,a.depth,a.cap,base,a.mask,a.rounds,1,a.split,a.period,1,a.linear,a.area,a.tolerance]
        cmd=list(map(str,cmd));start=perf_counter()
        text=subprocess.check_output(cmd,text=True);seconds=perf_counter()-start
        row=np.loadtxt(base.with_suffix('.tsv'),dtype=np.int64,ndmin=2)[0]
        assert row[0]==i and row[1]==2*sum(row[6:])-1 and row[-1]*244==base.with_suffix('.bin').stat().st_size
        return dict(index=i,nodes=int(row[1]),open=int(row[-1]),deepest=int(row[3]),seconds=seconds,command=cmd,summary=text.strip())
    rows=[]
    with ThreadPoolExecutor(a.jobs) as ex:
        for f in as_completed([ex.submit(run,i) for i in indices]):
            r=f.result();rows.append(r);print(r['index'],r['nodes'],r['open'],round(r['seconds'],3),flush=True)
            (a.out/'records.json').write_text(json.dumps(sorted(rows,key=lambda z:z['index']))+'\n')
    print('totals',len(rows),sum(r['open']==0 for r in rows),sum(r['nodes'] for r in rows),sum(r['seconds'] for r in rows),flush=True)
