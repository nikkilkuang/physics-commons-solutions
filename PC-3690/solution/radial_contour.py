"""Cauchy remainder on an ellipse, using signed-permutation shell averages."""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
from math import comb, factorial, prod
from pathlib import Path

from flint import arb, ctx
import numpy as np
from scipy.optimize import linprog

from ambient import bounds
from certify import X4,X5,PI
from d_balls import kernels

D=Path(__file__).resolve().parent/'data'
OUT=D/'local_d_annuli'
SCALE=512
DEN=2**20


def exact(q):return arb(q.numerator)/q.denominator


def data(name):return json.loads((D/name).read_text())


@lru_cache(None)
def table_mass(ob,p,index,dual):
    c=arb(index)/SCALE
    assert c>0
    B=arb(30 if p==1 else 14)
    exponent=p*PI*(c if p==1 else c.sqrt())
    if p==1:
        assert exponent*B-1>1
        pop=(1+2*(B+1).sqrt())**5/2
        ratio=((B+2)/(B+1))**arb('2.5')*(-exponent).exp()
    else:
        assert (exponent*B-3)*c.sqrt()*B>2
        # Count the first Gauss vectors together; their primitive axes and
        # possible index lifts give the displayed four-dimensional factor.
        pop=(1+2*(2*(B+1)/arb(3).sqrt()).sqrt())**5*(1+2*(B+1))**4/4
        ratio=((B+2)/(B+1))**arb('6.5')*(-exponent).exp()
    assert 0<ratio<1
    tail=pop*(-exponent*B).exp()/(1-ratio)
    M=arb(0)
    for name,z in data('radial_mass.json').items():
        scale=arb(z['det']).root(5)**(-p)
        du=(name=='D5dual')!=(ob==2)
        if du!=dual:continue
        terms=[(1,arb(1)/4 if du else arb(1)),(1.5,arb(1) if du else arb(1)/4)] if p==1 else [(4 if du else -1,arb(1))]
        for kind,weight in terms:
            total=tail
            for key,mu in z['table'][p-1]:
                total+=mu*kernels(c*scale*key,kind,p,0)[0]
            M+=weight*total
    return (M/(X4*X5)).upper()


def quadratic_floor(b,c,l,h):
    terms=[b*l+c*l*l,b*h+c*h*h]
    if c>0 and not (2*c*l>-b or 2*c*h<-b):
        terms.append(-b*b/(4*c))
    return min(v.lower() for v in terms)


def mass_piece(p,theta,a,b,ob,count):
    bp=(arb(p*(5-p))/5).sqrt()
    real=exact(a)*theta.cos()
    imag=exact(b)*theta.sin()
    rows=[]
    for j in range(count):
        l=arb(2*j-count)/count;h=arb(2*j+2-count)/count
        t=bp*l.union(h)
        indices=[]
        mass=arb(0)
        for dual,sgn in ((False,1),(True,-1)):
            low=((sgn*real*t).exp()*(imag*t).cos()).lower()
            idx=int((low*SCALE).floor().unique_fmpz());assert idx>=24
            indices.append(idx)
            mass+=table_mass(ob,p,idx,dual)
        rows.append((l,h,indices,mass))
    m=np.array([float((l+h)/2) for l,h,i,y in rows])
    y=np.array([float(t[3]) for t in rows])
    res=linprog([1.,0.,.25],A_ub=-np.column_stack((np.ones(len(m)),m,m*m)),b_ub=-y,
                bounds=[(None,None)]*3,method='highs')
    assert res.success
    bn,cn=[int(round(v*DEN)) for v in res.x[1:]]
    B=arb(bn)/DEN;C=arb(cn)/DEN
    intercept=max((v-quadratic_floor(B,C,l,h)).upper() for l,h,_,v in rows)
    upper=(intercept+C/4).upper()
    return dict(b=bn,c=cn,den=DEN,indices=[r[2] for r in rows],upper=bounds(upper)[1])


def build(a,b,angles,ts):
    dest=OUT/f'paired_contour_{a.numerator}_{a.denominator}_{b.numerator}_{b.denominator}_{angles}_{ts}.json'
    if dest.exists():return json.loads(dest.read_text()),dest
    tab=[]
    for k in range(angles):
        th=PI*arb(k).union(arb(k+1))/(2*angles)
        tab.append([[mass_piece(p,th,a,b,ob,ts) for p in (1,2)] for ob in (0,2)])
    values={f'{ob}_{p}_{du}_{idx}':bounds(table_mass(ob,p,idx,bool(du)))[1] for k in tab for ob,bank in zip((0,2),k)
            for p,t in zip((1,2),bank) for both in t['indices'] for du,idx in enumerate(both)}
    doc=dict(a=str(a),b=str(b),bins=angles,phases=ts,grid=SCALE,masses=values,rows=tab)
    dest.write_text(json.dumps(doc,separators=(',',':'))+'\n')
    return doc,dest


