"""Uniform negative-curvature test in a log ball about either rank-five A extension."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
import json
from math import comb, factorial, prod

from flint import arb, ctx
import numpy as np

from ambient import bounds
from certify import X4, X5
from extension_local_tensors import EDGES, NAMES, OUT, ROOT, orbits
from saddle_balls import slot_mass


def exact(q):
    v=Fraction(q)
    return arb(v.numerator)/v.denominator


def get(name):
    return json.loads(name.read_text())


AXES=np.array([[2 if i in e else -1 for e in EDGES] for i in range(6)],dtype=np.int64)
AXGRAM=AXES.T@AXES
DUAL=np.array([[64 if a==b else -11 if set(a)&set(b) else 4 for b in EDGES] for a in EDGES],dtype=np.int64)


def contracted(record):
    n=record['degree'];m=n-2;mapping,mult=orbits(n)
    vals={tuple(z['word']):[arb(l).union(arb(h)) for l,h in z['coeff']] for z in record['orbits']}
    assert set(vals)==set(mult) and all(z['count']==mult[tuple(z['word'])] for z in record['orbits'])
    values=[]
    for key in orbits(m)[1]:
        counts=Counter(key);acc=[arb(0),arb(0)];weights=Counter()
        for a in range(15):
            for b in range(a,15):
                k=mapping[tuple(sorted((*key,a,b)))]
                weights[k]+=(2 if a!=b else 1)*int(AXGRAM[a,b])*(counts[a]+1)*(counts[b]+1+int(a==b))
        for k,w in weights.items():
            for j in (0,1):acc[j]+=w*vals[k][j]
        values.append([v/1080 for v in acc])
    return values


@lru_cache(None)
def words(m):
    return list(combinations_with_replacement(range(15),m))


@lru_cache(None)
def update(m):
    target={k:i for i,k in enumerate(words(m+1))}
    return np.array([[target[tuple(sorted((*key,j)))] for j in range(15)] for key in words(m)],np.int32)


def inner_matrix(m):
    reps=orbits(m)[1];labels={k:j for j,k in enumerate(reps)}
    group=np.array([labels[orbits(m)[0][k]] for k in words(m)])
    factors=np.array([prod(factorial(n) for n in Counter(k).values()) for k in words(m)],np.int64)
    assert factorial(m)*176**m<2**62
    gram=[]
    for row in reps:
        v=np.ones(1,np.int64)
        for degree,i in enumerate(row):
            nxt=np.zeros(len(words(degree+1)),np.int64)
            np.add.at(nxt,update(degree),(v[:,None]*DUAL[i]));v=nxt
        acc=np.zeros(len(reps),np.int64)
        np.add.at(acc,group,v*factors)
        gram.append([int(a)*reps[row] for a in acc])
    assert all(gram[i][j]==gram[j][i] for i in range(len(gram)) for j in range(i))
    return gram


def estimate(n):
    record=get(OUT/f'tensor_{n}.json');m=n-2
    c=contracted(record);keys=list(orbits(m)[1])
    if n==2:return [v.upper() for v in c[0]]
    if n==3:
        assert len(c)==1
        return [arb(0),arb(0)]
    answers=[]
    if n==4:
        eq=keys.index((0,0));adj=keys.index(orbits(2)[0][(0,1)])
        dis=keys.index(orbits(2)[0][(0,9)])
        assert len(set((eq,adj,dis)))==3
        for j in (0,1):
            a,b,d=[c[k][j] for k in (eq,adj,dis)]
            answers.append(max(((a+b-3*d/2)/6).upper(),((a-b+d/2)/2).upper()))
    else:
        gram=inner_matrix(m)
        for j in (0,1):
            t=[values[j] for values in c]
            z=sum((t[i]*sum((w*v for w,v in zip(row,t)),arb(0)) for i,row in enumerate(gram)),arb(0))
            z/=factorial(m)*180**m
            answers.append(z.abs_upper().sqrt().upper())
    return answers


def circle_mass(radius,cuts):
    z=get(ROOT/'data/a_extension_mass.json');answer=[arb(0),arb(0)]
    for s,source in enumerate(NAMES):
        v=z[source];sc=1/arb(v['det']).root(5);ell=(sc*v['table'][0][0][0]).sqrt()
        for p in (1,2):
            b=(arb(p*(5-p))/5).sqrt()*radius
            vals=[]
            for j in range(64):
                th=arb.pi()*arb(j).union(arb(j+1))/128
                vals.append(((-b*th.cos()).exp()*(b*th.sin()).cos()).lower())
            c=min(vals);assert c>0
            tab=[(i,w) for i,w in v['table'][p-1] if i>cuts[2*s+p-1]]
            for j,name in enumerate(NAMES):
                du=name!=source
                terms=[(1,arb(1)/4 if du else arb(1)),(1.5,arb(1) if du else arb(1)/4)] if p==1 else [(4 if du else -1,arb(1))]
                for kind,w in terms:
                    answer[j]+=w*slot_mass(c,p,tab,sc,ell,kind)/(X4*X5)
    return [v.upper() for v in answer]


def remainder(mass,n,r,R):
    x=r/R
    return mass/R**2*x**(n-1)*(n*(n+1)/(1-x)+(2*n+1)*x/(1-x)**2+x*(1+x)/(1-x)**3)


def run(n):
    ctx.prec=176
    rows=[]
    for k in range(2,n+1):
        v=estimate(k);rows.append([bounds(x)[1] for x in v])
        print(k,rows[-1],flush=True)
    rec=get(OUT/'tensor_4.json')
    for k in range(2,n+1):
        assert get(OUT/f'tensor_{k}.json')['cuts']==rec['cuts']
    masses=[]
    for j in range(2,23):
        R=arb(j)/16
        try:
            full=circle_mass(R,[-1]*4);om=circle_mass(R,rec['cuts'])
        except AssertionError:
            continue
        masses.append((R,full,om))
    forms=get(ROOT/'data/certificates.json')['forms'];out=[]
    for j,name in enumerate(NAMES):
        central=arb(forms[name]['E3'][1]).upper()
        assert central<0
        best=None
        for units in range(1,1025):
            r=arb(units)/1024
            poly=central+sum(max(arb(0),arb(rows[k-2][j]))*r**(k-2) for k in range(4,n+1))
            outer,R=min(((remainder(v[j],n,r,R).upper(),R) for R,v,_ in masses if R>r),key=lambda x:float(x[0]))
            miss,R0=min(((v[j]*sum(k*(k-1)*r**(k-2)/R**k for k in range(4,n+1)),R) for R,_,v in masses),
                        key=lambda x:float(x[0].upper()))
            bound=(poly+outer+miss).upper()
            if not bound<0:break
            best=dict(r=str(Fraction(units,1024)),upper=bounds(bound)[1],polynomial=bounds(poly)[1],
                      ordinary=bounds(outer)[1],omitted=bounds(miss)[1],radius=float(R),omitted_radius=float(R0))
        assert best
        out.append(best)
    doc=dict(degree=n,cuts=rec['cuts'],finite=rows,
             masses=[[float(R),[bounds(x)[1] for x in full],[bounds(x)[1] for x in om]] for R,full,om in masses],
             balls=dict(zip(NAMES,out)))
    (OUT/f'curvature_{n}.json').write_text(json.dumps(doc,indent=1)+'\n')
    print(doc['balls'],flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('order',type=int);run(p.parse_args().order)
