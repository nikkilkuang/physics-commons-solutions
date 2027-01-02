"""Numerical profile of trace lenses for the simultaneous chart census."""
import argparse,json
from functools import lru_cache
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import eigh

from chart_intersection import base
from ewald import energy
from flat_support import DATA,REF


def power(G,p):
    e,U=eigh(G)
    return (U*e**p)@U.T


def data(names,W):
    g,d,v,_,_=base(names[0]);h,k,w,_,_=base(names[1])
    Q=W.T@(h/k)@W;P=g/d
    R=power(P,.5);Ri=power(P,-.5);z=power(R@Q@R,.5);K=Ri@z@Ri
    M=K/np.linalg.det(K)**.2
    return P,Q,v,w@np.rint(np.linalg.inv(W)).astype(np.int64).T,M,np.linalg.eigvalsh(z)


def profile(names,row):
    W=np.array(row['basis'],np.int64);P,Q,v,w,M,s=data(names,W)
    _,_,_,_,tests=base(names[0]);_,_,_,_,opp=base(names[1]);opp=opp@W
    Mi=np.linalg.inv(M)
    q=float(np.sum((tests@M)*tests,axis=1).min());r=float(np.sum((opp@Mi)*opp,axis=1).min())
    gap=10/(39/32)-2*s.sum();radius=np.sqrt(max(0,gap)/s.min())
    e=energy(M,3.35,8);f=energy(Mi,3.35,8)
    return dict(q=q,r=r,gap=gap,radius=radius,values=[e[1:].tolist(),f[1:].tolist()],basis=W.tolist(),upper=row['product_bound'][1])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('pair',nargs=2);a=p.parse_args()
    tag='_'.join(a.pair);f=DATA/'simultaneous';z=json.loads((f/(tag+'_1521-1024.json')).read_text())
    t=perf_counter();rows=[profile(a.pair,row) for row in z['survivors']]
    (f/(tag+'_lenses.json')).write_text(json.dumps(rows,separators=(',',':'))+'\n')
    for k in ['radius','q','r','upper','gap']:
        print(k,np.quantile([x[k] for x in rows],[0,.25,.5,.75,1]).tolist())
    print('values',np.quantile([x['values'][0] for x in rows],[0,.25,.5,.75,1],axis=0).tolist(),perf_counter()-t)
