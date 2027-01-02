"""Independently check the arc majorants with exact middle-row reductions."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
import json

from flint import arb, ctx
import numpy as np
import sympy as sp

from local_long_shears import D, OUT, UNIT, factors


def ball(q):
    return arb(q.numerator)/q.denominator


def test_circles(count):
    s,u=sp.symbols('s u',positive=True)
    f=(s+u**2)*(s+(1-u)**2)/(4*s)
    w=u*(1-u)
    assert sp.cancel(f-(1+(s-w)**2/s)/4)==0
    assert sp.cancel(sp.diff(f,s)-(1-w**2/s**2)/4)==0
    assert sp.cancel(sp.diff(f,u)+(s-w)*(1-2*u)/(2*s))==0
    g=64
    tables=[factors(-22,19,g,mode) for mode in (True,False)]
    rng=np.random.default_rng(3690088)
    tested=active=0
    for _ in range(count):
        p=[Q(1)];n=[[Q(0) for j in range(5)] for i in range(5)]
        ix=[]
        for i in range(5):
            n[i][i]=Q(1)
            if i==4:break
            r=Q(int(rng.integers(48,77)),64)
            u=int(rng.integers(0,33))
            while Q(u,64)**2+r<1:u+=1
            n[i][i+1]=Q(u,64)
            p.append(p[-1]*r)
            v=-g*ball(r).log()
            idx=v.floor().unique_fmpz()
            assert idx is not None
            ix.append(int(idx)+22)
            for j in range(i+2,5):
                n[i][j]=Q(int(rng.integers(-32,33)),64)
        for first,last in ((0,3),(1,4),(0,4)):
            rows=range(first+1,last)
            costs=[]
            for zz in product(range(-2,3),repeat=len(rows)):
                z=[0]*5;z[last]=1
                for i,e in zip(rows,zz):z[i]=e
                costs.append(sum(p[i]*sum(n[i][j]*z[j] for j in range(i,last+1))**2
                                 for i in range(first+1,last+1))/p[first])
            m=min(costs)
            arc=arb(1) if m>=1 else max(arb(0),1-2*(1-ball(m)).sqrt())
            active+=m<1
            for three,four in tables:
                table=three if last-first==3 else four
                value=int(table[tuple(ix[first:last])])
                assert arc<=arb(value)/UNIT
            tested+=1
    return tested,int(active)


def main():
    ap=ArgumentParser();ap.add_argument('--count',type=int,default=128)
    ap.add_argument('--totals',action='store_true')
    a=ap.parse_args();ctx.prec=180
    checked,active=test_circles(a.count)
    result=dict(triangular_forms=a.count,exact_fibres=checked,nontrivial_fibres=active)
    if a.totals:
        levels=[]
        for inverse in (0,1):
            docs=[json.loads((OUT/f'long_{mode}_1024_256_64_{inverse}.json').read_text())
                  for mode in ('circumcenter','sides')]
            assert docs[0]['cells']==docs[1]['cells'] and docs[0]['domain']==docs[1]['domain']
            # An alternative closed expression for 5 * product xi(j), j=2..5.
            # xi(2)=pi/6, xi(3)=zeta(3)/(2*pi), xi(4)=pi^2/90, xi(5)=3*zeta(5)/(4*pi^2).
            volume=arb(3).zeta()*arb(5).zeta()/288
            for d in docs:
                assert d['scale']==D and bool(d['options']['inverse'])==bool(inverse)
                assert arb(d['units'])/(D*1024**4*volume)<=arb(d['upper'])
            levels.append([x['upper'] for x in docs])
        result['probability_by_orientation']=levels
        (OUT/'long_shear_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':main()
