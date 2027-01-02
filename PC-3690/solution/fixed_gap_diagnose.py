"""Check actual energies and missing D-center witnesses at retained reflection boxes."""
import argparse
import json
from pathlib import Path

import numpy as np

from distance_search import nearby
from ewald import energy
from pivot_chart import OUT, base, metric_proxy


def run(chart, folder, samples):
    model=base(10,0,chart)
    refs=json.loads((folder/'centers.json').read_text())
    known={(r['dual'],tuple(np.asarray(r['raw'],int).flat)) for r in refs}
    shapes=[]
    for r in refs:
        M=np.asarray(r['raw'])*4**(-.2)
        shapes.append(np.linalg.inv(M) if r['dual'] else M)
    inv=np.linalg.inv(shapes)
    target=np.array([68.831070127,26.231529092])+np.array([399,149])*.3**4/24
    rows=[]
    for file, index in samples:
        boxes=np.memmap(file,dtype='<f8',mode='r').reshape(-1,2,11)
        for j in index(len(boxes)):
            mid=boxes[j].mean(axis=0);H=metric_proxy(model,mid)
            vals=energy(H,4.55,11.)[1:]
            old=np.trace(H@inv,axis1=1,axis2=2)+np.trace(np.linalg.inv(H)@shapes,axis1=1,axis2=2)
            near,_=nearby(H,.85)
            centers=[]
            for z in near:
                C=z['H']
                tr=np.trace(np.linalg.solve(H,C))+np.trace(np.linalg.solve(C,H))
                centers.append(dict(dual=z['dual'],gram=z['gram'],trace=float(tr),
                                    known=(z['dual'],tuple(np.asarray(z['gram']).flat)) in known))
            rows.append(dict(file=str(file),index=int(j),mid=mid.tolist(),values=vals.tolist(),
                             gaps=(vals-target).tolist(),known_center=float(old.min()),centers=centers))
    result=dict(chart=chart,comparison=target.tolist(),rows=rows)
    (folder/'retained_gap_samples.json').write_text(json.dumps(result)+'\n')
    for z in rows:
        print(z['index'],np.round(z['gaps'],7),round(z['known_center'],6),
              [(round(c['trace'],5),c['known']) for c in z['centers']], flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart',type=int);p.add_argument('bank')
    p.add_argument('files',nargs='+',type=Path);p.add_argument('--each',type=int,default=12)
    a=p.parse_args();folder=OUT/f'10_0_{a.chart}_all_{a.bank}'
    def indices(n):
        return np.linspace(0,n-1,min(n,a.each),dtype=int)
    run(a.chart,folder,[(f.resolve(),indices) for f in a.files])
