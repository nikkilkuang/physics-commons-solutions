"""Independent projected-angle and high-radius checks for the least-plane bounds."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import floor
from pathlib import Path

import sympy as sp
from flint import arb, arb_mat, ctx

from ambient import bounds
from check_axis_functional import Radial
from check_polar_survey import kernel_data, matrix, gamma_value
from plane_angle_check import ProjectedProof
from rank23_heat import circle_moment, block_operator
from verify_spectral import A, PI


def verify_identities():
    x,y,L,T=sp.symbols('x y L T')
    for k in range(7):
        actual=sum(sp.Rational(c.numerator,c.denominator)*(x+y)**a*(x*y)**b
                   for (a,b),c in circle_moment(k).items())
        var=y
        avg=sum(sp.binomial(k,j)*y**(k-j)*(x-y)**j*sp.binomial(2*j,j)/4**j for j in range(k+1))
        assert sp.expand(actual-avg)==0
    tests=0
    for p,k,exponent in product((1,2),range(5),range(7)):
        co=block_operator(p,k)
        for u,v in [(F(1,7),F(4,5)),(F(1,2),F(1)),(F(0),F(0))]:
            M=u+(v if p==2 else 0);N=u*v if p==2 else 0
            expected=sum(sum(c*exponent**j for j,c in enumerate(row))*M**a*N**b
                         for (a,b),row in co.items())
            # Power a charge by a nonnegative integer and differentiate its exact exponential sum.
            pol=sp.Poly((1+sp.Rational(M)*(T-1)+sp.Rational(N)*(T-1)**2)**exponent,T)
            value=sum(c*(i[0]-sp.Rational(2*p*exponent,5))**k for i,c in pol.terms())
            assert sp.Rational(expected)==value
            tests+=1
    return dict(circle_degrees=7,block_checks=tests)


def rows(model,s,tag):
    u,v=sp.symbols('u v')
    # Reversing the interpolation of the sum at fixed product gives a different angular polynomial.
    if tag==0: M,N=u,0
    elif tag==1: M,N=2-u,1-u
    elif tag==2: M,N=1+u**2-(1-u)**2*v,u**2
    else: M,N=1-u**2+(1-u)**2*v,(1-u)**2*v
    out={}
    for (a,b),f in model.res[s].items():
        for power,c in sp.Poly(M**a*N**b,u,v).terms():
            if c:
                out[power]=out.get(power,Radial()).plus(f.scale(int(c)))
    return out


def bands(m,s,l,h):
    p=s//2+1
    same=(s%2==m.o)
    u=arb(l)/(p*PI);v=arb(h)/(p*PI)
    out=[]
    def add(tag,a,b):
        if a>b or a>1 or b<0:
            return
        out.append((tag,max(0.,bounds(a)[0]),min(1.,bounds(b)[1]),0.,float(tag in (2,3))))
    if p==1:
        if same:add(0,arb(0),(v-1)/v)
        else:add(0,m.q/(v*m.hi**2),arb(1))
        if not v<m.cut[0]:
            add(0,arb(int(same)),arb(int(same)))
    else:
        if same:
            add(1,m.q/v**2,arb(1))
            add(3,m.q.sqrt()/(m.hi*v),arb(1))
        else:
            add(0,(m.q/m.hi/v)**2,arb(1))
            top=int((m.hi*v).upper().ceil().unique_fmpz())
            for j in range(1,top+1):
                add(2,arb(j)/(m.hi*v),arb(j)/(m.lo*u))
        if not v<m.cut[1]:
            add(int(same),arb(0),arb(0))
    return out


@lru_cache(12000)
def conversion(exponents,a,b,c,d):
    deg=max(i for i,j in exponents);deg2=max(j for i,j in exponents)
    m=matrix(a,b,deg);n=matrix(c,d,deg2)
    return arb_mat([[m[u,i]*n[v,j] for i,j in exponents]
                    for u in range(1 if a==b else deg+1) for v in range(1 if c==d else deg2+1)])


def packed(p,t):
    if p==1:
        return (1+2*t.sqrt())**5
    # Every ordered Gauss pair lives in these two Euclidean balls when the systole exceeds one.
    r=(2*t/arb(3).sqrt()).sqrt()
    return (1+2*r)**5*(1+2*(t**2+r**2/4).sqrt())**5


def tail(m,s,T):
    p=s//2+1
    def cost(k):
        rad=arb(0)
        for (a,b),f in m.res[s].items():
            rad+=2**a*(sum((abs(c)*arb(k+1)**i for i,c in enumerate(f.p)),arb(0))
                         +sum((abs(c)*gamma_value(j,k) for j,c in f.k.items()),arb(0)))
        return (-arb(k)).exp()*rad*packed(p,(k+1)/(PI*p))
    degree=max([0]+[f.p.degree() for f in m.res[s].values()])
    assert T>8 and degree<=20
    ans=sum((cost(k) for k in range(T,T+5)),arb(0))
    ratio=((arb(T+7)/(T+6))**(10+degree))/arb(1).exp()
    assert ratio<1
    return ans+cost(T+5)/(1-ratio)


def finite(m,s,T,budget):
    p=1+s//2
    base=bounds(PI*p*(m.q if p==1 else m.lo))[0]
    div=[base,*map(float,range(floor(base)+1,T+1))]
    todo=[(a,b,0) for a,b in zip(div,div[1:])]
    functions={tag:rows(m,s,tag) for tag in ([0] if p==1 else [1,3] if m.o==s%2 else [0,2])}
    radial=angles=0
    while todo:
        l,h,depth=todo.pop()
        if depth>30:
            raise ArithmeticError((s,l,h,'radial'))
        k=floor(l)
        allow=arb(0) if k<20 else budget/T*arb(k).exp()/packed(p,(k+1)/(PI*p))
        factor=(arb(h)-arb(l))**2/8
        cached={}
        accepted=True;hits=0
        for tag,a,b,c,d in bands(m,s,l,h):
            if tag not in cached:
                fs=functions[tag]
                cached[tag]=kernel_data(list(fs.values()),l,h)
            E,P,C,K=cached[tag]
            exps=tuple(functions[tag])
            ab=[(a,b,c,d,0)]
            while ab:
                a,b,c,d,j=ab.pop()
                B=conversion(exps,a,b,c,d);ends=B*E;pol=B*P;ker=B*C
                e=[]
                for i in range(B.nrows()):
                    dev=sum((abs(pol[i,jj]) for jj in range(pol.ncols())),arb(0))
                    dev+=sum((abs(ker[i,jj])*v for jj,v in enumerate(K)),arb(0))
                    e.append(min(ends[i,0].lower(),ends[i,1].lower())-factor*dev+allow)
                if min(v.lower() for v in e)>0:
                    hits+=1;continue
                n=1 if c==d else max(v for u,v in exps)+1
                if j>=12 or (a==b and c==d) or any(not e[jj]>0 for jj in [0,n-1,len(e)-n,len(e)-1]):
                    accepted=False;break
                if b-a>d-c:
                    mid=(a+b)/2;ab.extend([(a,mid,c,d,j+1),(mid,b,c,d,j+1)])
                else:
                    mid=(c+d)/2;ab.extend([(a,b,c,mid,j+1),(a,b,mid,d,j+1)])
            if not accepted:break
        if accepted:
            angles+=hits;radial+=1
        else:
            mid=(l+h)/2
            todo.extend([(l,mid,depth+1),(mid,h,depth+1)])
    return radial,angles


def audit(job):
    f,out=job
    dest=out/(f.stem+'_angles.json')
    if dest.exists():
        return dest.name,'saved'
    ctx.prec=184
    z=json.loads(f.read_text());m=ProjectedProof(z)
    first=json.loads(f.with_name(f.stem+'_sign.json').read_text())
    T=int(first['T']);budget=A(F(first['budget'])+F(1,2000))
    loss=budget
    info=[]
    for s in range(4):
        nr,na=finite(m,s,T,budget/4)
        t=tail(m,s,T)
        info.append(dict(radial=nr,angular=na,tail=bounds(t)[1]));loss+=t
    res=dict(source=f.name,T=T,offset=bounds(m.offset)[0],loss=bounds(loss)[1],slots=info)
    dest.write_text(json.dumps(res)+'\n')
    return dest.name,sum(v['radial'] for v in info),res['loss']


if __name__=='__main__':
    pa=argparse.ArgumentParser()
    pa.add_argument('files',type=Path,nargs='+')
    pa.add_argument('--out',required=True,type=Path)
    pa.add_argument('--jobs',type=int,default=3)
    args=pa.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    print(verify_identities(),flush=True)
    with ProcessPoolExecutor(args.jobs) as pool:
        for job in as_completed([pool.submit(audit,(f,args.out)) for f in args.files]):
            print(job.result(),flush=True)
