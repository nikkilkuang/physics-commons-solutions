"""Check the angular polynomials by multiplying the exhibited Gram rows."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
import gzip
from itertools import combinations, permutations, combinations_with_replacement
import json
from math import comb, factorial, nextafter, inf
from pathlib import Path

from flint import arb, ctx

D=Path(__file__).resolve().parent/'data'
O=D/'local_d_annuli'
CO=list(combinations_with_replacement(range(5),2))
PM=[tuple(CO.index(tuple(sorted((p[a],p[b])))) for a,b in CO) for p in permutations(range(5))]
TAGS={}


def read(n):return json.loads((D/n).read_text())


def orbit(word):
    key=tuple(sorted(word))
    if key not in TAGS:
        parity=0
        for j in key:
            a,b=CO[j];parity^=(1<<a)^(1<<b)
        assert parity==0
        copies={tuple(sorted(pm[v] for v in key)) for pm in PM}
        desc=(min(copies),len(copies))
        for w in copies:TAGS[w]=desc
    return TAGS[key]


def ball(x):return arb(x.numerator)/x.denominator


@lru_cache(None)
def physical(ob):
    name=['D5','D5dual'][ob//2]
    h=read('certificates.json')['forms'][name]['E3']
    cubic=list(map(arb,read('d_balls.json')['results'][ob//2]['cubics'][0]))
    data=[defaultdict(lambda:arb(0)) for i in range(5)]
    for j,(a,b) in enumerate(CO):
        data[0][orbit((j,j))[0]]+=(1 if a==b else 2)*arb(h[1 if a==b else 2])
        if a==b:data[1][orbit((j,j,j))[0]]+=cubic[0]
        else:
            for v in (a,b):data[1][orbit((CO.index((v,v)),j,j))[0]]+=cubic[1]
    for i,j,k in permutations(range(5),3):
        edges=[tuple(sorted(v)) for v in ((i,j),(j,k),(k,i))]
        data[1][orbit(tuple(CO.index(e) for e in edges))[0]]+=cubic[2]
    for order in (4,5,6):
        rows=read(f'radial_polynomial_{order}.json')
        assert rows['cutoffs']==[12,5.0]
        for item in rows['orbits']:
            key,n=orbit(tuple(item['key']))
            assert key not in data[order-2] and n==item['multiplicity']
            lo,hi=item['coeff'][ob]
            data[order-2][key]=n*arb(lo).union(arb(hi))
    return data


@lru_cache(None)
def linear_and_grams():
    basis=read('local_d_annuli/angular_polynomial_basis.json')
    assert list(map(tuple,basis['coordinates']))==CO
    equations=[];rhs=[]
    for typ,w in basis['identities']:
        key=tuple(w);row=Counter()
        if typ=='unit':
            assert not key;row[()]=1;target=1
        elif typ=='trace':
            target=0
            for j,(a,b) in enumerate(CO):
                if a==b:row[orbit((*key,j))[0]]+=1
        else:
            assert typ=='norm';target=0;row[orbit(key)[0]]-=1
            for j,(a,b) in enumerate(CO):row[orbit((*key,j,j))[0]]+=1 if a==b else 2
        equations.append(row);rhs.append(target)
    blocks=[]
    for rows in basis['polynomials']:
        gram=[]
        for i,u in enumerate(rows):
            for j,v in enumerate(rows[:i+1]):
                terms=Counter()
                for word,a in u:
                    for other,b in v:
                        assert len(word)<=3 and len(other)<=3
                        terms[orbit(word+other)[0]]+=int(a)*int(b)*(1 if i==j else 2)
                gram.append((i,j,terms))
        blocks.append((len(rows),gram))
    return equations,rhs,blocks


def check_scalar(data,row,pos):
    l,h=map(Fraction,[row['l'],row['h']]);w=row['gram'][pos];den=w['den']
    c=defaultdict(lambda:arb(0))
    for k,co in enumerate(data):
        alpha=sum(Fraction(comb(pos,i)*comb(k,i),comb(4,i))*l**(k-i)*(h-l)**i
                  for i in range(min(k,pos)+1))/factorial(k+1)
        for key,v in co.items():c[key]+=ball(alpha)*v
    E,rhs,B=linear_and_grams();offset=0
    assert len(E)==len(w['linear']) and len(B)==len(w['matrices']) and den>0
    adjustment=Counter()
    for eq,y,t in zip(E,w['linear'],rhs):
        offset+=y*t
        for key,coeff in eq.items():adjustment[key]+=coeff*y*den
    for (n,gram),U in zip(B,w['matrices']):
        assert len(U)==n and all(len(r)==n for r in U)
        for i,j,terms in gram:
            d=sum(a*b for a,b in zip(U[i],U[j]))
            for key,b in terms.items():adjustment[key]-=d*b
    for key,x in adjustment.items():c[key]+=arb(x)/(den*den)
    result=c[()]-arb(offset)/den-sum((abs(v) for k,v in c.items() if k),arb(0))
    # An outward endpoint from each evaluation, retained separately on replay.
    return nextafter(float(result.lower()),-inf)


def check(i,j,den):
    l,h=Fraction(j,den),Fraction(j+1,den)
    f=O/f'six_{i}_{l.numerator}_{l.denominator}_{h.numerator}_{h.denominator}.json.gz'
    doc=json.load(gzip.open(f,'rt'))
    assert doc['ob']==i and Fraction(doc['l'])==l and Fraction(doc['h'])==h and len(doc['gram'])==5
    vals=[check_scalar(physical(i),doc,k) for k in range(5)]
    assert all(abs(x-y)<2.e-10 for x,y in zip(vals,doc['poly']))
    return dict(ob=i,l=str(l),h=str(h),polynomial_lower=min(vals),proposed=min(doc['poly']),file=f.name)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=12);p.add_argument('--stop',type=int,default=30)
    p.add_argument('--den',type=int,default=64);a=p.parse_args();ctx.prec=192
    rows=[check(i,j,a.den) for i in (0,2) for j in range(a.start,a.stop)]
    (O/f'angular_checked_{a.start}_{a.stop}_{a.den}.json').write_text(json.dumps(rows,indent=1)+'\n')
    print(len(rows),'angular bins',5*len(rows),'Bernstein ordinates',len(TAGS),'monomials')
