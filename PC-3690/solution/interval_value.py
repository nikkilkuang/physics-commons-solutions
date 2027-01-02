"""Value enclosure for any specified rational positive form normalized to det 1.

Use a small auxiliary integer form to enumerate *sublattices*. Norms in the
input metric are then evaluated exactly, with sparse shells and Arb kernels.
"""
import argparse
from math import isqrt
from pathlib import Path
from time import perf_counter
import json

import numpy as np
import sympy as sp
from flint import arb
from numba import njit

from certify import (CFP, PI, X2, X4, X5, XI2DER, J, all_vectors, ceil_upper,
                     integer_multiple, tails)
from ewald import PAIRS, compound, generic


@njit(cache=True)
def integer_planes(rows, gram, bound):
    # Use exact integer Gram tests in the auxiliary metric. One row per
    # accepted basis pair, with weights combining the two equal-length orders.
    vs = np.empty_like(rows)
    lens=np.zeros(len(rows),np.int64)
    for i in range(len(rows)):
        for j in range(5):
            val=0
            for k in range(5):
                val+=rows[i,k]*gram[k,j]
            vs[i,j]=val
            lens[i]+=val*rows[i,j]
    order=np.argsort(lens)
    charges=[]
    for pos,i in enumerate(order):
        a=lens[i]
        if 3*a*a>4*bound:
            break
        for j in order[pos:]:
            b=lens[j]
            if 4*a*b>4*bound+a*a:
                break
            if i==j:
                continue
            dot=0
            for k in range(5):
                dot+=vs[i,k]*rows[j,k]
            if 2*abs(dot)>a or a*b-dot*dot>bound:
                continue
            q=np.empty(11,np.int64)
            for k in range(10):
                s,t=PAIRS[k]
                q[k]=rows[i,s]*rows[j,t]-rows[i,t]*rows[j,s]
            q[10]=2 if a==b and 2*abs(dot)==a else (3 if 2*abs(dot)==a else 6)
            charges.append(q)
    out=np.empty((len(charges),11),np.int64)
    for i,q in enumerate(charges):
        out[i]=q
    return out


def lower_aux(c):
    """Return a small integral U and rational b with C >= b U."""
    f=np.array(c/c.det()**sp.Rational(1,5),float)
    for m in (4,8,16,32,64,128,256,512,1024):
        u=sp.Matrix(np.rint(f*m).astype(np.int64))
        if u.is_positive_definite:
            break
    else:
        u=sp.eye(5)
    # Congruence is verified using *only* exact arithmetic.
    b=sp.Rational(min(c[i,i]/u[i,i] for i in range(5)))
    while not (c-b*u).is_positive_definite:
        b*=sp.Rational(9,10)
    return u,b


