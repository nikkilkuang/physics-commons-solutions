"""Verify all heat-identity tangents independently using gamma integrals and polynomial bounds."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from flint import arb, arb_poly, ctx

from ambient import bounds
from certify import CFP, PI, X2, X4, X5, XI2DER
from embed_convex_heat import generate
from verify_spectral import A


def data(source):
    src=json.loads(source.read_text())
    d=src['degree'];coeff=list(map(F,src['coefficients']))
    v,b=coeff[:d+1],coeff[d+1:]
    cv,cp=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X4*X5)) if src['objective']=='Wilson' else (arb(0),1/(X4*X5))
    cv0=-arb(1)/5-CFP
    base=cv*cv0+cp*(X2*cv0-arb(5)/8-XI2DER)
    for j in range(1,d+1,2):
        base-=A(v[j])
        base+=A(b[j])*(arb(5)/6-PI/6*(1+arb(2*j)/3))
    x=arb_poly([0,1]);out=[]
    for s in range(4):
        p=1+s//2;n=arb(5)/2 if p==1 else arb(3)
        L=[arb_poly([1]),1-(2/n)*x]
        for j in range(1,d):
            L.append(((2*j+n-2*x)*L[-1]-j*L[-2])*(1/(j+n)))
        sign=lambda j: 1 if s%2==0 else -(-1)**j
        pol=-sum((sign(j)*A(t)*q for j,(t,q) in enumerate(zip(v if p==1 else b,L))),arb_poly([]))
        ker=({2.5:cv,1:cp,1.5:-cp/4} if s==0 else
             {0:cv,1:-cp/4,1.5:cp} if s==1 else {-1:2*cp} if s==2 else {4:2*cp})
        if p==1:
            for j,t in enumerate(b):
                u,w=(1,1.5) if s==0 else (1.5,1)
                ker[u]-=A(t)/2;ker[w]+=A(t)*(-1)**j/2
        ker={a:b for a,b in ker.items() if b}
        out.append((pol,ker))
    return base,out,src


def independent_jets(pol,ker,p):
    x=arb_poly([0,1]);m=p-1
    one=(x+m)*pol-x*pol.derivative()
    two=(x*x+2*m*x+m*(m+1))*pol-(2*x*x+2*m*x)*pol.derivative()+x*x*pol.derivative().derivative()
    for a,v in ker.items():
        one+=v
        two+=v*(x+a+1+2*m)
    return [(pol,ker),(one,{a:(m+a)*v for a,v in ker.items()}),
            (two,{a:(a*(a+1)+2*m*a+m*(m+1))*v for a,v in ker.items()})]


@lru_cache(30000)
def gamma_at(a,x):
    y=arb(x)
    return y.exp()*y.gamma_upper(a)/(y**a)


def certify(pol,ker,start):
    # Direct linear interpolation err <= width^2 sup |f''|/8. The kernel S_a
    # is completely monotone; its positive second derivative decreases.
    from math import ceil
    def value(x):
        return pol(arb(x))+sum((v*gamma_at(a,x) for a,v in ker.items()),arb(0))
    def second(x):
        return sum((abs(v)*(gamma_at(a+2,x)-2*gamma_at(a+1,x)+gamma_at(a,x)) for a,v in ker.items()),arb(0))
    for right in (40,54,76,104,144,256):
        z=pol(arb_poly([right,1]))
        if all(z[j]>=0 for j in range(1,len(z))) and z[0]+sum((v*gamma_at(a,right) for a,v in ker.items() if v<0),arb(0))>0:break
    else:raise ArithmeticError('uncertified tail')
    n=ceil((right-start)/.6)
    grid=[start+(right-start)*j/n for j in range(n)]+[float(right)]
    stack=list(zip(grid,grid[1:]))
    curv=pol.derivative().derivative();least=float('inf');cells=0
    while stack:
        l,h=stack.pop()
        m=(arb(l)+h)/2;rad=(arb(h)-l)/2
        coeff=curv(arb_poly([m,rad]))
        bound=sum((abs(t) for t in coeff),arb(0))+second(l)
        lower=min(value(l).lower(),value(h).lower())-(arb(h)-l)**2*bound/8
        if lower>0:
            least=min(least,bounds(lower)[0]);cells+=1
        else:
            assert h-l>1e-10,(l,h,str(lower))
            mid=(l+h)/2;stack.extend(((l,mid),(mid,h)))
    return dict(cells=cells,tail=right,least=least)


def audit(table,header=None):
    sources=json.loads((table/'sources.json').read_text())
    base=(table/'base.txt').read_text().split()
    with (table/'table.txt').open() as f:
        den,cap,unit,mat=map(int,f.readline().split())
        tab=np.loadtxt(f,dtype=np.int64).reshape(4,den*cap+1,2,2)
    assert (den,cap,unit,mat)==(256,36,2**25,2**18)
    records=[]
    for o,src in enumerate(sources):
        constant,forms,config=data(table.parent/src)
        assert config['minimum']==1 and config['objective']==('Wilson' if o else 'E3')
        upper=arb('26.231529092' if o else '68.831070127')
        assert arb(float(base[o])) < constant-upper
        for s,(pol,ker) in enumerate(forms):
            p=1+s//2
            proofs=[certify(P,K,bounds(p*PI)[0]) for P,K in independent_jets(pol,ker,p)]
            tested=0;least=[float('inf')]*2
            for i in range(den//p,cap*den+1):
                r=arb(max(i,den))/den
                if p==2:r=r.sqrt()
                x=p*PI*r;exp=(-x).exp()
                # Differentiate the original unscaled polynomial/gamma expression directly.
                gammas={a:x.gamma_upper(arb(a))/x**a for a in set(ker)|{a+1 for a in ker}}
                raw=exp*pol(x)+sum((v*gammas[a] for a,v in ker.items()),arb(0))
                val=raw/r**(p-1)
                derivative=(exp*(pol(x)-pol.derivative()(x))+sum((v*gammas[a+1] for a,v in ker.items()),arb(0)))
                slope=p*PI*derivative/r**(p-1)+(p-1)*val/r
                lhs=unit*(val+r*slope)-int(tab[s,i,o,0])
                rhs=int(tab[s,i,o,1])-unit*slope/p
                assert lhs>=0 and rhs>=0,(o,s,i,str(lhs),str(rhs))
                least[0]=min(least[0],bounds(lhs)[0]);least[1]=min(least[1],bounds(rhs)[0])
                tested+=1
            records.append(dict(objective=config['objective'],slot=s,tests=proofs,knots=tested,integer_slack=least))
            print(o,s,tested,[q['cells'] for q in proofs],flush=True)
    if header:assert generate(table)==header.read_text()
    (table/'independent.json').write_text(json.dumps(records,indent=1)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('table',type=Path);p.add_argument('--header',type=Path)
    a=p.parse_args();ctx.prec=177;audit(a.table,a.header)
