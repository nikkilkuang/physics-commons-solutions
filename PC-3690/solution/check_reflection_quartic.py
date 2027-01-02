"""Radial enclosure of every angular Bernstein ordinate in a reflection fourth variation."""
import argparse
from fractions import Fraction as Q
import json
from math import floor

from flint import arb,arb_poly,ctx

from ambient import bounds
from check_axis_functional import Radial
from check_hessian_displacement import adverse_tail
from reflection_quartic import FOLDER,MON,controls,system
from verify_spectral import A,scaled


def certify(z):
    ctx.prec=184
    ceiling=None if z['ceiling'] is None else Q(z['ceiling'])
    lb=[Q(z[k]) for k in ('q','area')];assert min(lb)>=1
    labels,rhs,slots=system(z['objective'],z['degree'],z['second'],z['fourth'],ceiling)
    weights=list(map(lambda t:Q(str(t)),z['coeff']))
    assert len(weights)==len(labels)
    if ceiling is not None:assert weights[-1]>=0
    base=-sum((A(t)*a for t,a in zip(weights,rhs)),arb(0))
    ang=controls(z['sigma'],z['ratio']);rows=[]
    for s,bank in enumerate(slots):
        terms=bank[0].copy()
        for w,feat in zip(weights,bank[1:]):
            if w:terms=[a.plus(b.scale(-A(w))) for a,b in zip(terms,feat)]
        start=bounds((1+s//2)*arb.pi()*A(lb[s//2]))[0]
        worst=arb(0);cells=0;least=1.e30;negative={}
        for n,row in enumerate(ang):
            f=Radial()
            for c,k in zip(row,terms):
                if c:f=f.plus(k.scale(A(c)))
            T=68
            if not f.above(T):worst+=adverse_tail(f,s,T).upper()
            dd=f.p.derivative().derivative()
            def chord(l,h):
                L,H=arb(l),arb(h)
                left,right=f.p(L),f.p(H)
                m=(L+H)/2;r=(H-L)/2
                pp=dd(arb_poly([m,r]))
                c=sum((abs(z) for z in pp),arb(0))
                for j,a in f.k.items():
                    left+=a*scaled(j,l);right+=a*scaled(j,h)
                    c+=abs(a)*(scaled(j+2,l)-2*scaled(j+1,l)+scaled(j,l))
                return min(left.lower(),right.lower())-(H-L)**2*c.upper()/8
            for k in range(floor(start),T):
                todo=[(max(start,float(k)),float(k+1))]
                while todo:
                    l,h=todo.pop();v=chord(l,h)
                    if v>0:
                        cells+=1;least=min(least,bounds(v)[0]);continue
                    if h-l<=1/128:
                        cells+=1;negative[k]=min(negative.get(k,0.),bounds(v)[0]);continue
                    m=(l+h)/2;todo.extend([(l,m),(m,h)])
        finite=arb(0)
        for k,low in negative.items():
            y=arb(k+1)/((1+s//2)*arb.pi())
            count=(1+2*y.sqrt())**5 if s<2 else ((1+2*(2*y/arb(3).sqrt()).sqrt())**5*(1+2*y)**4/4)
            finite+=(-arb(low))*(-arb(k)).exp()*count
        base+=worst+finite
        rows.append(dict(slot=s,controls=len(ang),radial=cells,least_positive=least,
                         adverse_bins=sorted(negative.items()),finite_loss=bounds(finite)[1],absolute_tail=bounds(worst)[1]))
    return dict(objective=z['objective'],upper=bounds(base)[1],rows=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('tag');a=p.parse_args()
    rec=certify(json.loads((FOLDER/(a.tag+'.json')).read_text()))
    print(rec,flush=True);(FOLDER/(a.tag+'_check.json')).write_text(json.dumps(rec,indent=2)+'\n')