def exact_q(rows,c):
    ci=np.array([[int(t) for t in row] for row in c.tolist()],dtype=object)
    maxq=max(abs(int(v)) for v in ci.flat)*ci.shape[0]**2*int(abs(rows).max())**2
    if maxq<2**63:
        ci=ci.astype(np.int64)
    if ci.dtype==object and len(rows)>8192:
        return np.concatenate([((block@ci)*block).sum(axis=1) for block in np.array_split(rows,(len(rows)+8191)//8192)])
    return ((rows@ci)*rows).sum(axis=1)


def ball(z):
    rat=sp.Rational(z)
    return arb(int(rat.p))/int(rat.q)


def collect_aux(c,vc,rc):
    u,b=lower_aux(c)
    scale=1/arb(int(c.det())).root(5)
    low=scale*ball(b)
    nv=ceil_upper(arb(vc)/low)
    nd=ceil_upper((arb(rc)/low)**2)
    ui=np.array(u,dtype=np.int64)
    initial=all_vectors(u,min(int(u[j,j]) for j in range(5)))
    amin=int(exact_q(initial,u).min())
    vmax=max(nv,(4*nd+amin**2)//(4*amin),isqrt(4*nd//3))
    rows=all_vectors(u,vmax)
    assert 25*int(abs(rows).max())**2*int(abs(ui).max())<2**63
    assert 10*vmax**2<2**63
    v=rows[exact_q(rows,u)<=nv]
    q6=integer_planes(rows,ui,nd)
    return scale,(low*amin).sqrt(),[(v,np.full(len(v),6)),(q6[:,:10],q6[:,10])]


def evaluate(c,vc=15,rc=8,interpolate=True):
    if interpolate:
        from kernel_table import FILE, make_table, sum_scalar
        if not FILE.exists():make_table()
        table=np.load(FILE,mmap_mode='r')
    c=integer_multiple(sp.Matrix(c))
    if c.shape!=(5,5) or c!=c.T or not c.is_positive_definite:
        raise ValueError('expected a rational symmetric positive 5 by 5 matrix')
    e1=-arb(1)/5-CFP
    e3=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
    from tail_bounds import split_upper, dyadic_qsum
    buckets=[arb(0),arb(0)]
    raw=[arb(0),arb(0)]
    counts=[]
    for dual,m in enumerate([c,integer_multiple(c.inv())]):
        scale,ell,terms=collect_aux(m,vc,rc)
        for p,(rows,weights) in enumerate(terms,1):
            qmat=m if p==1 else sp.Matrix(compound(np.array(m.tolist(),dtype=object)).tolist())
            norm=exact_q(rows,qmat)
            # Round UP: all terms needed at the requested cutoff are present.
            cut=ceil_upper((arb(vc)/scale) if p==1 else (arb(rc)/scale)**2)
            keep=norm<=cut
            vals,idx=np.unique(norm[keep],return_inverse=True)
            weight=np.zeros(len(vals),np.int64)
            np.add.at(weight,idx,weights[keep])
            assert len(rows)<(2**63-1)//6 and all(weight%6==0)
            wt=weight//6
            buckets[p-1]+=dyadic_qsum(vals,wt,scale**p)
            counts.append(dict(dual=dual,rank=p,shells=len(vals),terms=int(wt.sum())))
            if interpolate and len(vals):
                s=scale**p
                sl=np.nextafter(float(s.lower()),-np.inf)
                sh=np.nextafter(float(s.upper()),np.inf)
                numbers=vals.astype(float)
                usable=(np.all(np.isfinite(numbers)) and sl>0 and np.isfinite(sh) and
                        min(numbers)*sl>2.**-19 and max(numbers)*sh<2.**12 and max(wt)<2**52)
                if usable:
                    def total(kind):
                        l,h=sum_scalar(table,kind,numbers,wt,sl,sh)
                        return arb(l).union(arb(h))
                    if p==2:e3+=total(5 if dual else 4)
                    elif dual:e1+=total(0);e3+=total(2)-total(1)/4
                    else:e1+=total(3);e3+=total(1)-total(2)/4
                    continue
            for n,w in zip(vals,wt):
                q=int(n)*scale**p
                if p==1:
                    x=PI*q
                    ex=(-x).exp()
                    j1=ex/x
                    j15=(ex+(PI/x).sqrt()*x.sqrt().erfc()/2)/x
                    if dual:
                        f1,f3=-(-x).ei(),j15-j1/4
                    else:
                        f1,f3=(ex+arb(3)/2*j15)/x,j1-j15/4
                    e1+=int(w)*f1
                else:
                    a=q.sqrt()
                    x=2*PI*a
                    ex=(-x).exp()
                    j=ex/x*(1+3/x+6/x**2+6/x**3) if dual else ex+x*(-x).ei()
                    f3=2*j/a
                e3+=int(w)*f3
        v,p=tails(ell,vc,rc)
        raw[0]+=v[0];raw[1]+=p[0]
    vs,ps=split_upper(*buckets,vc,rc)
    vs=min(raw[0].upper(),vs.upper());ps=min(raw[1].upper(),ps.upper())
    e1+=arb(0,vs);e3+=arb(0,arb(5)/4*vs+ps)
    e1/=X5
    e3/=X4*X5
    return [str(e1),str(e3),str(arb(5).zeta()*(e1+PI*e3/15))],counts


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--gram',type=Path)
    ap.add_argument('--direct',action='store_true')
    ap.add_argument('--area',type=int,default=8)
    ap.add_argument('--vector',type=int,default=15)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    if args.gram:
        c=sp.Matrix([[sp.Rational(str(z)) for z in r] for r in json.loads(args.gram.read_text())])
    else:
        # Exactly the dyadic symmetrization of the generic benchmark Gram.
        f=generic()
        c=sp.Matrix([[sp.Rational(float(f[i,j]))+sp.Rational(float(f[j,i])) for j in range(5)] for i in range(5)])
    t=perf_counter()
    vals,counts=evaluate(c,args.vector,args.area,not args.direct)
    out=dict(gram=[[str(z) for z in r] for r in c.tolist()],values=vals,shells=counts,
             area=args.area,vector=args.vector,seconds=perf_counter()-t)
    args.out.write_text(json.dumps(out,indent=2)+'\n')
    print(vals,out['seconds'])
