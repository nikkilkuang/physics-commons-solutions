"""Test ambient negative curvature over a four-dimensional parameter rectangle."""
import sympy as sy
from flint import arb

from ambient import chol
from four_charts import action, am
from hermitian_local_jets import iv
from three_directional import check, propose


def physical(c,l,h,du):
    zz=[iv(a,b) for a,b in zip(l,h)];sg=1-2*du
    logs=zz[:c.n];logs.append(-sum(int(r)*t for r,t in zip(c.ranks,logs)))
    N=am(sy.eye(5))
    for z,U in zip(zz[c.n:],c.units):
        A=action(U)
        N+=z*am(-A.T if du else A)
    K=chol(am(sy.diag(*c.blocks)))
    V=(K.inv().transpose() if du else K)*N*am(c.b.inv().T if du else c.b)
    start=0
    for r,t in zip(c.ranks,logs):
        a=(c.scale.sqrt()*(t/2).exp())**sg
        for i in range(start,start+int(r)):
            for j in range(5):V[i,j]*=a
        start+=int(r)
    return V


def direction(c,lo,hi,known=None,vc=11,rc=5):
    S=propose(c,lo,hi,physical)[0] if known is None else known
    low,_=c.lower_metrics(lo,hi)
    result=check(c,lo,hi,S,vc=vc,rc=rc,frame=physical,lower_pair=low)
    return result if result['interval'][1]<0 else None
