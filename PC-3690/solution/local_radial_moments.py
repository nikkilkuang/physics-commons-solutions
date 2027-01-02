"""Joint second-through-fourth angular moments for D-orbit radial isolation."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from math import factorial
from pathlib import Path

import numpy as np
from flint import arb, ctx, fmpz_mat

from ambient import bounds
from flat_support import DATA
from geodesic_moments import problem

OUT=DATA/'local_d_annuli'


def load(name):
    return json.loads((DATA/name).read_text())


def exact(x):
    x=Fraction(x)
    return arb(x.numerator)/x.denominator


@lru_cache(None)
def coefficients(ob):
    model=problem('D5')
    name=('D5','D5dual')[ob//2];obj=('E3','Wilson')[ob%2]
    h=load('certificates.json')['forms'][name][obj]
    cub=load('d_balls.json')['results'][ob//2]
    assert cub['lattice']==name
    a,b,c=map(arb,cub['cubics'][ob%2])
    pol=[[arb(0) for j in range(model.n)] for m in range(3)]
    def index(*entries):
        coords=tuple(sorted(model.coord.index(tuple(sorted(v))) for v in entries))
        return model.tag[coords]
    for i in range(5):
        d=(i,i)
        pol[0][index(d,d)]+=arb(h[1])
        pol[1][index(d,d,d)]+=a
        for j in range(i):
            o=(i,j);pol[0][index(o,o)]+=2*arb(h[2])
            for v in ((i,i),(j,j)):pol[1][index(v,o,o)]+=b
    for i,j,k in combinations(range(5),3):
        pol[1][index((i,j),(j,k),(i,k))]+=6*c
    for row in load('radial_polynomial_4.json')['orbits']:
        lo,hi=row['coeff'][ob];i=model.tag[tuple(row['key'])]
        assert len(model.represented[i])==row['multiplicity'] and pol[2][i].is_zero()
        pol[2][i]=row['multiplicity']*arb(lo).union(arb(hi))
    return pol


def weights(ob,mid,product):
    q,c,k=coefficients(ob)
    return [z+exact(mid/2)*y+exact(product/6)*x for z,y,x in zip(q,c,k)]


def matrix_proposal(c):
    D=problem('D5');_,_,y,blocks=D.minimum([float(x.mid()) for x in c],True)
    den=2**34
    def ints(A):
        assert np.max(abs(A))*den<2**52
        return np.rint(A*den).astype(np.int64).tolist()
    return dict(den=den,y=ints(y),gram=[ints(A) for A in blocks])


def gram_bound(c,w):
    D=problem('D5');den=w['den'];y=w['y']
    assert den>0 and len(y)==len(D.rhs) and len(w['gram'])==len(D.blocks)
    delta=[int(z)*den for z in D.equations.T@np.asarray(y,dtype=object)]
    for ids,raw in zip(D.blocks,w['gram']):
        U=fmpz_mat(raw);V=U*U.transpose()
        assert len(ids)==V.nrows() and ids.ndim==2
        for i in range(len(ids)):
            for j in range(len(ids)):
                delta[ids[i,j]]-=int(V[i,j])
    r=[a+arb(b)/den**2 for a,b in zip(c,delta)]
    return r[0]-sum((abs(x) for x in r[1:]),arb(0))-arb(sum(int(t)*b for t,b in zip(D.rhs,y)))/den


def remaining(ob,h):
    r=exact(h);z=load('radial_tensor_8.json')
    total=arb(0)
    for k in range(5,9):
        f=load(f'radial_flatten_{k}.json')
        assert f['cutoffs']==z['cutoffs']
        total+=min(arb(0),arb(f['global_min'][ob]))*r**(k-2)/factorial(k-1)
    outer=[];omitted=[]
    for R,vals in z['outer_mass'].items():
        v=exact(R);t=r/v
        assert t<1
        outer.append((arb(vals[0][ob])/v**2*t**7*(9-8*t)/(1-t)**2).upper())
    for R,vals in z['omitted_mass'].items():
        v=exact(R)
        omitted.append((arb(vals[1][ob])/v**2*sum(k*(r/v)**(k-2) for k in range(4,9))).upper())
    return total-min(outer)-min(omitted)


def check(ob,l,h):
    parts=[]
    for mid,pair in [(l,l*l),((l+h)/2,l*h),(h,h*h)]:
        c=weights(ob,mid,pair);w=matrix_proposal(c)
        b=gram_bound(c,w)
        parts.append(dict(lower=bounds(b)[0],gram=w))
    rem=remaining(ob,h)
    return dict(objective_index=ob,lo=str(l),hi=str(h),coefficients=parts,
                remainder=bounds(rem)[0],lower=bounds(min(arb(v['lower']) for v in parts)+rem)[0])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--start',type=int,default=12);p.add_argument('--stop',type=int,default=22)
    p.add_argument('--den',type=int,default=64);p.add_argument('--objectives',type=int,nargs='+',default=[0,2])
    a=p.parse_args();ctx.prec=160;OUT.mkdir(exist_ok=True)
    for ob in a.objectives:
        for i in range(a.start,a.stop):
            z=check(ob,Fraction(i,a.den),Fraction(i+1,a.den))
            (OUT/f'angular_{ob}_{i}_{a.den}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
            print(ob,i,a.den,z['lower'],[v['lower'] for v in z['coefficients']],z['remainder'],flush=True)
            if z['lower']<=0:break
