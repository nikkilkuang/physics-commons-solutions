"""Exact parity-block Schur bounds for the third-weight high Taylor tensors."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from math import factorial, isqrt, prod
import json
from pathlib import Path

from flint import arb, ctx
import numpy as np

from ambient import bounds

DATA=Path(__file__).resolve().parent/'data'
OUT=DATA/'local_d_annuli'
CO=list(combinations_with_replacement(range(5),2))
PERM=np.array([[CO.index(tuple(sorted((p[i],p[j])))) for i,j in CO] for p in permutations(range(5))],np.int64)
DIG=np.array([1<<(4*i) for i in range(15)],np.int64)
MASK=np.array([(1<<i)^(1<<j) for i,j in CO],np.int64)
U=16


def mult(word):
    return factorial(len(word))//prod(factorial(j) for j in Counter(word).values())


def parts(n):
    groups=defaultdict(list)
    for word in combinations_with_replacement(range(15),n):
        mask=int(np.bitwise_xor.reduce(MASK[list(word)]))
        groups[mask].append((sum(1<<(4*i) for i in word),mult(word)))
    return {k:(a[:,0],a[:,1]) for k,v in groups.items() for a in [np.array(v,np.int64)]}


def packet(n):
    name='radial_high_polynomial_' if n>8 else 'radial_polynomial_'
    doc=json.loads((DATA/f'{name}{n}.json').read_text())
    packed=[];ids=[]
    for j,z in enumerate(doc['orbits']):
        t=z['key'];vals=np.unique(DIG[PERM[:,t]].sum(axis=1))
        assert len(t)==n and len(vals)==z['multiplicity']
        packed.extend(vals.tolist());ids.extend([j]*len(vals))
    p=np.argsort(packed);v=np.array(packed,dtype=np.int64)[p]
    assert np.all(np.diff(v)>0)
    return doc['orbits'],v,np.asarray(ids,dtype=np.int64)[p]


def ceiling(z,ob,w):
    word=z['key'];m=mult(word);odd=sum(CO[i][0]!=CO[i][1] for i in word)
    a=Fraction(max(map(abs,z['coeff'][ob])))*U
    return 1+isqrt((a.numerator*a.numerator*w)//(a.denominator*a.denominator*m*m*2**odd))


def proposed(A):
    x=np.ones(len(A))
    B=A.astype(float)
    for _ in range(18):
        y=B.T@x;y/=max(1.,y.max())
        x=B@y;x/=max(1.,x.max())
    xi=np.maximum(1,np.rint(32768*x)).astype(np.int64)
    yi=np.maximum(1,np.rint(32768*y)).astype(np.int64)
    return xi,yi


def test(A,x,y):
    assert min(x.min(),y.min())>0 and min(A.flat)>=0
    assert max(A.shape)*int(A.max())*max(int(x.max()),int(y.max()))<2**62
    a,b=A@y,A.T@x
    e=max(Fraction(int(v),int(z)) for v,z in zip(a,x))
    f=max(Fraction(int(v),int(z)) for v,z in zip(b,y))
    return e*f/U**2


def run(n):
    L=parts(n//2);R=parts(n-n//2)
    orbits,vals,ids=packet(n);z={}
    factors=sorted({int(x)*int(y) for _,v in L.values() for x in set(v)
                    for _,w in R.values() for y in set(w)})
    slot=np.zeros(max(factors)+1,dtype=np.int64);slot[factors]=np.arange(len(factors))
    tab=np.array([[[ceiling(row,ob,w) for w in factors] for row in orbits] for ob in (0,2)],dtype=np.int64)
    worst=[Fraction(0),Fraction(0)]
    for mask in sorted(set(L)&set(R)):
        a,am=L[mask];b,bm=R[mask];keys=a[:,None]+b;ind=np.searchsorted(vals,keys)
        assert np.all(vals[ind]==keys);orb=ids[ind];w=slot[am[:,None]*bm]
        rows=[]
        for j in range(2):
            A=tab[j,orb,w]
            x,y=proposed(A);rr=test(A,x,y);worst[j]=max(worst[j],rr)
            rows.append(dict(left=x.tolist(),right=y.tolist(),square=str(rr)))
        z[str(mask)]=rows
    floors=[bounds(-(arb(w.numerator)/w.denominator).sqrt())[0] for w in worst]
    doc=dict(degree=n,unit=U,orbits=len(orbits),monomials=len(vals),blocks=z,absolute_lower=floors)
    (OUT/f'schur_{n}.json').write_text(json.dumps(doc,separators=(',',':'))+'\n')
    print(n,len(vals),len(z),len(factors),floors,flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('orders',nargs='+',type=int);a=p.parse_args()
    ctx.prec=180
    for n in a.orders:run(n)