def outer(z,ob,l,h,N):
    A=exact(Fraction(z['a']));B=exact(Fraction(z['b']))
    total=arb(0);r=exact(l).union(exact(h));num=z['bins']
    for k,slot in enumerate(z['rows']):
        angle=PI*arb(k).union(arb(k+1))/(2*num)
        co,si=angle.cos(),angle.sin()
        mag=(B*B+(A*A-B*B)*co**2).sqrt()
        speed=(B*B+(A*A-B*B)*si**2).sqrt()
        assert mag>r
        allmass=sum(arb(x['upper']) for x in slot[ob//2])
        for sign in (-1,1):
            rr=sign*A*co;ii=B*si
            # (N+1-Nr/z)/(1-r/z)^2 = z ((N+1)z-Nr)/(z-r)^2.
            dist=(rr-r)**2+ii**2
            assert dist>0
            factor=(((N+1)*rr-N*r)**2+((N+1)*ii)**2).sqrt()/dist
            total+=speed*allmass*factor/mag**(N+1)
    return (total*exact(h)**(N-1)/(2*num)).upper()


@lru_cache(None)
def norm_floor(k,ob):
    if k<9:return arb(data(f'radial_flatten_{k}.json')['global_min'][ob])
    doc=data(f'radial_high_polynomial_{k}.json');assert doc['cutoffs']==[12,5.]
    from itertools import combinations_with_replacement
    co=list(combinations_with_replacement(range(5),2));total=arb(0)
    for x in doc['orbits']:
        key=x['key'];n=x['multiplicity'];a,b=x['coeff'][ob]
        m=factorial(k)//prod(factorial(j) for j in Counter(key).values())
        off=sum(co[j][0]!=co[j][1] for j in key)
        total+=n*max(abs(arb(a)),abs(arb(b)))**2/(m*(2**off))
    return -total.sqrt().upper()


def remainder(doc,ob,l,h,n):
    r=exact(h);upper=outer(doc,ob,l,h,n)
    finite=sum(min(arb(0),norm_floor(k,ob))*r**(k-2)/factorial(k-1) for k in range(7,n+1))
    missing=[]
    for v,row in data('radial_tensor_8.json')['omitted_mass'].items():
        R=exact(Fraction(v))
        missing.append((arb(row[1][ob])/R**2*sum(k*(r/R)**(k-2) for k in range(4,n+1))).upper())
    return bounds(finite)[0],bounds(upper)[1],bounds(min(missing))[1]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--a',default='2');p.add_argument('--b',default='9/8')
    p.add_argument('--angles',type=int,default=64);p.add_argument('--phases',type=int,default=48)
    p.add_argument('--orders',type=int,nargs='+',default=[8]);p.add_argument('--start',type=int,default=18)
    p.add_argument('--stop',type=int,default=30);p.add_argument('--den',type=int,default=64)
    a=p.parse_args();ctx.prec=160
    doc,f=build(Fraction(a.a),Fraction(a.b),a.angles,a.phases)
    rows=[]
    import gzip
    for ob in (0,2):
        for j in range(a.start,a.stop):
            l,h=Fraction(j,a.den),Fraction(j+1,a.den)
            src=OUT/f'six_{ob}_{l.numerator}_{l.denominator}_{h.numerator}_{h.denominator}.json.gz'
            if not src.exists():continue
            poly=min(json.load(gzip.open(src,'rt'))['poly'])
            for n in a.orders:
                v,M,E=remainder(doc,ob,l,h,n)
                floor=bounds(arb(poly)+arb(v)-arb(M)-arb(E))[0]
                rows.append(dict(ob=ob,l=str(l),h=str(h),n=n,poly=poly,flatten=v,outer=M,omitted=E,lower=floor))
                print(ob,l,h,n,poly,v,M,E,floor,flush=True)
    tag='_'.join(map(str,a.orders))
    (OUT/f'{f.stem}_bounds_{tag}_{a.start}_{a.stop}_{a.den}.json').write_text(json.dumps(rows,indent=1)+'\n')
