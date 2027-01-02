"""Benchmark a chart patch selected from the completed three-dimensional value comparison."""
import argparse
import json
from time import perf_counter

import numpy as np
from flint import arb

from binary_interpolation import interpolated,make,samples
from binary_model import model,subdivide
from binary_support import Chart
from flat_support import DATA


def run(family,chart,center,width,n,vc,rc):
    c=Chart(json.loads((DATA/'binary_factors.json').read_text())[family],chart,local_systole=9/8)
    mid=np.array(center);lo=mid-width;hi=mid+width
    t=perf_counter();g,pack=make(c,lo,hi,vc,rc);setup=perf_counter()-t
    samples(g,pack,[[arb(x)] for x in center])
    t=perf_counter();B,err,info=model(g,pack,lo,hi,[n]*3);wall=perf_counter()-t
    rng=np.random.default_rng(36900);worst=0.
    for p in [mid]+list(rng.uniform(lo,hi,(12,3))):
        truth=g.eval((pack[0],[0.,0.]),p,p,1)
        node,e=samples(g,pack,[[arb(x)] for x in p])
        assert np.all(node.ravel()-e.ravel()<=truth[:,1]) and np.all(node.ravel()+e.ravel()>=truth[:,0])
        b=B.copy()
        for j,t in enumerate((p-lo)/(hi-lo)):
            for _ in range(n-1):b=b[:-1]*(1-t)+b[1:]*t
            b=b[0]
        worst=max(worst,float(np.max(np.abs(node.ravel()-b))))
        assert np.all(abs(node.ravel()-b)<=err)
    return dict(family=family,chart=chart,center=center,width=width,n=n,vector=vc,area=rc,setup=setup,model_seconds=wall,
                counts=[len(a[0]) for a in pack[0]],total_error=err.tolist(),held_out=worst,**info)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--family',type=int,default=4);ap.add_argument('--chart',type=int,default=2)
    ap.add_argument('--center',type=float,nargs=3,default=[.19140625,-.08984375,.46875])
    ap.add_argument('--width',type=float,default=.09);ap.add_argument('--n',type=int,default=7)
    ap.add_argument('--vc',type=float,default=10);ap.add_argument('--rc',type=float,default=4.75)
    ap.add_argument('--out',type=str,default='binary_model_pilot')
    a=ap.parse_args()
    r=run(a.family,a.chart,a.center,a.width,a.n,a.vc,a.rc)
    print(r,flush=True);(DATA/(a.out+'.json')).write_text(json.dumps(r,indent=2)+'\n')
