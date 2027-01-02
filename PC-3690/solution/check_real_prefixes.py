"""Replay each saved triangular-chart prefix with its own list of D witnesses."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import chain,product
import json

from flint import ctx
from flat_support import DATA
from four_charts import missing
from real_block_charts import factor_file
from check_real_blocks import check_task,verify_family


def join(parts,depth):
    assert {v['prefix'] for v in parts}=={''.join(t) for t in product('01',repeat=depth)}
    cert=parts[0]['coordinate_bounds'];i=parts[0]['family'];j=parts[0]['chart'];c=Counter()
    for z in parts:
        assert z['family']==i and z['chart']==j and z['coordinate_bounds']==cert
        assert z['nodes']==2*sum(z['counts'].values())-1
        c.update(z['counts'])
    values=[z['minimum_recorded'] for z in parts if z['minimum_recorded']]
    return dict(family=i,chart=j,nodes=sum(z['nodes'] for z in parts)+2**depth-1,
                counts=dict(c),centers=sum(z['centers'] for z in parts),coordinate_bounds=cert,
                minimum_recorded=list(map(min,zip(*values))) if values else [],
                maximum_D_squared=max(z['maximum_D_squared'] for z in parts),
                alternate=list(chain.from_iterable(z['alternate'] for z in parts)),prefix_count=len(parts))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,default=10);p.add_argument('--depth',type=int,default=4)
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--limit',type=int);p.add_argument('--complete',action='store_true')
    a=p.parse_args();ctx.prec=150;d=a.dim
    fdir=DATA/f'real_covers_{d}';pdir=DATA/f'real_prefix_check_{d}';pdir.mkdir(exist_ok=True)
    final=DATA/f'real_check_{d}';final.mkdir(exist_ok=True)
    jobs=[];charts=[];miss=0
    for i,(row,cat) in enumerate(zip(json.loads(factor_file(d).read_text()),missing(d),strict=True)):
        verify_family(row,cat)
        for j in row['representatives']:
            files=[]
            for bits in product('01',repeat=a.depth):
                b=''.join(bits);src=fdir/f'chart_{i:02d}_{j:02d}_{b}.json.gz';dest=pdir/f'{i}_{j}_{b}.json'
                files.append(dest)
                if not src.exists():
                    miss+=1;continue
                if not dest.exists():jobs.append((d,i,j,row,fdir,1,b))
            charts.append((i,j,files))
    if a.complete and miss:raise ValueError(f'{miss} production files missing')
    if a.limit is not None:jobs=jobs[:a.limit]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(check_task,t) for t in jobs]):
            z=f.result();key=f"{z['family']}_{z['chart']}_{z['prefix']}"
            out=pdir/(key+'.json');tmp=out.with_suffix('.part');tmp.write_text(json.dumps(z)+'\n');tmp.replace(out)
            print(key,z['nodes'],len(z['alternate']),flush=True)
    for i,j,files in charts:
        if all(f.exists() for f in files):
            z=join([json.loads(f.read_text()) for f in files],a.depth)
            (final/f'{i}_{j}.json').write_text(json.dumps(z)+'\n')
    print('completed',len(list(pdir.glob('*.json'))),'prefixes',len(list(final.glob('*.json'))),'charts',flush=True)
