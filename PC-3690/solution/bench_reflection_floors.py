"""Time the transported floor on identical retained inputs of the unresolved chart."""
import json
from pathlib import Path

import numpy as np

from pivot_chart import OUT,base,metric_proxy
from pivot_fronts import checked_run
from pivot_replay_build import TARGET


def run():
    import itertools
    root=OUT/'10_0_13_all_cert';dst=root/'floor_pilot';dst.mkdir(exist_ok=True)
    choices=[]
    for f in (root/'vertices_300').glob('*.json'):
        d=json.loads(f.read_text())
        if d['open']>=2 and f.name.startswith('coarsec0_00000'):
            choices.append((d['nodes']/max(d['stop']-d['first'],1),str(f.with_suffix('.bin')),d['open']))
    choices.sort(reverse=True);assert choices
    raw=list(itertools.product(range(-2,3),repeat=5));P=np.array([v for v in raw if any(v) and next(t for t in v if t)>0])
    m=base(10,0,13);rec=[]
    for k,(_,src,n) in enumerate(choices[:8]):
        i=n//2;box=np.memmap(src,'<f8','r',shape=(n,2,11))[i]
        H=metric_proxy(m,box.mean(0));invars=[]
        for h in (H,np.linalg.inv(H)):
            q=np.sum((P@h)*P,axis=1);v=P[np.argsort(q)[:40]];h2=v@h@v.T
            areas=h2.diagonal()[:,None]*h2.diagonal()[None,:]-h2*h2
            invars.append([q.min(),np.sqrt(areas[areas>1.e-5].min())])
        jobs=[]
        for name in ['center300','floors300']:
            ip=OUT/f'10_0_13_all_{name}'/'tube_300'
            z=checked_run(ip/'input.txt',ip/'packets.txt',OUT/'tangent_table.txt',Path(src),i,min(n,i+8),
                          26,14000,dst/f'{k}_{name}',0,TARGET/'batch_vertices')
            jobs.append([z['nodes'],z['open'],z['seconds']])
        rec.append(dict(source=src,index=i,midpoint=invars,runs=jobs))
        print(k,invars,jobs,flush=True)
    (dst/'bench.json').write_text(json.dumps(rec)+'\n')


if __name__=='__main__':run()
