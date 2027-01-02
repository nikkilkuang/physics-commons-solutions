"""Rational bounds for point-group-averaged monomials in the two D deformations."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from flint import arb

from verify_spectral import A


def ceiling_ball(x):
    den=2**42
    return F(int((x*den).upper().ceil().unique_fmpz()),den)


def bounds_for(m,upper):
    assert m.dim==5
    s=F(str(upper));h=ceiling_ball((4*A(s)/5).sqrt().exp())
    off=(h-1/h)/2
    axis2=h*s/5;edge2=h*s/20
    r2={n:ceiling_ball(A(v).sqrt()) for n,v in [('axis',axis2),('edge',edge2)]}
    kind=['axis' if i==j else 'edge' for i,j in m.coord]*2
    cap={'axis':h-1,'edge':off}
    out=[]
    for key in m.keys:
        if not key:out.append(F(1));continue
        if len(key)==1:
            assert kind[key[0]]=='axis'
            out.append(s/5);continue
        terms=[kind[k] for k in key]
        b=min(r2[terms[i]]*r2[terms[j]]*prod(cap[t] for k,t in enumerate(terms) if k not in (i,j))
              for i,j in combinations(range(len(terms)),2))
        out.append(min(b,prod(cap[t] for t in terms)))
    return out
