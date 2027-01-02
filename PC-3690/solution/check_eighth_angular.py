"""Rebuild the degree-eight angular certificates from their integer polynomial squares."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, prod
from pathlib import Path
import gzip, json

from flint import arb, ctx

from ambient import bounds
from audit_radial_angular import CO, orbit, physical

DATA = Path(__file__).resolve().parent / 'data'
OUT = DATA / 'local_d_annuli/eight_angular'


def fq(q):
    return arb(q.numerator)/q.denominator


def source(center, radius):
    return OUT / f'local_{center}_{radius.numerator}_{radius.denominator}_1_10.json.gz'


def read(path):
    with gzip.open(path,'rt') as f:return json.load(f)


@lru_cache(None)
def geometry():
    g=read(OUT/'geometry.json.gz')
    trace=[];quadratic=[]
    for i,(j,k) in enumerate(CO):
        if j==k:trace.append(((i,),1))
        quadratic.append(((i,i),1+int(j!=k)))
    equations=[]
    for name,w in g['identities']:
        row=Counter();w=tuple(w)
        if name=='unit':
            assert not w;row[()]=1
        else:
            if name=='norm':row[orbit(w)[0]]-=1
            else:assert name=='trace'
            for tail,weight in (quadratic if name=='norm' else trace):row[orbit(w+tail)[0]]+=weight
        equations.append((row,int(name=='unit')))
    grams=[]
    for basis in g['banks']:
        terms=[]
        for i,u in enumerate(basis):
            for j,v in enumerate(basis[:i+1]):
                poly=Counter()
                for word,alpha in u:
                    for suffix,beta in v:
                        assert len(word)<=4 and len(suffix)<=4
                        pol,volume=orbit(word+suffix)
                        poly[pol]+=int(alpha)*int(beta)*(1+int(i!=j))
                terms.append((i,j,poly))
        grams.append((len(basis),terms))
    return equations,grams


@lru_cache(None)
def physical_coefficients(center):
    base=physical(center)
    result=list(base)
    for order in (7,8):
        row={};doc=json.loads((DATA/f'radial_polynomial_{order}.json').read_text())
        assert doc['degree']==order and doc['cutoffs']==[12,5.]
        for z in doc['orbits']:
            key,vol=orbit(z['key']);assert key not in row and vol==z['multiplicity']
            lo,hi=z['coeff'][center];row[key]=arb(lo).union(arb(hi))*vol
        result.append(row)
    return result


@lru_cache(None)
def monomial_bound(key):
    n=len(key);prod_bound=arb(1)
    for i,m in Counter(key).items():
        a,b=CO[i];prod_bound*=fq(Q(m,n*(1+int(a!=b))))**m
    return prod_bound.sqrt().upper()


def check_endpoint(center,r):
    doc=read(source(center,r));w=doc['gram'];d=w['den']
    assert d>0 and Q(doc['radius'])==r and Q(doc['mu'])==Q(1,10) and doc['center']==center
    E,B=geometry();g=w['equalities'];out=Counter();offset=0
    assert len(E)==len(g) and len(B)==len(w['squares'])
    for (row,target),y in zip(E,g):
        offset+=y*target
        for key,t in row.items():out[key]+=d*y*t
    for (n,rows),M in zip(B,w['squares']):
        assert len(M)==n and len({len(row) for row in M})==1
        for i,j,poly in rows:
            t=sum(a*b for a,b in zip(M[i],M[j]))
            for key,v in poly.items():out[key]-=t*v
    coefficients=defaultdict(lambda:arb(0))
    for i,data in enumerate(physical_coefficients(center)):
        scalar=fq(r**i*Q(9-i,10*factorial(i+1)))
        for key,v in data.items():coefficients[key]+=v*scalar
    for key,v in out.items():coefficients[key]+=arb(v)/d**2
    result=coefficients[()]-arb(offset)/d
    for key,v in coefficients.items():
        if key:result-=abs(v)*monomial_bound(key)
    low=bounds(result)[0]
    assert abs(low-doc['polynomial_lower'])<1e-9
    return dict(radius=str(r),primary=doc['polynomial_lower'],independent=low)


def endpoints(center):
    end=38 if center==0 else 40
    return sorted({*(Q(j,64) for j in range(34,end+1)),Q(2*end-1,128)})


if __name__=='__main__':
    ctx.prec=160
    rows={}
    for center in (0,2):
        rows[str(center)]=[]
        for r in endpoints(center):
            row=check_endpoint(center,r);rows[str(center)].append(row);print(center,row,flush=True)
    (OUT/'endpoint_checks.json').write_text(json.dumps(rows,indent=1)+'\n')
