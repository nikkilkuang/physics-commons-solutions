"""Compare convex heat supports on the same retained parents as the original traversal."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np

from marked_production import DATA,DOMAIN,TARGET,digest


def setup(table):
    sources=table/'chart'
    sources.mkdir(exist_ok=True,parents=True)
    for target,origin in [(table/'tangent_table.txt', table/'table.txt'),
                         (table/'aux_centers.bin',DOMAIN.parent/'aux_centers.bin'),
                         (sources/'input.txt',DOMAIN/'input.txt'),
                         (sources/'physical_charges.txt',DOMAIN/'physical_charges.txt')]:
        if not target.exists():target.symlink_to(origin.resolve())
        assert target.samefile(origin)
    with (DOMAIN/'packets.txt').open('rb') as f:
        original=f.readline().split();rest=f.read()
    values=(table/'base.txt').read_text().split()
    assert len(values)==2
    assert all(-20<float(t)<0 for t in values)
    parts=b' '.join([original[0],*(v.encode() for v in values)])+b'\n'+rest
    if (sources/'packets.txt').exists():assert (sources/'packets.txt').read_bytes()==parts
    else:(sources/'packets.txt').write_bytes(parts)
    return sources


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('table',type=Path)
    arg.add_argument('--third',action='store_true')
    arg.add_argument('--baseline',action='store_true')
    arg.add_argument('--jobs',type=int,default=1)
    arg.add_argument('--cap',type=int,default=4200)
    arg.add_argument('--area',type=float,default=2.7)
    arg.add_argument('--inputs',type=Path)
    a=arg.parse_args();table=a.table.resolve();source=DOMAIN if a.baseline else setup(table)
    name='third' if a.third else 'wilson'
    count=16 if a.third else 20
    route=(DATA/'third' if a.third else DATA)/'route_trials'/f's369071_n{count}_c4200'
    src=a.inputs or route/'inputs.json';inputs=json.loads(src.read_text())
    out=table/f"tests_{name}_{a.area:.2f}_{digest(src)[:8]}_{int(a.baseline)}"
    out.mkdir(exist_ok=True,parents=True)
    def test(t):
        idx,(path,j,level)=t;dest=out/f'p{idx:04d}'
        cmd=[TARGET/'shifted'/'tree',source,path,j,j+1,64,a.cap,dest,3 if a.third else 12,22,1,3,2,1,2,a.area,.2,1,1,1]
        start=perf_counter();msg=subprocess.check_output(list(map(str,cmd)),text=True);dt=perf_counter()-start
        q=np.loadtxt(dest.with_suffix('.tsv'),dtype=np.int64)
        assert len(q)==15 and q[1]==2*sum(q[6:])-1
        return dict(i=idx,level=level,nodes=int(q[1]),retained=int(q[-1]),seconds=dt)
    with ThreadPoolExecutor(a.jobs) as ex:rows=list(ex.map(test,enumerate(inputs)))
    rec=dict(cases=rows,nodes=sum(v['nodes'] for v in rows),open=sum(v['retained'] for v in rows),
             closed=sum(v['retained']==0 for v in rows),seconds=sum(v['seconds'] for v in rows))
    (out/'summary.json').write_text(json.dumps(rec,indent=1)+'\n')
    print(name,len(rows),{k:v for k,v in rec.items() if k!='cases'})
