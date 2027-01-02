"""Recompute the radial local-minimum test from real Gram rows and a complex Cauchy kernel."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
import gzip
import json
from math import factorial, inf, nextafter
from pathlib import Path

from flint import arb, acb, ctx
import sympy as sp

from audit_radial_angular import physical, check_scalar
from check_local_contour import angular, tensor_bound

DATA=Path(__file__).resolve().parent/'data';OUT=DATA/'local_d_annuli'
ELLIPSE=OUT/'paired_contour_2_1_9_8_64_48.json'


def q(v):
    a=F(v);return arb(a.numerator)/a.denominator


def low(x):
    return nextafter(float(x.lower()),-inf)


def high(x):
    return nextafter(float(x.upper()),inf)


def arc_masses():
    save=OUT/'paired_arc_recheck.json'
    deps=[ELLIPSE,Path(__file__).with_name('check_local_contour.py'),DATA/'radial_mass.json']
    digests=[sha256(p.read_bytes()).hexdigest() for p in deps]
    if save.exists():
        z=json.loads(save.read_text())
        if z['inputs']==digests:
            return z['values']
    doc=json.loads(ELLIPSE.read_text());v=angular(doc)
    vals={str(ob):[high(v[ob,j]) for j in range(doc['bins'])] for ob in (0,2)}
    z=dict(inputs=digests,values=vals)
    tmp=save.with_suffix('.new');tmp.write_text(json.dumps(z,indent=1)+'\n');tmp.replace(save)
    return vals


def kernel_identity(n):
    u=sp.symbols('u')
    def operator(f):
        return (n+1)*f+u*sp.diff(f,u)
    s=operator(1/(1-u))
    series=s-(operator(s)-s)/n
    assert sp.cancel(series+u*((n+2)-n*u)/(n*(1-u)**3))==0


def integral(mass,ob,l,h,n,a,b,bins):
    s=3
    total=arb(0)
    for j in range(s*bins):
        th=arb.pi()*arb(j).union(arb(j+1))/(2*s*bins)
        y=b*th.sin();x=a*th.cos()
        speed=abs(acb(-a*th.sin(),b*th.cos()))
        for real in (x,-x):
            z=acb(real,y);got=[]
            for k in range(4):
                r=(l+(h-l)*k/4).union(l+(h-l)*(k+1)/4)
                t=r/z
                # In the series, the term k=0 is zero and the remaining
                # terms are -((n+1)k+k²)/n.
                g1=t/(1-t)**2;g2=t*(1+t)/(1-t)**3
                got.append((r**(n-1)*abs((n+1)*g1+g2)/(n*abs(z)**(n+2))).upper())
            total+=arb(mass[str(ob)][j//s])*speed*max(got)
    return (total/(2*s*bins)).upper()


def check(n,den):
    ctx.prec=192
    kernel_identity(n)
    m=arc_masses();doc=json.loads(ELLIPSE.read_text())
    simple=json.loads((OUT/'joined_independent_contour_8_30.json').read_text())['joined']
    last={ob:F(simple[str(ob)]['radius']) for ob in (0,2)}
    all_rows=[];norms={}
    for ob in (0,2):
        base=physical(ob)
        modified=[{word:v*(n-1-k)/n for word,v in arr.items()} for k,arr in enumerate(base)]
        for k in range(7,n+1):
            if k>=9:
                che=json.loads((OUT/f'gamma_jet_{k}.json').read_text())
                assert len(che['checks'])==3 and che['n']==k
            norms[ob,k]=tensor_bound(k,ob)
        paths=list((OUT/'curvature').glob(f'curvature_{ob}_*_{den}_{n}.json.gz'))
        paths.sort(key=lambda p:int(p.name.split('_')[2]))
        for f in paths:
            with gzip.open(f,'rt') as stream:z=json.load(stream)
            l,h=q(z['l']),q(z['h'])
            assert z['order']==n and z['ob']==ob and F(z['h'])-F(z['l'])==F(1,den)
            poly=[check_scalar(modified,z,k) for k in range(5)]
            assert all(abs(x-y)<2.e-10 for x,y in zip(poly,z['poly']))
            masses=json.loads((DATA/'radial_tensor_8.json').read_text())['omitted_mass']
            loss=min((arb(v[1][ob])*sum(k*(n+1-k)*h**(k-2)/(n*q(R)**k) for k in range(4,n+1))).upper()
                     for R,v in masses.items())
            finite=sum(min(arb(0),norms[ob,k])*h**(k-2)*(n+1-k)/(n*factorial(k-1)) for k in range(7,n+1))
            tail=integral(m,ob,l,h,n,q(doc['a']),q(doc['b']),doc['bins'])
            v=low(arb(min(poly))+finite-loss-tail)
            common=min(v,z['lower'])
            if F(z['l'])<=last[ob]<=F(z['h']) and common>0:last[ob]=F(z['h'])
            row=dict(ob=ob,l=z['l'],h=z['h'],primary=z['lower'],independent=v,joint=common,
                     polynomial=min(poly),contour=high(tail),omitted=high(loss),finite=low(finite))
            all_rows.append(row)
    result=dict(order=n,den=den,entry=simple,radii={str(k):str(v) for k,v in last.items()},bands=all_rows)
    out=OUT/f'curvature_check_{n}_{den}.json';out.write_text(json.dumps(result,indent=1)+'\n')
    print(result['radii'],len(all_rows),flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--order',default=9,type=int);p.add_argument('--den',default=32,type=int)
    p.add_argument('--arcs-only',action='store_true');a=p.parse_args();ctx.prec=192
    if a.arcs_only:
        print({i:len(z) for i,z in arc_masses().items()},flush=True)
    else:check(a.order,a.den)
