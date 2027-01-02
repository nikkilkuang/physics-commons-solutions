"""Directed level-set certificate for a specified binary/ternary shear fibre."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx

from ambient import bounds
from certify import PI, X2, X3, X4, X5
from check_shear import blocks, levi, plane_basis
from cubic_certificate import chi_moments
from parabolic23 import Expansion, divisors
from parabolic32 import dual_modes
from shear_bernstein import UNIT, polynomial
from shear_certificate import (common_blocks, factors, key, mat, nearest_gram, quad, Z4, Z5)
from validated_value import evaluate_ball


def afr(q):
    q = Fraction(q)
    return arb(q.numerator)/q.denominator


def dual_ct(B,C,obj):
    D = B.det()
    t = 1/D.root(6)
    A = C/D.root(3)
    K = B.inv()*D.sqrt()
    v1 = t**5*levi(A,1,5)+X2/X5*levi(K,1,2,True)-3*t.log()/(2*X5)
    v, w = levi(A.inv(),1,4), levi(K,1,4)
    assert v>0 and w>0
    v3 = (t**15+t**5*X4/X5*v*w+X3*X2/(X5*X4)*levi(A,1,3,True)
          -2*X2/(X5*X4)*t.log())
    return (v3 if obj==1 else Z5*(v1+PI*v3/15)).lower()


class Coefficients:
    def __init__(self,B,C,dual,obj):
        self.Bi=B.inv(); self.C=C; self.Ci=C.inv()
        self.D=B.det(); self.dual=dual; self.obj=obj

    @lru_cache(None)
    def section(self,a):
        V=mat(plane_basis(a))
        Q=V*self.C*V.transpose()
        d=Q.det().sqrt()
        k=3 if self.dual else 4
        return (levi(Q/d,1,k)/d**(arb(k)/2)).lower()

    def rank_one(self,w):
        a,b,c=factors(w)
        u=quad(b,self.Bi); v=quad(a,self.Ci); D=self.D
        z=2*PI*c*(u*v).sqrt()
        h=self.section(a); assert h>0
        ds=divisors(c)
        if self.dual:
            base=16*PI**2/(3*Z5*D.sqrt())
            v1=base*(v/u).sqrt()*z.bessel_k(1)*sum(arb(c)/d**2 for d in ds)
            v3=(base*(u/v)/(D*u)**2*z.bessel_k(2)*sum((arb(c)/d**2)**2 for d in ds)
                +4*PI**2/(3*Z5*Z4)*D.sqrt()*h*arb(3).zeta()*sum(arb(1)/d**2 for d in ds)*z*z.bessel_k(1))
        else:
            base=8*PI**2/(3*Z5*D.sqrt())*(-z).exp()*(1+1/z)*sum(arb(c)/d**3 for d in ds)
            v1=base*u.sqrt()/v
            v3=(base*v.sqrt()/u*h+8*PI**3*arb(2).zeta()/(3*Z5*Z4)*(-z).exp()*sum(arb(1)/d for d in ds))
        return (v3 if self.obj==1 else Z5*(v1+PI*v3/15)).lower()

    def rank_two(self,w,cross):
        i=gcd(*map(abs,cross)); c=gcd(*map(abs,w)); d=i//c
        assert i and i%c==0 and d%c==0
        exponent=3 if self.dual else 2
        ar=sum(arb(gcd(h,d//j))/(h*j)**exponent for h in divisors(c) for j in divisors(d))
        W=mat([w[:3],w[3:]])
        P=self.Bi*W*self.Ci*W.transpose()
        tr=P[0,0]+P[1,1]
        prod=quad(cross,self.C).sqrt()/self.D
        s=2*PI*(tr+2*prod).sqrt()
        if self.dual:
            normal=[a//i for a in cross]
            q=quad(normal,self.C)
            v3=4*PI**2/(3*Z5*Z4)*self.D.sqrt()*ar/(q*q.sqrt())*(s*s.bessel_k(1)+4*PI**2*prod*s.bessel_k(0))
        else:
            delt=tr-2*prod
            diff=max(arb(0),delt.lower()).sqrt().union(max(arb(0),delt.upper()).sqrt())
            x=(s+2*PI*diff)/2; y=4*PI**2*prod/x
            v3=8*PI**3*ar/(3*Z5*Z4)*chi_moments(x,y).lower()
        return (v3 if self.obj==1 else Z5*PI*v3/15).lower()

    def lower(self,w):
        a,b,c,d,e,f=w
        cross=(b*f-c*e,c*d-a*f,a*e-b*d)
        return self.rank_two(w,cross) if any(cross) else self.rank_one(w)


def certify(record, goal):
    ctx.prec=144
    start=perf_counter()
    section=record['section']; degree=record['degree']
    dual=bool(section['side']); obj=1+int(record['obj']=='Wilson')
    zb,B=nearest_gram(section['B']); zc,C=nearest_gram(section['C'])
    C=C*(B.det()/C.det()).root(3)
    spec=Expansion(np.array(section['B']),np.array(section['C']),float(record['cut']),16)
    estimate=dual_modes(np.array(section['B']),np.array(section['C']),spec.freq) if dual else spec.coeff
    selected=np.all(abs(spec.freq)<=np.array(degree),axis=1)&(estimate[:,obj]>=float(record['threshold']))
    freqs=[key(f) for f in spec.freq[selected]]
    assert len(freqs)==len(set(freqs)) and all(len(f)==6 for f in freqs)
    exact=Coefficients(B,C,dual,obj)
    weights=[max(0,int((exact.lower(f)*UNIT).lower().floor().unique_fmpz())) for f in freqs]
    const=dual_ct(B,C,obj) if dual else blocks(B,C,arb(1),obj)
    h=common_blocks(B,C)
    origin=evaluate_ball(h.inv() if dual else h,14,6)[0][obj].upper()
    offset=int(((2*const-origin-afr(goal))*UNIT).lower().floor().unique_fmpz())+sum(weights)
    build=perf_counter()-start
    at=perf_counter()
    rows=polynomial(np.array(freqs,np.int64),np.array(weights,np.int64),offset,degree,record['cap'],80)
    assert sorted(z['mask'] for z in rows)==list(range(64))
    return dict(id=record['i'],objective=record['obj'],dual=dual,goal=str(goal),degree=degree,
                B_numerator=zb,C_input_numerator=zc,denominator=1<<20,unit=UNIT,
                constant_lower=bounds(const)[0],origin_upper=bounds(origin)[1],offset=offset,
                frequencies=freqs,weights=weights,nodes=sum(z['nodes'] for z in rows),
                open=sum(z['open'] for z in rows),build=build,cover=perf_counter()-at,rows=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('proposal',type=Path);p.add_argument('--goal',type=Fraction)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();rec=json.loads(a.proposal.read_text())
    z=certify(rec,a.goal or Fraction(str(rec['goal'])))
    a.out.write_text(json.dumps(z)+'\n')
    print({k:z[k] for k in ('id','objective','goal','constant_lower','origin_upper','nodes','open','build','cover')},flush=True)
