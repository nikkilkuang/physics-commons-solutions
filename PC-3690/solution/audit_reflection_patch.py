"""Direct finite positive-kernel lower bound on the reflection patch."""
from collections import Counter
from itertools import combinations,product
import json
from math import gcd

import numpy as np
import sympy as sp
from flint import arb,ctx

from ambient import bounds
from audit_hessian_displacement import analytic,ar
from certify import integer_multiple
from reflection_quartic import FOLDER


def J(k,z):return z.gamma_upper(k)/z**k


def run():
    ctx.prec=175;record=json.loads((FOLDER/'transport.json').read_text())['patch'];K=sp.Matrix(record['K']);r=ar(record['radius'])
    rows=np.array([v for v in product(range(-2,3),repeat=5) if any(v) and next(k for k in v if k)>0])
    ij=list(combinations(range(5),2));i,j=np.array(ij).T
    sums=[];totals=[];D=4096
    for side,C in enumerate((K,integer_multiple(K.inv()))):
        mul=arb(int(C.det())).root(5);lo=float(mul.mid());M=np.array(C.tolist(),object)
        squares=((rows@M)*rows).sum(1)
        ids=sorted(range(len(rows)),key=lambda k:squares[k])[:64]
        pl=set()
        for a,b in combinations(ids,2):
            z=rows[a,i]*rows[b,j]-rows[a,j]*rows[b,i]
            if gcd(*map(int,z))!=1:continue
            zz=tuple(map(int,z));pl.add(max(zz,tuple(-m for m in zz)))
        W=np.array(sorted(pl));Q=np.array([[M[a,c]*M[b,d]-M[a,d]*M[b,c] for c,d in ij] for a,b in ij],object)
        ps=((W@Q)*W).sum(1);S=[arb(0),arb(0)]
        for p,raw in enumerate((squares,ps),1):
            bins=Counter()
            for y,n in Counter(map(int,raw)).items():
                if y>int((11 if p==1 else 17)*lo**p):continue
                arg=arb(y)/mul**p
                down=int((D*arg).lower().floor().unique_fmpz());up=int((D*arg).upper().ceil().unique_fmpz());bins[down,up]+=n
            totals.append(sum(bins.values()))
            for (l,h),n in bins.items():
                a=(arb(l)/D)*(-p*r).exp();b=(arb(h)/D)*(p*r).exp()
                if p==1:
                    L,H=arb.pi()*a,arb.pi()*b
                    S[0]+=n*J(0 if side else 2.5,H)
                    S[1]+=n*(J(1.5 if side else 1,H)-J(1 if side else 1.5,L)/4)
                else:
                    t=b.sqrt();S[1]+=2*n*J(4 if side else -1,2*arb.pi()*t)/t
        sums.append(S)
    pi=arb.pi();z=arb(5).zeta();x5=3*z/(4*pi*pi);x4=pi*pi/90
    v=sum(x[0] for x in sums)/x5;p=sum(x[1] for x in sums)/(x4*x5)
    e=analytic('E3')[0]+p;w=analytic('Wilson')[0]+z*(v+pi*p/15)
    assert e>arb('68.831070127')+arb(399)/384 and w>arb('26.231529092')+arb(149)/384
    return dict(counts=totals,E3=bounds(e)[0],Wilson=bounds(w)[0])


if __name__=='__main__':
    z=run();(FOLDER/'patch_audit.json').write_text(json.dumps(z,indent=2)+'\n');print(z)
