"""Prepare explicit integral charges for moving area supports on the physical rank-five chart."""
import argparse
from pathlib import Path
import json
import numpy as np
import sympy as sp
from flint import arb
from ambient import bounds
from pivot_chart import base
from ewald import PAIRS


def export(folder):
    meta=json.loads((folder/'domain.json').read_text());m=base(meta['dimension'],meta['family'],meta['chart'])
    d=np.load(folder/'charges.npz');arr=d['rows'];off=d['offsets']
    maps=[];sc=[]
    for side,matrix in enumerate((m.b,m.b.inv().T)):
        den=int(sp.ilcm(1,*[a.q for a in matrix]));maps.append(np.array(matrix*den,np.int64))
        sc.append(bounds(m.scale**(1-2*side)/den**2)[1])
    rows=[]
    for row in arr:
        slot=int(row[0]);side=slot%2;P=maps[side]
        if slot<2:
            x=P@row[1:6];y=np.zeros(5,np.int64);factor=1
        else:
            z=np.zeros((5,5),np.int64);z[PAIRS[:,0],PAIRS[:,1]]=row[1:];z-=z.T.copy()
            a,b=np.unravel_index(np.argmax(abs(z)),z.shape)
            factor=int(z[a,b]);x0=z[:,b];y0=-z[:,a]
            assert factor and np.array_equal(np.outer(x0,y0)-np.outer(y0,x0),factor*z)
            x=P@x0;y=P@y0;factor=abs(factor)
        rows.append([slot,factor,*x,*y])
    with (folder/'physical_charges.txt').open('w') as f:
        f.write(f'{len(arr)} {sc[0]:.17g} {sc[1]:.17g}\n');np.savetxt(f,rows,fmt='%d')
    return len(arr)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folders',type=Path,nargs='+');a=p.parse_args()
    for f in a.folders:print(f,export(f),flush=True)
