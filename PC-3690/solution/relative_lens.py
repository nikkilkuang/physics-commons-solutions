"""Measure the determinant-one trace lens of an integral pair of perfect charts."""
import argparse
from pathlib import Path
import json

import numpy as np
from scipy.linalg import eigh

from ewald import energy
from flat_support import DATA
from rank23_survey import shortest
from relative_lp import B,Bi,Dcenters


def power(G,p):
    e,V=eigh(G)
    return (V*e**p)@V.T


def distance(G,H):
    return np.linalg.norm(np.log(eigh(G,H,eigvals_only=True)))


def profile(r,p):
    R=np.array(r['matrix'],float)/r['den']
    T=power(R,.5);M=T/np.linalg.det(T)**.2
    H=4**.2*Bi@M@Bi.T
    ev,V=eigh(T);scale=ev.sum()/ev.min()
    rad=np.sqrt(max(0,scale*(r['product_upper']/p-1)))
    ds=[(distance(M,C/np.linalg.det(C)**.2),tag) for C,b,tag in Dcenters()]
    values=energy(H,4.5,11)
    return dict(radius=rad,center=M.tolist(),gram=H.tolist(),values=values.tolist(),center_d=min(ds),
                q=shortest(H)[0],qdual=shortest(np.linalg.inv(H))[0],spectrum=ev.tolist())


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('file',type=Path);ap.add_argument('--product',type=float,default=1.94)
    ap.add_argument('--out',type=Path);a=ap.parse_args();out=[]
    for name,vals in json.loads(a.file.read_text())['charts'].items():
        for i,r in enumerate(vals['rows']):
            if r['product_upper']<a.product:continue
            z=profile(r,a.product);z.update(id=i,chart=name,product_upper=r['product_upper'])
            out.append(z)
            print(name,i,*(round(z[k],5) for k in ('product_upper','radius','q','qdual')),
                  z['center_d'],np.round(z['values'][1:],5),flush=True)
    if a.out:a.out.write_text(json.dumps(out)+'\n')
