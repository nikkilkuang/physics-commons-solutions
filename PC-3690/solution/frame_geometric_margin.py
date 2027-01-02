"""Numerically maximize the simultaneous distance margin under the actual frame gates."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter
import numpy as np
from scipy.optimize import minimize
from flat_support import DATA
from frame_extrema import Model,initial
from frame_intersection import LOW,HIGH,SHAPE


def run(task):
    seed,dual=task
    m=Model('shape')
    n=len(m.lin)
    limits=np.r_[np.full(41,.76),np.full(16,.25)]
    def tests(z):
        f,g,c,J,*_=m.eval(z[:-1])
        s=c[n:n+57]+SHAPE-limits-z[-1]
        first=np.r_[c[:n],s,c[n+57:n+59]]
        grad=np.column_stack([J[:n+59],np.r_[np.zeros(n),-np.ones(57),0.,0.]])
        if dual:
            first=np.r_[first,c[n+59:]];grad=np.vstack([grad,np.column_stack([J[n+59:],np.zeros(20)])])
        return first,grad
    res=minimize(lambda z:-z[-1],np.r_[initial(seed),-.1],jac=lambda z:np.r_[np.zeros(14),-1.],
        bounds=[(.2,1.)]*4+[(-.5,.5)]*10+[(-1.,2.)],
        constraints=[dict(type='ineq',fun=lambda z:tests(z)[0],jac=lambda z:tests(z)[1])],
        method='SLSQP',options=dict(maxiter=300,ftol=2.e-10))
    c,g=tests(res.x);*_,zs,ds,ss,X=m.eval(res.x[:-1])
    return dict(seed=seed,success=bool(res.success),margin=float(res.x[-1]),violation=float(c.min()),
        central=float(ss[0]),triangle=float(ss[1:41].min()),pentagon=float(ss[41:].min()),
        squared_lengths=zs.tolist(),dual=float(ds.min()),X=X.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=144);p.add_argument('--dual',action='store_true')
    p.add_argument('--jobs',type=int,default=1);a=p.parse_args();at=perf_counter()
    with ProcessPoolExecutor(a.jobs) as pool:rows=list(pool.map(run,[(i,a.dual) for i in range(a.count)]))
    (DATA/f'frame_geometric_margin_{int(a.dual)}.json').write_text(json.dumps(rows)+'\n')
    feasible=[r for r in rows if r['violation']>-1.e-7];r=max(feasible,key=lambda k:k['margin'])
    print(len(feasible),{k:v for k,v in r.items() if k!='X'},perf_counter()-at)
