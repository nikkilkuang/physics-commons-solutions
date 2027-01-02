"""Evaluate remaining fixed-locus leaves and identify missing comparison centers."""
import argparse,gzip,json
from pathlib import Path

import numpy as np
from ewald import energy
from real_block_cover import chart
from stationary_blocks import prepare,convert
from distance_search import nearby
from flat_support import DATA,REF


def run(path,dim,limit):
    z=json.load(gzip.open(path,'rt'));raw=[k for k,*t in z['leaves'] if t[0]=='open'];print('open',len(raw),flush=True)
    if not raw:return
    c=chart(z['family'],z['chart'],False,dim,True)
    m=convert(c);prepare(m)
    for j in np.unique(np.linspace(0,len(raw)-1,limit).astype(int)):
        k=raw[j];lo,hi=m.box.copy()
        for h in k:lo,hi=m.split(lo,hi)[int(h)]
        pm=(lo+hi)/2;H=m.floating_metric(pm,0);e=energy(H,4.1,9.5)
        centers,_=nearby(H,.92)
        print(k, 'values',e[1:].tolist(),'width',(hi-lo).max(),'centers',[(p['dual'],round(p['dist'],6)) for p in centers[:10]],'marks',len(z['centers']),flush=True)
        print('gram',np.round(H,4).tolist(),flush=True)
    return


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',type=Path);p.add_argument('--dim',type=int,default=10);p.add_argument('--samples',type=int,default=4);a=p.parse_args();run(a.path,a.dim,a.samples)
