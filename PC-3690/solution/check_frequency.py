"""Finite frequency sums and a direct real-coordinate derivative cross-check."""
import json
from itertools import product

import numpy as np
from flint import arb

from cover_frequency import FrequencyFace
from flat_support import DATA
from frequency_faces import mode_sum
from optimize import value_grad


def trial(k,gaps,rng,derivative):
    l=5-k
    d=np.r_[0.,np.cumsum(gaps)];d=np.exp(d-d.mean())
    n=np.eye(5)+np.triu(rng.uniform(-.47,.47,(5,5)),1)
    v=d[:,None]*n
    vs=v[:k,:k];vl=v[k:,k:]
    allf=np.array(list(product(range(-2,3),repeat=k*l)),dtype=float).reshape(-1,k,l)
    actual=np.linalg.inv(vs).T@allf@vl.T
    op=np.linalg.svd(actual,compute_uv=False)[:,0]
    theta=.65
    finite=np.exp(-2*np.pi*theta*op[op>0]).sum()
    model=FrequencyFace(k);box=[(x,x) for x in gaps]
    mb=min(float(mode_sum(rr,arb(theta)).upper()) for rr in model.frequencies(box))
    assert finite < mb
    metric=v.T@v
    row=dict(k=k,gaps=gaps,finite_mode_sum=float(finite),majorant=mb)
    if derivative:
        S=np.diag([-2*l/5]*k+[2*k/5]*l)
        variation=v.T@S@v
        dev=[]
        for ob in ['E3','Wilson']:
            _,g=value_grad(metric,ob,5.5,15.)
            dev.append(float((g*variation).sum()))
        e1,e3=model.test_frequency(box,False)
        from scipy.special import zeta
        lb=[e3,zeta(5)*(e1+np.pi*e3/15)]
        assert min(np.array(dev)-lb)>0
        row.update(derivatives=dev,lower=list(map(float,lb)))
    return row


if __name__=='__main__':
    rng=np.random.default_rng(287)
    rows=[]
    for k in range(1,5):
        gaps=[.11,.21,.09,.18];gaps[k-1]=.68
        rows.append(trial(k,gaps,rng,True))
        rows.append(trial(k,[.43,.67,.39,.51],rng,False))
    (DATA/'frequency_check.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('frequency sums',len(rows),'derivative pairs',sum('derivatives' in r for r in rows))
