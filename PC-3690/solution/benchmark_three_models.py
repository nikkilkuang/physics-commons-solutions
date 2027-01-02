"""Compare Bernstein gradient models at held-out coordinates with direct interval jets."""
import argparse
import json
from math import comb
from time import perf_counter

import numpy as np
from flint import ctx

from critical_three_models import Space, model
from flat_support import DATA


def check(mode, index, chart, width, ns, inner, outer):
    ctx.prec=112
    sp=Space(mode,index,chart)
    m=sp.box.mean(axis=0)
    l=m-width;h=m+width
    t=perf_counter();p=sp.small(l,h,*outer,*inner);made=perf_counter()-t
    points=np.vstack((np.zeros(3),np.random.default_rng(3690).uniform(-.95,.95,size=(3,3))))
    direct=[]
    for v in points:
        x=m+v*width
        pack=sp.packet(x,x,12,5)
        direct.append(sp.eval(pack,x,x,1))
    result=[]
    for n in ns:
        t=perf_counter();B,E,d=model(sp,p,l,h,n);cost=perf_counter()-t
        diff=[]
        for v,comparison in zip(points,direct):
            u=(v+1)/2
            w=[np.array([comb(n-1,k)*z**k*(1-z)**(n-1-k) for k in range(n)]) for z in u]
            pred=np.einsum('i,j,k,ijkab->ab',*w,B)
            assert np.all(pred+E>=comparison[:,:,0]) and np.all(pred-E<=comparison[:,:,1])
            diff.append(np.abs(pred-comparison.mean(axis=2)).max(axis=1).tolist())
        rec=dict(mode=mode,index=index,chart=chart,halfwidth=width,degree=n-1,rows=[len(row[2]) for row in p[0]],
                 packet_seconds=made,model_seconds=cost,errors=E.tolist(),tail=p[1].tolist(),held_out_discrepancy=diff)
        print(json.dumps(rec),flush=True);result.append(rec)
    return result


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('mode',choices=['flat','binary']);a.add_argument('index',type=int);a.add_argument('--chart',type=int,default=0)
    a.add_argument('--width',type=float,default=.13);a.add_argument('--n',type=int,nargs='+',default=[9,11])
    a.add_argument('--inner',nargs=2,type=float,default=[6,2.75]);a.add_argument('--outer',nargs=2,type=float,default=[10,4.75])
    p=a.parse_args();check(p.mode,p.index,p.chart,p.width,p.n,p.inner,p.outer)
