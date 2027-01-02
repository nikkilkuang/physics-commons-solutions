"""Run a pivot frontier and continue its retained boxes in reproducible batches."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import json
import os
import subprocess
from time import perf_counter

import numpy as np
from flint import arb

from ambient import bounds
from flat_support import DATA

BIN=DATA.parent.parent/'.build'/'pivot'/'batch_v2'


def inputs(folder, radius):
    inp,pack=folder/'input.txt',folder/'packets.txt'
    if not radius:return inp,pack
    md=json.loads((folder/'domain.json').read_text())
    assert md['dimension']==10 and not md['global_min']
    target=folder/f'tube_{radius}'
    target.mkdir(exist_ok=True)
    f=arb(radius)/1000
    co=(f/arb(2).sqrt()).cosh()
    assert arb(39)/32/co>arb(19)/16
    assert arb(151)/128/co.sqrt()>arb(3).sqrt()*arb(19)/32
    lim=bounds(6+(arb(4)+arb(19)/25)/co)[0]
    raw=inp.read_text().split('\n',1)
    new=raw[0]+f' {lim:.17g}\n'+raw[1]
    tin=target/f'input.{os.getpid()}.tmp'
    tin.write_text(new);tin.replace(target/'input.txt')
    with pack.open() as src:
        n,x,y=src.readline().split()
        offset=[bounds(arb(float(t))-m*f**4/24)[0] for t,m in zip((x,y),(399,149))]
        tpack=target/f'packets.{os.getpid()}.tmp'
        with tpack.open('w') as out:
            out.write(f'{n} {offset[0]:.17g} {offset[1]:.17g}\n')
            for line in src:out.write(line)
        tpack.replace(target/'packets.txt')
    return target/'input.txt',target/'packets.txt'


def checked_run(inp, pack, table, source, first, stop, depth, cap, dest, sample, exe):
    rec=dest.with_suffix('.json')
    if rec.exists():return json.loads(rec.read_text())
    cmd=list(map(str,[exe,inp,pack,table,source,first,stop,depth,cap,dest,sample]))
    start=perf_counter()
    with dest.with_suffix('.log').open('w') as log:
        p=subprocess.run(cmd,stdout=log,stderr=log)
    seconds=perf_counter()-start
    if p.returncode:raise RuntimeError((p.returncode,dest))
    x=np.loadtxt(dest.with_suffix('.txt'),dtype=np.int64,ndmin=2)
    assert x.shape==(stop-first,12) and np.array_equal(x[:,0],np.arange(first,stop))
    assert np.array_equal(x[:-1,3],x[1:,2]) and x[0,2]==0
    assert np.all(2*x[:,4:].sum(1)-1==x[:,1])
    assert np.all(x[:,10:].sum(1)==x[:,3]-x[:,2])
    data=dict(first=first,stop=stop,nodes=int(sum(x[:,1])),open=int(x[-1,3]),depth=depth,cap=cap,
              leaves=x[:,4:].sum(0).tolist(),seconds=seconds,command=cmd)
    rec.write_text(json.dumps(data)+'\n')
    return data


def stage(folder, args):
    label=args.label
    dest=folder/label;dest.mkdir(exist_ok=True)
    inp,pack=inputs(folder,args.radius);table=folder.parent/'tangent_table.txt'
    meta=json.loads((folder/'domain.json').read_text());dim=meta['dimension']
    stride=2*(dim+1)*8
    if args.from_file is None:
        src='ROOT';n=1
    else:
        src=args.from_file
        assert src.stat().st_size%stride==0
        n=src.stat().st_size//stride
    first=max(0,args.start)
    stop=min(args.stop,n) if args.stop else n
    intervals=[(j,min(j+args.chunk,stop)) for j in range(first,stop,args.chunk)]
    def go(idx):
        a,b=idx
        stem=dest/f'{a:08d}_{b:08d}'
        return checked_run(inp,pack,table,src,a,b,args.depth,args.cap,stem,args.samples,args.exe)
    total=0;retained=0
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for f in as_completed([pool.submit(go,p) for p in intervals]):
            data=f.result();total+=data['nodes'];retained+=data['open']
            print(folder.name,data['first'],data['stop'],data['nodes'],data['open'],round(data['seconds'],2),flush=True)
    print('joined',len(intervals),total,retained,'of',n,'roots',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('label')
    p.add_argument('--from-file',type=Path);p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int)
    p.add_argument('--depth',type=int,default=9);p.add_argument('--cap',type=int,default=1000000)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--chunk',type=int,default=32)
    p.add_argument('--radius',type=int,default=0);p.add_argument('--samples',type=int,default=40)
    p.add_argument('--exe',type=Path,default=BIN)
    a=p.parse_args();stage(a.folder,a)
