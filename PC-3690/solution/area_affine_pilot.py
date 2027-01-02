"""Benchmarks and independent point tests for the two-Gram tangent."""
import argparse
import json
from time import perf_counter
import numpy as np
from ambient import bounds
from area_affine import Affine, FixedAffine,trace_upper,vertices
from ewald import energy
from flat_support import DATA
from real_block_charts import factor_file


def run(dim,i,j,fixed=False):
    row=json.loads(factor_file(dim).read_text())[i];m=(FixedAffine if fixed else Affine)(row,j);m.lean=True
    center=m.box.mean(axis=0)
    point=center.copy()
    lo,hi=point-.042,point+.042
    lo[m.n:]=np.maximum(lo[m.n:],-.5);hi[m.n:]=np.minimum(hi[m.n:],.5)
    start=perf_counter();pack=m.packet(point);setup=perf_counter()-start
    make=[];evaluate=[];rng=np.random.default_rng(8903690)
    for k in range(6):
        at=perf_counter();c,T=m.tangent(pack,point);make.append(perf_counter()-at)
        at=perf_counter();V,N=vertices(lo,hi,m.slopes,m.axis,m.etab);upper=trace_upper(T,V,N,m.starts,m.ks);evaluate.append(perf_counter()-at)
        point=rng.uniform(lo,hi)
    from itertools import product
    check=[]
    for x in [point,lo,hi]+[rng.uniform(lo,hi) for _ in range(7)]:
        H=m.floating_metric(x,0);true=np.array(energy(H,5.2,12))[1:]
        direct=[]
        for du in (0,1):
            P,d=m.factors_int[du];p=P/d;pinv=np.linalg.inv(p)
            G=pinv.T@m.floating_metric(x,du)@pinv/m.scales[du]
            direct.append(np.einsum('oij,ij->o',T[:,du],G))
        t=np.sum(direct,axis=0)
        assert np.all(upper>=t) and np.all(true>=c-t-1.e-7),(upper,t,true,c)
        check.append(dict(true=true.tolist(),point_support=(c-t).tolist()))
    rec=dict(dim=dim,family=i,chart=j,box=[lo.tolist(),hi.tolist()],packet=setup,rows=[len(z[0]) for z in pack],tangent=make,vertices=evaluate,lower=(c-upper).tolist(),checks=check)
    print(dim,i,j,setup,make,evaluate,c-upper,flush=True)
    return rec


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,default=8);p.add_argument('--family',type=int,default=0);p.add_argument('--chart',type=int,default=6)
    p.add_argument('--fixed',action='store_true');a=p.parse_args();res=run(a.dim,a.family,a.chart,a.fixed);(DATA/f'affine_pilot_{int(a.fixed)}_{a.dim}_{a.family}_{a.chart}.json').write_text(json.dumps(res,indent=2)+'\n')
