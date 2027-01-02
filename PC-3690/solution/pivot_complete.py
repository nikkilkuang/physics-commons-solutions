"""Join chart frontiers and re-evaluate retained boxes with local packets."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import json

import numpy as np

from flat_support import DATA
from pivot_chart import OUT
from pivot_fronts import BIN, checked_run, inputs
from pivot_production import prepare
from real_block_charts import factor_file


def solve_chart(job):
    dim,fam,j,radius,a=job
    folder=OUT/f'{dim}_{fam}_{j}_all_cert'
    summary=folder/f'completion_{radius}.json'
    if summary.exists():
        old=json.loads(summary.read_text())
        if old['open']==0:return old
    region=folder/f'fronts_{radius}'
    region.mkdir(exist_ok=True)
    if (folder/'empty.json').exists():
        row=dict(dim=dim,fam=fam,chart=j,radius=radius,open=0,records=[],empty=True,inputs=[])
        summary.write_text(json.dumps(row)+'\n');return row
    if not (folder/'charges.npz').exists():
        prepare(dim,fam,j,'','cert',100,8,5.75,2.5,[],True)
    table=OUT/'tangent_table.txt';files=[];data_inputs=[];pending=[]
    primary=next(folder.glob('d*_primary.json'),None)
    if radius==0 and primary is not None and json.loads(primary.read_text())['open']==0:
        row=dict(dim=dim,fam=fam,chart=j,radius=radius,open=0,records=[str(primary)],inputs=[str(folder)],empty=False)
        summary.write_text(json.dumps(row)+'\n');return row
    # The first pass records actual outer rectangles whenever a strict test has yet to succeed.
    inp,pack=inputs(folder,radius);data_inputs.append(str(folder))
    def part(source,first,stop,depth,cap,prefix,inp,pack):
        rec=checked_run(inp,pack,table,source,first,stop,depth,cap,prefix,100,BIN)
        files.append(str(prefix.with_suffix('.json')))
        return rec
    coarse=region/'coarse'
    row=part('ROOT',0,1,7 if dim==8 else 8,2000,coarse,inp,pack)
    for first in range(0,row['open'],4):
        stop=min(row['open'],first+4);stem=region/f'p{first:04d}'
        r=part(coarse.with_suffix('.bin'),first,stop,32,min(a.cap,400000),stem,inp,pack)
        if r['open']:pending.append((stem,r['open']))
    for cycle in range(a.cycles):
        if not pending:break
        addition=[f.with_suffix('.samples') for f,n in pending if f.with_suffix('.samples').stat().st_size]
        tag=f'bank{radius}_{cycle}'
        ref=OUT/f'{dim}_{fam}_{j}_all_{tag}'
        if not (ref/'charges.npz').exists():
            # Balanced samples from the still open coarse regions.
            picks=[]
            for file in addition:
                z=np.loadtxt(file,ndmin=2)
                picks.extend(z[np.linspace(0,len(z)-1,min(len(z),16),dtype=int)])
            picks=np.array(picks)
            if len(picks)>400:picks=picks[np.linspace(0,len(picks)-1,400,dtype=int)]
            add=region/f'points{cycle}.txt'
            np.savetxt(add,picks)
            prepare(dim,fam,j,'',tag,96,14+4*cycle,6.5,min(3.4,2.85+.2*cycle),[add],True)
        inp,pack=inputs(ref,radius);data_inputs.append(str(ref))
        nxt=[]
        for old,count in pending:
            stride=(dim+1)*16
            # A dyadic node limit can leave a few substantially broader sibling boxes.
            assert old.with_suffix('.bin').stat().st_size==count*stride
            for first in range(0,count,5000):
                stop=min(count,first+5000);dest=region/f'{old.name}r{cycle}_{first}'
                z=part(old.with_suffix('.bin'),first,stop,25,min(a.cap,80000),dest,inp,pack)
                if z['open']:nxt.append((dest,z['open']))
        pending=nxt
    r=dict(dim=dim,fam=fam,chart=j,radius=radius,open=sum(n for f,n in pending),
           records=files,inputs=data_inputs,empty=False,frontier=[str(f.with_suffix('.bin')) for f,n in pending])
    summary.write_text(json.dumps(r)+'\n')
    return r


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dim',type=int,choices=(8,10))
    p.add_argument('--families',type=int,nargs='+');p.add_argument('--charts',type=int,nargs='+')
    p.add_argument('--radius',type=int,default=0);p.add_argument('--cap',type=int,default=300000)
    p.add_argument('--cycles',type=int,default=2);p.add_argument('--jobs',type=int,default=2);a=p.parse_args()
    src=json.loads(factor_file(a.dim).read_text())
    jobs=[(a.dim,f,j,a.radius,a) for f,r in enumerate(src) if a.families is None or f in a.families
          for j in r['representatives'] if a.charts is None or j in a.charts]
    # Start hard jobs promptly. The other charts are individually resumable.
    jobs.sort(key=lambda x: ((x[2] in (21,35,38,0,1,3,5,7)), x[2]),reverse=True)
    # The flint and matplotlib-dependent packet construction runs in separate processes.
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for future in as_completed([pool.submit(solve_chart,j) for j in jobs]):
            r=future.result();print(r['dim'],r['fam'],r['chart'],len(r['records']),r['open'],flush=True)
