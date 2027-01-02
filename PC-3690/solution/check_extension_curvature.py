"""Rebuild the simplex-edge contraction by polarization and independent gamma masses."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod
import json

import numpy as np
from flint import arb,ctx

from ambient import bounds
from check_extension_local import BASE, E, NAMES, ROOT, frame, get, orbit, rational


@lru_cache(None)
def keys(n):
    if n==0:return {():1},{():()}
    mul={};index={}
    for k in combinations_with_replacement(range(15),n):
        if k in index:continue
        group=orbit(k);mul[k]=len(group)
        assert min(group)==k
        for t in group:
            assert t not in index
            index[t]=k
    assert len(index)==comb(n+14,n)
    return mul,index


def contracted(n,X):
    z=get(BASE/f'tensor_{n}.json')
    mul,ind=keys(n)
    vals={tuple(r['word']):[arb(l).union(arb(h)) for l,h in r['coeff']] for r in z['orbits']}
    assert set(vals)==set(mul) and all(mul[tuple(r['word'])]==r['count'] for r in z['orbits'])
    rows={}
    for k in keys(n-2)[0]:
        counts=Counter(k);weights=Counter()
        for a,b in combinations_with_replacement(range(15),2):
            key=ind[tuple(sorted((*k,a,b)))]
            mult=comb(counts[a]+2,2) if a==b else (counts[a]+1)*(counts[b]+1)
            for axis in X:
                weights[key]+=2*mult*axis[a]*axis[b]
        rows[k]=[sum((v*vals[key][j] for key,v in weights.items()),arb(0))/1080 for j in range(2)]
    return rows


def permanent_gram(m,dual):
    # Polarize the invariant monomial sum at the sums of subsets of a row.
    reps,ind=keys(m);order=list(reps)
    words=list(combinations_with_replacement(range(15),m))
    ix={k:i for i,k in enumerate(order)}
    label=np.array([ix[ind[k]] for k in words],np.int32)
    terms=np.array(words,np.int32)
    @lru_cache(None)
    def evaluations(sub):
        a=dual[list(sub)].sum(axis=0) if sub else np.zeros(15,np.int64)
        assert max(reps.values())*int(abs(a).max())**m<2**62
        v=np.prod(a[terms],axis=1)
        result=np.zeros(len(order),np.int64)
        np.add.at(result,label,v)
        return tuple(map(int,result))
    G=[]
    for word in order:
        weights=Counter()
        for k in range(1,m+1):
            ii=keys(k)[1]
            for subset in combinations(word,k):weights[ii[subset]]+=(-1)**(m-k)
        z=[0]*len(order)
        for sub,w in weights.items():
            for i,v in enumerate(evaluations(sub)):z[i]+=v*w
        G.append([reps[word]*v for v in z])
    assert all(G[i][j]==G[j][i] for i in range(len(order)) for j in range(i))
    return G


def norms(n,X,dual):
    rows=contracted(n,X)
    if n==2:return rows[()]
    if n==3:
        assert len(rows)==1 and all(sum(x)==0 for x in X)
        # In the mean-zero edge representation an invariant linear form vanishes.
        return [arb(0),arb(0)]
    if n==4:
        a=rows[(0,0)];b=rows[(0,1)];c=rows[(0,9)]
        return [max(((a[j]+b[j]-3*c[j]/2)/6).upper(),((a[j]-b[j]+c[j]/2)/2).upper()) for j in range(2)]
    m=n-2;G=permanent_gram(m,dual);values=list(rows.values())
    out=[]
    for j in range(2):
        z=arb(0)
        for i,row in enumerate(G):
            z+=values[i][j]*(row[i]*values[i][j]+2*sum((a*t[j] for a,t in zip(row[:i],values[:i])),arb(0)))
        out.append((z/(factorial(m)*180**m)).abs_upper().sqrt())
    return out


def sector(R,p):
    w=R*(rational(F(p*(5-p),5))).sqrt()
    vals=[]
    for j in range(192):
        lo=arb.pi()*j/384;hi=arb.pi()*(j+1)/384
        vals.append(((-w*lo.cos()).exp()*(w*hi.sin()).cos()).lower())
    c=min(vals);assert c>0
    return c


def masses(R,cuts):
    tab=get(ROOT/'data/a_extension_mass.json');pi=arb.pi()
    xi=lambda s:arb(s).zeta()*(arb(s)/2).gamma()/pi**(arb(s)/2)
    out=[arb(0),arb(0)]
    for i,name in enumerate(NAMES):
        z=tab[name];sc=arb(z['det']).root(5)**-1
        ell=(sc*z['table'][0][0][0]).sqrt()
        for p in (1,2):
            c=sector(R,p)
            weights=z['table'][p-1]
            h=30 if p==1 else 14
            rate=pi*c if p==1 else 2*pi*c.sqrt()
            def counting(b):
                b=arb(b)
                if p==1:return (1+2*b.sqrt()/ell)**5
                return (1+4*b.sqrt()/ell)**5*(1+2*b/ell**2+2*b.sqrt()/ell)**5
            end=h+22
            tail=sum((counting(k+1)*(-rate*k).exp() for k in range(h,end)),arb(0))
            ratio=((arb(end+2)/(end+1))**(rational(F(5,2) if p==1 else F(15,2))))*(-rate).exp()
            assert ratio<1 and (rate*h-3>1 if p==1 else (rate*h-3)*c.sqrt()*h>2)
            tail+=counting(end+1)*(-rate*end).exp()/(1-ratio)
            m={}
            for kind in ((1,F(3,2)) if p==1 else (-1,4)):
                v=tail
                for q,weight in weights:
                    if q<=cuts[2*i+p-1]:continue
                    t=sc**p*q*c
                    x=pi*t if p==1 else 2*pi*t.sqrt()
                    v+=weight*(1 if p==1 else 2/t.sqrt())*x.gamma_upper(rational(kind))/x**rational(kind)
                m[kind]=v
            for j in range(2):
                du=i!=j
                out[j]+=(m[1]*(rational(F(1,4)) if du else 1)+m[F(3,2)]*(1 if du else rational(F(1,4))) if p==1 else m[4 if du else -1])/(xi(4)*xi(5))
    return out


def run(n):
    ctx.prec=168
    rec=get(BASE/f'curvature_{n}.json')
    jets=get(BASE/f'jets_independent_{n}.json')
    assert len(jets)==3 and all(v['checks'][-1]['degree']==n for v in jets)
    _,G,D,X=frame();dual=np.array(D*180,np.int64)
    assert G.rank()==14
    X=[[int(t) for t in row] for row in X.tolist()]
    finite=[norms(k,X,dual) for k in range(2,n+1)]
    saved=get(ROOT/'data/certificates.json')['forms']
    out=[]
    for i,name in enumerate(NAMES):
        r0=rec['balls'][name];r=rational(r0['r']);R=arb(r0['radius']);W=arb(r0['omitted_radius'])
        M=masses(R,[-1]*4)[i]
        M0=masses(W,rec['cuts'])[i]
        x=r/R
        # The closed form is the second derivative of x^(n+1)/(1-x).
        outside=M/R**2*(n*(n+1)*x**(n-1)/(1-x)+2*(n+1)*x**n/(1-x)**2+2*x**(n+1)/(1-x)**3)
        omitted=M0*sum(k*(k-1)*r**(k-2)/W**k for k in range(4,n+1))
        poly=arb(saved[name]['E3'][1])+sum(max(arb(0),finite[k-2][i].upper())*r**(k-2) for k in range(4,n+1))
        upper=(poly+outside+omitted).upper()
        assert upper<0,(name,poly,outside,omitted)
        out.append(dict(lattice=name,r=r0['r'],polynomial=bounds(poly)[1],tail=bounds(outside)[1],
                        omitted=bounds(omitted)[1],upper=bounds(upper)[1]))
    doc=dict(order=n,finite=[[bounds(t)[1] for t in row] for row in finite],bounds=out)
    (BASE/f'audit_{n}.json').write_text(json.dumps(doc,indent=1)+'\n')
    print(out,flush=True)


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('order',type=int);run(a.parse_args().order)
