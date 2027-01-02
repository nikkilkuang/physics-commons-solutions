"""Exact rational spectral blocks and pure-vector bounds for the higher fixed flats."""
import json
from fractions import Fraction as F
from functools import reduce
from itertools import combinations_with_replacement
from math import gcd

import numpy as np
import sympy as sp
from flint import arb,fmpz_mat

from ambient import am,bounds
from lines import DATA,ball
from certify import integer_multiple


def pure_vector(mats,target):
    other=sum((m for j,m in enumerate(mats) if j!=target),sp.zeros(5))
    h,u=fmpz_mat([[int(z) for z in row] for row in integer_multiple(other).tolist()]).hnf(transform=True)
    zs=np.asarray(u.tolist(),dtype=np.int64)
    ids=[j for j in range(5) if not any(h[j,k] for k in range(5))]
    basis=sp.Matrix(zs[ids].T)
    assert other*basis==sp.zeros(5,len(ids)) and basis.rank()==len(ids)
    c=mats[target]
    # These pure vectors are used only as upper bounds on pure systoles.
    from itertools import product
    trials=[basis*sp.Matrix(v) for v in product(range(-2,3),repeat=basis.cols) if any(v)]
    u=min(trials,key=lambda v:(v.T*c*v)[0])
    return list(map(int,u)),(u.T*c*u)[0]


def exact_model(row):
    c=sp.Matrix(row['base']);inv=c.inv()
    forms=[sp.Matrix(f) for f in row['forms']];ms=[inv*f for f in forms]
    if any(a*b!=b*a for i,a in enumerate(ms) for b in ms[:i]):
        return None
    for n in range(1,18):
        m=sum((q*n**j for j,q in enumerate(ms)),sp.zeros(5))
        eig=m.eigenvals()
        if len(eig)==len(forms):
            break
    else:
        return None
    if not all(t.is_Rational for t in eig):
        return None
    blocks=[]
    for a,k in sorted(eig.items()):
        p=sp.eye(5)
        for b in eig:
            if b!=a:p=p*(m-b*sp.eye(5))/(a-b)
        assert p*p==p and p.T*c==c*p
        assert all(z*p==sp.trace(z*p)*p/k for z in ms)
        blocks.append((int(k),p))
    assert sum((p for _,p in blocks),sp.zeros(5))==sp.eye(5)
    return c,blocks


def analyze(row):
    model=exact_model(row)
    if model is None:return None
    c,blocks=model
    primal=[c*p for _,p in blocks]
    dual=[p*c.inv() for _,p in blocks]
    scales=[1/ball(c.det()).root(5),ball(c.det()).root(5)]
    metrics=[primal,dual];v=[]
    for j,(r,p) in enumerate(blocks):
        pair=[pure_vector(metrics[du],j) for du in (0,1)]
        q=[ball(w[1])*s for w,s in zip(pair,scales)]
        v.append(dict(rank=r,primal=pair[0][0],dual=pair[1][0],
                      lower=bounds(-q[0].log())[0],upper=bounds(q[1].log())[1],
                      product=str(pair[0][1]*pair[1][1])))
    return dict(id=row['id'],dim=row['dim'],bounds=v)


if __name__=='__main__':
    records=json.loads((DATA/'strata_catalogue.json').read_text())
    out=[]
    for row in records:
        if row['dim'] not in (3,4):continue
        r=analyze(row)
        if r:
            out.append(r)
            print(r['id'],[z['rank'] for z in r['bounds']],[z['product'] for z in r['bounds']],flush=True)
    (DATA/'higher_flats.json').write_text(json.dumps(out,indent=2)+'\n')
