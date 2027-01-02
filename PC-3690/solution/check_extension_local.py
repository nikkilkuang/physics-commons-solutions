"""Independent shell jets and log-Hessian tensor checks at the two A extensions."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import arb, arb_series, ctx

from ambient import bounds
from certify import all_vectors, ceil_upper, lattices
from interval_value import integer_planes

ROOT=Path(__file__).resolve().parent
BASE=ROOT/'data/extension_local'
E=list(combinations(range(6),2))
FIVE=list(combinations(range(5),2))
NAMES=('A5plus2','A5plus3')
PERM=[tuple(E.index(tuple(sorted((p[i],p[j])))) for i,j in E) for p in permutations(range(6))]
PROJECT=sp.eye(6)-sp.ones(6)/6


def get(p):
    return json.loads(p.read_text())


def rational(x):
    z=F(x)
    return arb(z.numerator)/z.denominator


def frame():
    s=[]
    for i,j in E:
        u=sp.eye(6)[:,i]-sp.eye(6)[:,j]
        s.append(u*u.T-2*PROJECT/5)
    G=sp.Matrix([[(v*w).trace() for w in s] for v in s])
    dual=G.pinv()
    assert all(180*dual[i,j]==(64 if i==j else -11 if set(e)&set(f) else 4)
               for i,e in enumerate(E) for j,f in enumerate(E))
    X=sp.Matrix([[2 if i in e else -1 for e in E] for i in range(6)])
    axes=[sum((X[i,j]*s[j] for j in range(15)),sp.zeros(6)) for i in range(6)]
    for i,t in enumerate(axes):
        assert (t*t).trace()==180 and t*PROJECT==t
        # The standard representation is the trace-free compressed diagonals.
        assert t==18*PROJECT[:,i]*PROJECT[:,i].T-3*PROJECT
    return s,G,dual,X


def packet(rec):
    answer=[]
    for i,source in enumerate(NAMES):
        b=lattices()[source];g=b.T*b;sc=arb(int(g.det())).root(5)**-1
        tiny=all_vectors(g,min(int(g[k,k]) for k in range(5)))
        B=np.asarray(b,np.int64);G=np.asarray(g,np.int64)
        q=int(((tiny@G)*tiny).sum(axis=1).min())
        cv,ca=rec['cuts'][2*i:2*i+2]
        assert cv==ceil_upper(12/sc) and ca==ceil_upper((5/sc)**2)
        allq=all_vectors(g,max(cv,isqrt(4*ca//3),(4*ca+q*q)//(4*q)))
        vectors=allq[((allq@G)*allq).sum(axis=1)<=cv]
        planes=integer_planes(allq,G,ca)
        P=np.array([[B[i,k]*B[j,l]-B[i,l]*B[j,k] for k,l in FIVE] for i,j in E],np.int64)
        for p,v,w in [(1,vectors@B.T,np.full(len(vectors),6,np.int64)),(2,planes[:,:10]@P.T,planes[:,10])]:
            assert v.shape[1]*int(abs(v).max())**2<2**54
            shells=Counter()
            for norm,weight in zip((v*v).sum(axis=1),w):
                shells[int(norm)]+=int(weight)
            stored=get(ROOT/'data/a_extension_mass.json')[source]['table'][p-1]
            assert shells=={h:n*6 for h,n in stored if h<=(cv if p==1 else ca)}
            answer.append((i,p,v,w,sc**p))
    return answer


def series(rows,w,T,scale,n):
    d=rows.shape[1];K=max(int(abs(T).sum(axis=1).max()),1)
    assert d*int(abs(rows).max())**2*K**n<2**62
    vec=rows.copy();mom=[]
    for k in range(n+1):
        mom.append((vec*rows).sum(axis=1))
        if k<n:vec=vec@T
    uniq,idx=np.unique(np.array(mom).T,return_inverse=True,axis=0)
    weights=np.zeros(len(uniq),np.int64);np.add.at(weights,idx,w)
    for vec,wgt in zip(uniq,weights):
        yield int(wgt),int(vec[0]),arb_series([scale*int(h)/factorial(j) for j,h in enumerate(vec)],prec=n+1)


def shell_coefficients(A,pk,n):
    nf=arb(int((A*A).sum())).sqrt()
    vv=[[arb(0) for _ in range(n+1)] for _ in NAMES]
    pi=arb.pi()
    xi=lambda s:(arb(s)/2).gamma()*arb(s).zeta()/pi**(arb(s)/2)
    norm=xi(4)*xi(5)
    cache={}
    for side,p,rows,w,scale in pk:
        if p==2:
            T=np.array([[int(j==l)*A[i,k]-int(j==k)*A[i,l]-int(i==l)*A[j,k]+int(i==k)*A[j,l] for k,l in E] for i,j in E],np.int64)
        else:T=A
        for wt,h,Q in series(rows,w,T,scale,n):
            x=pi*Q if p==1 else 2*pi*Q.sqrt()
            dx=arb_series([arb(0)]+[x[k] for k in range(1,n+1)],prec=n+1)
            choices=(1,F(3,2)) if p==1 else (-1,4)
            for kind in choices:
                key=side,p,h,kind
                if key not in cache:
                    t=rational(kind)
                    cache[key]=[(-1)**k*x[0].gamma_upper(t+k)/x[0]**(t+k)/factorial(k) for k in range(n+1)]
                cs=cache[key];u=arb_series([cs[-1]],prec=n+1)
                for a in reversed(cs[:-1]):u=u*dx+a
                if p==2:u=2*u/Q.sqrt()
                for center in range(2):
                    dual=center!=side
                    weight=((-rational(F(1,4)) if dual else 1) if kind==1 else (1 if dual else -rational(F(1,4)))) if p==1 else int(kind==(4 if dual else -1))
                    for k in range(2,n+1):
                        vv[center][k]+=wt*weight*u[k]*(-1 if dual else 1)**k/(6*norm*nf**k)
    return vv


@lru_cache(None)
def orbit(word):
    return tuple(set(tuple(sorted(p[i] for i in word)) for p in PERM))


def polynomial(rec,t,unit):
    ans=[arb(0),arb(0)];size=0
    for z in rec['orbits']:
        key=tuple(z['word']);terms=orbit(key)
        assert min(terms)==key and len(terms)==z['count']
        size+=len(terms)
        v=sum(prod(int(t[i]) for i in k) for k in terms)
        if v:
            for j,(a,b) in enumerate(z['coeff']):
                ans[j]+=v*arb(a).union(arb(b))/unit**len(key)
    assert size==comb(14+rec['degree'],rec['degree'])
    return ans


def check_jets(n):
    ctx.prec=176;ctx.cap=n+1
    s,G,_,_=frame();files=[get(BASE/f'tensor_{k}.json') for k in range(2,n+1)]
    pk=packet(files[0]);out=[]
    for pairs in [((0,1),(1,-1)),((0,1),(5,-1),(6,1),(9,-1)),((1,2),(5,-1),(7,-1),(12,1),(14,-1))]:
        t=[0]*15
        for i,v in pairs:t[i]=v
        assert sum(t)==0
        A=sum((k*h for k,h in zip(t,s)),sp.zeros(6))
        u=sp.Matrix(t)
        assert (u.T*G*u)[0]==(A*A).trace()
        unit=arb(int((A*A).trace())).sqrt()
        vv=shell_coefficients(np.array(A,np.int64),pk,n)
        check=[]
        for z in files:
            pred=polynomial(z,t,unit);k=z['degree']
            assert all(v.overlaps(real[k]) for v,real in zip(pred,vv)),(pairs,k,pred,vv)
            check.append(dict(degree=k,from_gamma=[bounds(row[k]) for row in vv],from_tensor=[bounds(a) for a in pred]))
        out.append(dict(t=t,checks=check))
        print('checked through',n,pairs,flush=True)
    f=BASE/f'jets_independent_{n}.json'
    f.write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('order',type=int)
    check_jets(a.parse_args().order)
