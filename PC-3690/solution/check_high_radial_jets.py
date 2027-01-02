"""Directed D-shell Taylor jets from Gauss pairs, the matrix exponential and gamma integrals."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
import json
from math import factorial, isqrt
from pathlib import Path

from flint import arb, arb_series, ctx
import numpy as np

from ambient import bounds
from certify import all_vectors, ceil_upper, lattices
from interval_value import integer_planes


DATA=Path(__file__).resolve().parent/'data'
CO=list(combinations_with_replacement(range(5),2))
PL=list(combinations(range(5),2))
PERM=[tuple(CO.index(tuple(sorted((p[i],p[j])))) for i,j in CO) for p in permutations(range(5))]


def audit_orbits(rec,n):
    seen=set()
    for z in rec['orbits']:
        word=tuple(z['key'])
        assert word==tuple(sorted(word)) and len(word)==n
        mask=0
        for h in word:
            i,j=CO[h];mask^=(1<<i)^(1<<j)
        orbit={tuple(sorted(p[i] for i in word)) for p in PERM}
        assert not mask and min(orbit)==word and len(orbit)==z['multiplicity'] and seen.isdisjoint(orbit)
        seen.update(orbit)
    # Coefficients of prod_j (1-t X^{mask_j})^{-1} over the parity group.
    a=[[0]*32 for _ in range(n+1)];a[0][0]=1
    for i,j in CO:
        mask=(1<<i)^(1<<j)
        for k in range(1,n+1):
            for s in range(32):
                a[k][s]+=a[k-1][s^mask]
    assert len(seen)==a[n][0]
    return len(seen)


def alternate_packets():
    for name in ('D5','D5dual'):
        b=lattices()[name];g=b.T*b;sc=arb(int(g.det())).root(5)**-1
        G=np.asarray(g,dtype=np.int64);B=np.asarray(b,dtype=np.int64)
        tiny=all_vectors(g,min(int(g[j,j]) for j in range(5)))
        q=int(((tiny@G)*tiny).sum(axis=1).min())
        nv=ceil_upper(12/sc);na=ceil_upper((5/sc)**2)
        vec=all_vectors(g,max(nv,isqrt(4*na//3),(4*na+q*q)//(4*q)))
        sel=((vec@G)*vec).sum(axis=1)<=nv
        vs=vec[sel]@B.T
        gs=integer_planes(vec,G,na)
        mat=np.array([[B[i,k]*B[j,l]-B[i,l]*B[j,k] for k,l in PL] for i,j in PL],dtype=np.int64)
        yield name,1,sc,vs,np.full(len(vs),6,np.int64)
        yield name,2,sc**2,gs[:,:10]@mat.T,gs[:,10]


def exterior(A):
    return np.array([[int(j==l)*A[i,k]-int(j==k)*A[i,l]
                      -int(i==l)*A[j,k]+int(i==k)*A[j,l]
                      for k,l in PL] for i,j in PL],dtype=np.int64)


def gamma_jets(x,u,n):
    out=[]
    for k in range(n+1):
        a=u+k;out.append((-1)**k*x.gamma_upper(a)/(x**a*factorial(k)))
    return out


def evaluate(rec,A,n,pack):
    norm=arb(int((A*A).sum())).sqrt();regs=[arb(0) for _ in range(4)]
    cache={};counts=[]
    pi=arb.pi()
    xi=lambda t:pi**(-arb(t)/2)*(arb(t)/2).gamma()*arb(t).zeta()
    for name,p,scale,rows,weights in pack:
        T=A if p==1 else exterior(A)
        op=max(1,int(abs(T).sum(axis=1).max()));d=rows.shape[1];mx=int(abs(rows).max())
        assert d*mx**2*op**n<2**62
        y=rows.copy();mom=[]
        for j in range(n+1):
            mom.append((rows*y).sum(axis=1))
            if j<n:y=y@T
        unique,ind=np.unique(np.array(mom).T,axis=0,return_inverse=True)
        wg=np.zeros(len(unique),np.int64);np.add.at(wg,ind,weights)
        counts.append(len(unique))
        for vec,wt in zip(unique,wg):
            Q=arb_series([int(z)*scale/(norm**k*factorial(k)) for k,z in enumerate(vec)],prec=n+1)
            x=pi*Q if p==1 else 2*pi*Q.sqrt()
            # Remove the constant exactly, retaining every higher coefficient.
            dx=arb_series([arb(0)]+[x[j] for j in range(1,n+1)],prec=n+1)
            for oriented in (0,1):
                du=(name=='D5dual')!=bool(oriented)
                types=([(0 if du else Fraction(5,2),1,0),
                        (1,0,Fraction(-1,4) if du else 1),
                        (Fraction(3,2),0,1 if du else Fraction(-1,4))]
                       if p==1 else [(4 if du else -1,0,1)])
                for kind,a,b in types:
                    u=Fraction(kind);aa=Fraction(a);bb=Fraction(b)
                    key=name,p,int(vec[0]),u
                    if key not in cache:
                        cache[key]=gamma_jets(x[0],arb(u.numerator)/u.denominator,n)
                    coeff=cache[key]
                    t=arb_series([coeff[-1]],prec=n+1)
                    for c in reversed(coeff[:-1]):t=t*dx+c
                    if p==2:t=2*t/Q.sqrt()
                    z=t[n]*int(wt)*factorial(n)*(-1 if du else 1)**n/6
                    e3=arb(bb.numerator)*z/(bb.denominator*xi(4)*xi(5))
                    regs[2*oriented]+=e3
                    regs[2*oriented+1]+=arb(5).zeta()*(arb(aa.numerator)*z/(aa.denominator*xi(5))+pi*e3/15)
    predicted=[arb(0) for _ in regs]
    for z in rec['orbits']:
        word=z['key'];orbit={tuple(sorted(p[i] for i in word)) for p in PERM}
        value=0
        for term in orbit:
            m=1
            for h in term:m*=int(A[CO[h]])
            value+=m
        if value:
            for i,(l,h) in enumerate(z['coeff']):predicted[i]+=value*arb(l).union(arb(h))/norm**n
    assert all(a.overlaps(b) for a,b in zip(regs,predicted)),(n,A,regs,predicted)
    return dict(matrix=A.tolist(),moment_classes=counts,from_shells=[bounds(v) for v in regs],
                from_tensor=[bounds(v) for v in predicted])


def check(n):
    ctx.prec=192;ctx.cap=n+1
    rec=json.loads((DATA/f'radial_high_polynomial_{n}.json').read_text())
    assert n==rec['degree'] and rec['cutoffs']==[12,5.0]
    words=audit_orbits(rec,n);pack=list(alternate_packets())
    A=np.diag([2,1,-1,0,-2])
    B=A.copy();B[0,3]=B[3,0]=1;B[1,3]=B[3,1]=-1;B[2,4]=B[4,2]=1
    C=np.eye(5,k=1,dtype=np.int64)+np.eye(5,k=-1,dtype=np.int64);C[0,2]=C[2,0]=1;C[0,4]=C[4,0]=-1
    out=[]
    for S in (A,B,C):
        out.append(evaluate(rec,S,n,pack));print(n,words,out[-1]['moment_classes'],flush=True)
    (DATA/'local_d_annuli'/f'gamma_jet_{n}.json').write_text(json.dumps(dict(n=n,words=words,orbits=len(rec['orbits']),checks=out),indent=1)+'\n')


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('order',type=int);check(p.parse_args().order)
