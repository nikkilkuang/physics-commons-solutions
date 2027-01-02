"""Exact facet spectra and two trace bounds for neighborhoods of the D centers."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json
import sympy as sp
from flint import arb, ctx

ctx.prec=170
DIM=5
PAIRS=list(combinations(range(DIM),2))
RAYS=[]
for i,j in PAIRS:
    for sign in (-1,1):
        v=sp.zeros(5,1);v[i]=1;v[j]=sign
        RAYS.append(v*v.T)
FACES=[]
for i in range(5):
    J=sorted(set(range(5))-{i})
    for signs in product((-1,1),repeat=4):
        f=sp.zeros(5);f[i,i]=1
        for j,e in zip(J,signs):
            f[i,j]=f[j,i]=sp.Rational(e,2)
        FACES.append((0,f))
    for signs in product((-1,1),repeat=6):
        f=sp.eye(5);f[i,i]=-1
        for (j,k),e in zip(combinations(J,2),signs):
            f[j,k]=f[k,j]=e
        FACES.append((1,f))


def evaluate():
    x=sp.Symbol('x')
    sqrt5=arb(5).sqrt()
    phi=(1+sqrt5)/2
    spectra={
        x**3*(x*x-x-1):[(1-sqrt5)/2,(1+sqrt5)/2,arb(0),arb(0),arb(0)],
        (x-2)**3*(x+1)*(x+2):list(map(arb,[-2,-1,2,2,2])),
        x*(x-2)*(x+1)*(x*x-2*x-4):[1-sqrt5,arb(-1),arb(0),arb(2),1+sqrt5],
        x**3*(x-4)*(x+1):list(map(arb,[-1,0,0,0,4]))
    }
    lookup={str(sp.Poly(k,x).all_coeffs()):(sp.factor(k),v) for k,v in spectra.items()}
    counts=Counter();records={}
    idx=[(i,j) for i in range(DIM) for j in range(i,DIM)]
    rayvec=sp.Matrix([[r[i,j] for i,j in idx] for r in RAYS])
    assert rayvec.rank()==15 and len(FACES)==400
    for kind,f in FACES:
        co=str(f.charpoly(x).all_coeffs())
        fac,eig=lookup[co];name=str(fac);counts[name]+=1
        if name not in records:
            products=[sp.trace(f*r) for r in RAYS]
            assert min(products)==0
            active=[i for i,y in enumerate(products) if y==0]
            assert rayvec[active,:].rank()==14
            t=arb(1) if kind==0 else arb(1)/3
            assert all(1+t*z>0 for z in eig)
            d=2*sum(((1+t*z).sqrt() for z in eig),arb(0))-10
            if kind==0:
                assert abs(d-(2*sqrt5-4))<arb('1e-44')
            else:
                assert d>arb('0.53')
            records[name]={'parameter':str(Fraction(1) if not kind else Fraction(1,3)),
                           'lower_bound':str(d),'active_generators':len(active)}
    radius=arb(2).sqrt()*phi.log()
    assert radius>arb('0.68053628937') and radius<arb(2).log()
    assert 2*(radius.cosh()-1)<arb(1)/2<arb(17)/25
    exact=sp.eye(5)+FACES[0][1]
    assert exact.det()==1 and len(counts)==4
    return dict(facets=len(FACES),spectra=records,counts=counts,shape_radius=str(2*sqrt5-4),
                log_radius=str(radius),shape_at_log_radius_upper=str(2*(radius.cosh()-1)))


if __name__=='__main__':
    rec=evaluate()
    (Path(__file__).parent/'data'/'d_cone_radius.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec,indent=2))
