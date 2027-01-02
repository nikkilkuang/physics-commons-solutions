"""Relative positions of the two perfect charts in the high-product rank-five region."""
import argparse
import json
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb, ctx
from numba import njit

from ambient import bounds
from certify import all_vectors
from flat_support import DATA
from lines import ball


def trace_cap(dp,dq,prod_floor):
    """Maximum squared Frobenius norm at constrained singular values."""
    g=ball(sp.Rational(dp*dq)).root(10)
    S=5/ball(sp.Rational(prod_floor)).sqrt()
    if 5*g>S:return 0.
    caps=[]
    for k in range(1,5):
        def value(t,p):
            return g**p*(k*(-p*(5-k)*t).exp()+(5-k)*(p*k*t).exp())
        lo,hi=0.,1.
        assert value(arb(hi),1)>S
        for _ in range(58):
            u=(lo+hi)/2
            if value(arb(u),1)<S:lo=u
            elif value(arb(u),1)>S:hi=u
            else:break
        caps.append(bounds(value(arb(hi),2))[1])
    return max(caps)


@njit(cache=True)
def det4(a):
    z=0
    for j in range(4):
        u=[k for k in range(4) if k!=j]
        i,b,c=u
        m=a[1,i]*(a[2,b]*a[3,c]-a[2,c]*a[3,b])-a[1,b]*(a[2,i]*a[3,c]-a[2,c]*a[3,i])+a[1,c]*(a[2,i]*a[3,b]-a[2,b]*a[3,i])
        z+=(-1 if j%2 else 1)*a[0,j]*m
    return z


@njit(cache=True)
def determinant(a):
    z=0
    for j in range(5):
        b=np.empty((4,4),dtype=np.int64);u=0
        for k in range(5):
            if k!=j:
                for i in range(4):b[i,u]=a[i+1,k]
                u+=1
        z+=(-1 if j%2 else 1)*a[0,j]*det4(b)
    return z


@njit(cache=True)
def matches(n,V,par,cap):
    out=[]
    for i in range(len(n)-4):
        if n[i]*5>cap:break
        for j in range(i+1,len(n)-3):
            a=n[i]+n[j]
            if a+3*n[j]>cap:break
            for k in range(j+1,len(n)-2):
                b=a+n[k]
                if b+2*n[k]>cap:break
                for l in range(k+1,len(n)-1):
                    c=b+n[l]
                    if c+n[l]>cap:break
                    y=par[i]^par[j]^par[k]^par[l]
                    for h in range(l+1,len(n)):
                        if c+n[h]>cap:break
                        if par[h]==y:
                            ix=np.array([i,j,k,l,h])
                            if abs(determinant(V[ix]))==2:out.append(ix)
    return out


def actions():
    pairs=list(combinations(range(5),2));inds=np.array([(i,i) for i in range(5)]+pairs)
    rows=[];sigs=[]
    di={tuple(u):i for i,u in enumerate(inds)}
    for perm in permutations(range(5)):
        idx=[di[tuple(sorted((perm[i],perm[j])))] for i,j in inds]
        for s in product((-1,1),repeat=4):
            signs=s+(1,);rows.append(idx);sigs.append([signs[i]*signs[j] for i,j in inds])
    return (inds,np.array(rows,np.int64),np.array(sigs,np.int64))


@njit(cache=True)
def canonical(z,rows,signs):
    best=z.copy()
    for i in range(len(rows)):
        better=False
        for j in range(len(z)):
            a=z[rows[i,j]]*signs[i,j]
            if a>best[j]:break
            if a<best[j]:
                better=True;break
        if better:
            for j in range(len(z)):best[j]=z[rows[i,j]]*signs[i,j]
    return best


def make_D(record,th):
    q=sp.Matrix(record['matrix']).applyfunc(sp.Rational)
    den=sp.ilcm(1,*[v.q for v in q]);g=np.array(q*den,np.int64)
    upper=trace_cap(F(1,8),F(q.det()),th)
    bound=int(F(upper)*2*int(den))
    if bound<5*den:return [],0
    # At least four other nonzero columns have minimum-one norm.
    V=all_vectors(q*den,bound-4*int(den))
    assert abs(V).max()<100 and 25*int(abs(V).max())**2*int(abs(g).max())<2**45
    n=((V@g)*V).sum(axis=1);idx=np.argsort(n,kind='stable');V=V[idx];n=n[idx]
    assert n.min()>=int(den)
    out={};axes,acts,signs=actions();raw=0
    par=(V%2)@np.array([1,2,4,8,16])
    for ix in matches(n,V,par,bound):
        cols=V[ix];m=cols@g@cols.T
        key=tuple(map(int,canonical(m[axes[:,0],axes[:,1]],acts,signs)))
        raw+=1
        if key in out:continue
        H=sp.Matrix(m)/den
        eig=np.linalg.eigvalsh(np.array(H,float)/2)
        roots=H.charpoly().as_poly().intervals(eps=sp.Rational(1,2**56))
        vals=[(ball(a).union(ball(b))/2).sqrt() for (a,b),c in roots for _ in range(c)]
        assert len(vals)==5 and H.det()==4*q.det()
        S=sum(vals,arb(0));maxp=25/S**2
        out[key]=dict(matrix=m.tolist(),den=int(den),columns=cols.tolist(),spectrum=eig.tolist(),
                      singular_trace=bounds(S),product_upper=bounds(maxp)[1],ruled=bool(maxp<ball(sp.Rational(th))))
    return list(out.values()),raw


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--product',type=str,default='1.9');p.add_argument('--charts',nargs='+',default=['D5','A5plus2'])
    p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=174;t=F(a.product)
    rows=json.loads((DATA/'perfect_shells.json').read_text());out={}
    for k in a.charts:
        vals,n=make_D(rows[k],t);out[k]=dict(examined=n,rows=vals)
        print(k,n,len(vals),sum(not r['ruled'] for r in vals),sorted((round(r['product_upper'],6) for r in vals if not r['ruled']),reverse=True),flush=True)
    if a.out:a.out.write_text(json.dumps(dict(product=a.product,charts=out),separators=(',',':'))+'\n')
