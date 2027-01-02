"""Join the two directed calculations on closed intervals using exact rational endpoints."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path

import sympy as sy

from quotient_heat import OUT


BASE={'E3':F('68.2850622743'),'Wilson':F('26.0350389781')}
REFERENCE={'E3':F('68.831070127'),'Wilson':F('26.231529092')}


def symbolic():
    x,q,t,a=sy.symbols('x q t a',positive=True)
    y=sy.symbols('y',positive=True)
    P=sy.Function('P')(y)
    D1=sy.diff(P,y)-P;D2=sy.diff(D1,y)-D1
    Y=a*x*x/q
    g=q**(-sy.Rational(1,2))*sy.exp(-Y)*P.subs(y,Y)
    w=q**(-sy.Rational(1,2))*sy.exp(-Y)
    dx=(2*y*D1+4*y**2*D2)/x**2
    dq=(3*P/4+3*y*D1+y**2*D2)/q**2
    assert sy.simplify(sy.diff(g,x,2)/w-dx.subs(y,Y))==0
    assert sy.simplify(sy.diff(g,q,2)/w-dq.subs(y,Y))==0
    h=x*sy.exp(x)*g
    e=(x+2)*P+(4+6/x)*y*D1+4*y*y*D2/x
    assert sy.simplify(sy.diff(h,x,2)/(sy.exp(x)*w)-e.subs(y,Y))==0
    assert sy.simplify(sy.diff(h,q,2)/(sy.exp(x)*w)-x*dq.subs(y,Y))==0
    for k in range(1,257):
        assert sum(sy.divisor_sigma(k//j)*sy.mobius(j)*j for j in sy.divisors(k))==1
    # Fourier transform of exp(-pi |x|^2) times P_j(pi |x|^2) in rank four.
    basis=[sy.Poly(1,y)]
    for j in range(13):
        v=basis[-1]
        basis.append(sy.Poly((2+j-y)*v.as_expr()+y*v.diff().as_expr(),y))
    for j in range(14):
        coeff=[(-2)**k*sy.binomial(j,k)/sy.factorial(k+1) for k in range(j+1)]
        left=sum((v*c for v,c in zip(basis,coeff)),sy.Poly(0,y))
        right=sy.Poly(sum(c*y**k for k,c in enumerate(coeff)),y)
        assert left==(-1)**j*right
    return dict(gaussian_derivatives=4,dirichlet_products=256,rank_four_fourier_orders=14)


def read(f):
    return json.loads(f.read_text())


def joined(require):
    selected=[]
    for folder in ['cover','repairs','floor','extra']:
        for f in sorted((OUT/folder).glob('*.json')):
            primary=read(f)
            if not primary.get('verified'):continue
            r=primary['witness'];s=r['parameters'];c=primary['certificate']
            assert s['objective'] in BASE and s['orientation'] in (0,1) and not s['fibres']
            spec=tuple(F(str(s[k])) for k in ('lo','hi','other'))
            assert F(39,32)<=spec[0]<spec[1]<=F(7,5) and spec[2]<=spec[0]
            audit=OUT/'audit'/f.name
            if not audit.exists():continue
            a=read(audit)
            if a['parameters']!=s or r['coefficients']!=a['witness']:continue
            lower=min(F.from_float(c['lower']),F.from_float(a['lower']))
            assert lower>BASE[s['objective']]
            selected.append(dict(objective=s['objective'],side=s['orientation'],
                interval=[str(x) for x in spec[:2]],other_floor=str(spec[2]),lower=float(lower),
                source=str(f.relative_to(OUT)),replay=str(audit.relative_to(OUT)),
                primary_cells=sum(slot[n]['cells'] for slot in c['rows'] for n in ('ordinary','section') if n in slot),
                other_cells=sum(slot[n]['cells'] for slot in a['slots'] for n in ('ordinary','section') if n in slot)))
    z={'derivatives':symbolic(),'witnesses':selected,'classes':[]}
    for obj in BASE:
        for side in (0,1):
            ids=[j for j,d in enumerate(selected) if (d['objective'],d['side'])==(obj,side)]
            cuts=sorted({F(39,32),F(7,5),*(F(v) for j in ids for v in selected[j]['interval'])})
            pieces=[]
            for lo,hi in zip(cuts,cuts[1:]):
                cover=[j for j in ids if F(selected[j]['interval'][0])<=lo and hi<=F(selected[j]['interval'][1])]
                index=max(cover,key=lambda j:selected[j]['lower']) if cover else None
                pieces.append(dict(lo=str(lo),hi=str(hi),witness=index))
            complete=all(v['witness'] is not None for v in pieces)
            if require:assert complete,(obj,side,[v for v in pieces if v['witness'] is None])
            floor=F(39,32)
            for v in pieces:
                j=v['witness']
                if j is None or F(selected[j]['lower'])<=REFERENCE[obj]:break
                floor=F(v['hi'])
            low=min((selected[v['witness']]['lower'] for v in pieces if v['witness'] is not None),default=0.)
            z['classes'].append(dict(objective=obj,side=side,complete=complete,closed=sum(v['witness'] is not None for v in pieces),
                                     lower=low if complete else None,floor=str(floor),pieces=pieces))
    z['complete']=all(q['complete'] for q in z['classes'])
    if z['complete']:
        z['minima']={o:min(q['lower'] for q in z['classes'] if q['objective']==o) for o in BASE}
        z['lengths']={o:str(min(F(q['floor']) for q in z['classes'] if q['objective']==o)) for o in BASE}
        ids={v['witness'] for q in z['classes'] for v in q['pieces']}
        z['used']=len(ids)
        z['primary_cells']=sum(selected[i]['primary_cells'] for i in ids)
        z['other_cells']=sum(selected[i]['other_cells'] for i in ids)
    else:
        z['open']=[(q['objective'],q['side'],v['lo'],v['hi']) for q in z['classes'] for v in q['pieces'] if v['witness'] is None]
    if require:
        (OUT/'census.json').write_text(json.dumps(z,indent=1)+'\n')
    print({k:v for k,v in z.items() if k not in ('classes','witnesses')},len(selected),flush=True)
    return z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--require',action='store_true');p.add_argument('--symbolic',action='store_true')
    a=p.parse_args()
    if a.symbolic:print(symbolic())
    else:joined(a.require)
