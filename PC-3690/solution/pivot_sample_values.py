"""Compare unvalidated support values and center queries with direct split sums at profile midpoints."""
import argparse,json
from pathlib import Path
import numpy as np

from ewald import energy
from pivot_chart import base
from reflection_distance import geometry


def diagnose(folder,stem,each):
    model=base(14,0,0)
    val=np.loadtxt(folder/f'{stem}_samples.txt',ndmin=2)
    geo=np.loadtxt(folder/f'{stem}_diagnostics.txt',ndmin=2)
    assert np.array_equal(val[:,0],geo[:,0])
    result=[]
    for l in sorted(set(val[:,0])):
        ids=np.flatnonzero(val[:,0]==l)
        for i in ids[np.linspace(0,len(ids)-1,min(each,len(ids)),dtype=int)]:
            x=val[i];H=model.floating_metric(np.r_[np.log(x[1:5]),x[6:]],0)
            F=energy(H,3.8,9.)[1:]-[68.831070127,26.231529092]
            g=geometry(H);r=geo[i]
            result.append(dict(level=int(l),sample=int(i),support=r[4:].tolist(),actual=F.tolist(),
                center=float(r[3]),from_lookup=float(r[2]),reflection=g['distance'],systoles=[g['primal'],g['dual']]))
        chosen=[r for r in result if r['level']==int(l)]
        print(int(l),*[np.round(np.median([r[k] for r in chosen],axis=0),4) for k in ('support','actual','center','from_lookup','reflection','systoles')],flush=True)
    (folder/f'{stem}_values.json').write_text(json.dumps(result)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('stem');p.add_argument('--each',type=int,default=20)
    a=p.parse_args();diagnose(a.folder,a.stem,a.each)
