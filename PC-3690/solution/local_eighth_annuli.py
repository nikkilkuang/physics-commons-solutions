"""Test radial gradient and curvature with degree-eight angular Gram certificates."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
import gzip
import json

from flint import acb, arb, ctx

from ambient import bounds
from local_angular_eight import OUT, angular_coefficients, geometry, residual, witness
from radial_contour import exact

ROOT = OUT.parent
ELLIPSE = 'blade_contour_2_1_3_2_48_44_14.json'


@lru_cache(None)
def get(path):
    return json.loads(Path(path).read_text())


def name(center, radius, mu):
    return OUT / f'local_{center}_{radius.numerator}_{radius.denominator}_{mu.numerator}_{mu.denominator}.json.gz'


def coeff(center, r, mu):
    polys = angular_coefficients(center)
    return [sum((row[i]*exact(r**j*(1-mu*(j+1))/factorial(j+1))
                 for j,row in enumerate(polys)),arb(0)) for i in range(geometry().n)]


def make(center, r, mu):
    entry = name(center,r,mu)
    source = OUT / f'probe_{center}_{r.numerator}_{r.denominator}_10.json.gz'
    c = coeff(center,r,mu)
    if entry.exists():
        with gzip.open(entry,'rt') as f:old = json.load(f)
        assert (old['center'],Q(old['radius']),Q(old['mu'])) == (center,r,mu)
        w=old['gram']
    elif mu==Q(1,10) and source.exists():
        with gzip.open(source,'rt') as f:old=json.load(f)
        assert (old['ob'],Q(old['r']),old['order'])==(center,r,10)
        w=old['w']
    else:
        w, _ = witness(c)
    lo=bounds(residual(c,w))[0]
    z=dict(center=center,radius=str(r),mu=str(mu),polynomial_lower=lo,gram=w)
    with gzip.open(entry,'wt') as f:json.dump(z,f,separators=(',',':'))
    return lo


def arc_bound(doc, ob,l,h,mu,sub=2):
    a,b=map(lambda x:exact(Q(x)),(doc['a'],doc['b']))
    n=10;eta=exact(mu);pts=doc['bins']*sub
    total=arb(0)
    for j in range(pts):
        th=arb.pi()*arb(j).union(arb(j+1))/(2*pts)
        M=sum(arb(row['upper']) for row in doc['rows'][j//sub][ob//2])
        x=a*th.cos();y=b*th.sin()
        speed=abs(acb(-a*th.sin(),b*th.cos()))
        for real in (x,-x):
            z=acb(real,y)
            # Sum k(1-mu*(k-1)) u^(k-n-1) for k>=n+1.
            r=exact(l).union(exact(h))
            u=r/z
            val=(n+1)*(1-n*eta)/(1-u)+(1-(2*n+1)*eta)*u/(1-u)**2-eta*u*(1+u)/(1-u)**3
            total+=M*speed*r**(n-1)*abs(val)/abs(z)**(n+2)
    return (total/(2*pts)).upper()


def high_loss(ob,h,mu):
    result=arb(0)
    for k in (9,10):
        doc=get(ROOT/f'operator_{k}.json')
        assert doc['degree']==k
        norm=arb(doc['upper'][str(ob)])
        result+=norm*exact(h**(k-2)*abs(1-mu*(k-1))/factorial(k-1))
    z=get(ROOT.parent/'radial_tensor_8.json')
    missing=min((arb(v[1][ob])*sum(k*exact(h**(k-2)*abs(1-mu*(k-1))/Q(R)**k) for k in range(4,11))).upper()
                for R,v in z['omitted_mass'].items())
    return result+missing


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--mu',type=Q,nargs='+',default=[Q(1,10)])
    p.add_argument('--radii',type=Q,nargs='+',required=True)
    p.add_argument('--centers',nargs='+',type=int,default=[0,2])
    args=p.parse_args();ctx.prec=160
    for center in args.centers:
        for r in args.radii:
            for mu in args.mu:
                assert 0<=mu<=1 and 0<r<1 and center in (0,2)
                lo=make(center,r,mu)
                shell=high_loss(center,r,mu)
                arc=arc_bound(get(ROOT/ELLIPSE),center,r,r,mu)
                print(center,r,mu,lo,bounds(shell)[1],bounds(arc)[1],bounds(arb(lo)-shell-arc)[0],flush=True)
