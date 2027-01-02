"""Exact shell polynomials and uniform truncation bounds on a line segment."""
from functools import lru_cache,reduce
from fractions import Fraction
from math import comb,factorial,gcd,isqrt

import numpy as np
import sympy as sp
from flint import arb,fmpz_mat
from sympy.functions.combinatorial.numbers import stirling

from certify import PI, X4, X5, ceil_upper
from ewald import compound
from interval_value import exact_q,integer_planes
from lines import ball,levi_blocks,terms
from optimize import integer_reduce
from reduce_search import exact_vectors


def bound_sums(row_data):
    k,a,b,ai,bi=row_data
    out=[]
    for sign,ac,bc,r in [(1,a,b,k),(-1,b,a,5-k)]:
        la,lb,ratio,d0=levi_blocks(ac,bc)
        ps=[terms(r,la,lb,p,6) for p in [1,4,2,3]]
        out.append((sign,ratio,d0,ps))
    return out


def majorants(info,lo,hi,k):
    n=k*(5-k)
    res=[]
    for s,ratio,d0,ps in info:
        low,high=sorted([s*lo,s*hi])
        a,b=ratio*arb(low).exp(),ratio*arb(high).exp()
        q=(-2*PI*arb('0.8')*a/d0).exp()
        sums=[q/(1-q)]
        for d in range(1,n):
            sums.append(sum(int(stirling(d,h,kind=2))*factorial(h)*q**h/(1-q)**(h+1) for h in range(1,d+1)))
        count=sum(comb(n,j)*2**j*(1-(-1)**(n-j))*sums[j] for j in range(n))
        factor=1+count/arb('0.36')**3
        vs=[sum(v*(b**e if e>=0 else a**e) for e,v in ls)*factor for ls in ps]
        if s==-1:
            # We reordered the same H, leaving its primal/dual identities fixed.
            pass
        res.append(vs)
    return [min(u.upper(),v.upper()) for u,v in zip(*res)]


def allrows(c,norm):
    if norm<=0:return np.empty((0,c.rows),dtype=np.int64)
    ci=np.array(c.tolist(),np.int64)
    if c.rows==5:
        # Checked exact fast five-dimensional enumeration, with arbitrary-int fallback.
        from certify import all_vectors
        try:return all_vectors(c,norm)
        except (AssertionError,OverflowError):pass
    found=[v for _,v in exact_vectors(ci.tolist(),norm)]
    return np.array(found,dtype=np.int64).reshape(-1,c.rows)


def merge(hist,values,mass):
    if not len(values):return
    rows,idx=np.unique(values,axis=0,return_inverse=True)
    w=np.zeros(len(rows),np.int64)
    assert int(np.sum(mass,dtype=object))<2**63
    np.add.at(w,idx,mass)
    for r,wt in zip(rows,w):
        key=tuple(map(int,r))
        hist[key]=hist.get(key,0)+int(wt)


@lru_cache(maxsize=20000)
def completion(v):
    v=sp.Matrix(v)
    h,t=fmpz_mat([[int(x)] for x in v]).hnf(transform=True)
    w=sp.Matrix(t.tolist()).inv()
    assert w[:,0]==v or w[:,0]==-v
    return w[:,1:]


def quotient_planes(u,amin,nd,blocks):
    """Enumerate projected second generators in four dimensions for short first vectors."""
    rows=allrows(u,isqrt(4*nd//3))
    hist={}
    for vv in rows:
        v=sp.Matrix(vv)
        z=reduce(gcd,(abs(int(x)) for x in vv))
        v0=v/z
        w=completion(tuple(map(int,v0)))
        a=int((v0.T*u*v0)[0]); dot=v0.T*u*w
        proj=a*w.T*u*w-dot.T*dot
        ms=allrows(proj,nd//(z*z))
        if not len(ms):continue
        # Python verifies the bounds of the subsequent int64 arrays.
        max_m=int(abs(ms).max())
        assert 4*max_m*max(abs(int(x)) for x in dot)+z*a < 10**8
        d=np.array(dot.tolist(),np.int64)[0]@ms.T
        cs=exact_q(ms,proj)
        assert max(map(int,cs))<2**62
        cs=cs.astype(np.int64)
        lo=-((2*d+z*a)//(2*a)); hi=(z*a-2*d)//(2*a)
        wt=np.zeros(len(ms),np.int64)
        for offset in range(z+1):
            q=lo+offset
            dot0=a*q+d
            rhs=cs+dot0*dot0
            valid=(q<=hi)&(rhs>=(z*a)**2)
            equal=rhs==(z*a)**2
            edge=2*np.abs(dot0)==z*a
            wt+=np.where(valid,np.where(equal&edge,1,np.where(equal|edge,3,6)),0)
        keep=wt>0
        if not np.any(keep):continue
        ca,cb=blocks
        def detform(m):
            d=w.T*m*v
            return (v.T*m*v)[0]*(w.T*m*w)-d*d.T
        aa=detform(ca);bb=detform(cb);ab=detform(ca+cb)-aa-bb
        vals=np.column_stack([exact_q(ms[keep],y) for y in [aa,ab,bb]])
        assert max(abs(int(vals.max())),abs(int(vals.min())))<2**52
        merge(hist,vals.astype(np.int64),wt[keep])
    return hist


def positive_float(a):
    return np.nextafter(float(a.upper()),np.inf)


def components(data,info,low,high,vc=12,rc=5):
    k,a,b,ai,bi=data
    ct=majorants(info,low,high,k)
    result=[]
    verr,perr=[],[]
    for dual,(ca,cb) in enumerate([(a,b),(ai,bi)]):
        scale=1/arb(int((ca+cb).det())).root(5)
        ea,eb=Fraction(-2*(5-k),5),Fraction(2*k,5)
        if dual:ea,eb=-ea,-eb
        def lower(e):
            y=low if e>=0 else high
            return (arb(y)*e.numerator/e.denominator).exp()
        wa,wb=lower(ea),lower(eb)
        target=float(wa/wb)
        ratio=(Fraction(target).limit_denominator(32) if target>=1 else
               1/Fraction(1/target).limit_denominator(32))
        ua,ub=ratio.numerator,ratio.denominator
        center=ua*ca+ub*cb
        tr=sp.Matrix(integer_reduce(np.array(center,float))[1])
        ca,cb=tr.T*ca*tr,tr.T*cb*tr
        center=ua*ca+ub*cb
        div=reduce(gcd,(abs(int(x)) for x in center))
        u=center/div
        tau=scale*div*min((wa/ua).lower(),(wb/ub).lower())
        nv=ceil_upper(arb(vc)/tau);nd=ceil_upper((arb(rc)/tau)**2)
        sm=allrows(u,min(int(u[i,i]) for i in range(5)))
        amin=int(exact_q(sm,u).min())
        v=allrows(u,nv)
        x=np.column_stack((exact_q(v,ca),exact_q(v,cb))).astype(np.int64)
        vh={};merge(vh,x,np.ones(len(x),np.int64)*6)
        vmax=max((4*nd+amin**2)//(4*amin),isqrt(4*nd//3))
        # A projected enumeration controls memory at anisotropic end segments.
        size=float((vmax**2.5)/int(u.det())**.5)
        if size<=175000:
            rows=allrows(u,vmax)
            ui=np.array(u,np.int64)
            assert 25*int(abs(rows).max())**2*int(abs(ui).max())<2**63 and 10*vmax**2<2**63
            q=integer_planes(rows,ui,nd)
            aa,bb=[compound(np.array(m.tolist(),dtype=object)) for m in (ca,cb)]
            ab=compound(np.array((ca+cb).tolist(),dtype=object))-aa-bb
            vals=np.column_stack([exact_q(q[:,:10],sp.Matrix(f.tolist())) for f in [aa,ab,bb]]).astype(np.int64)
            ph={};merge(ph,vals,q[:,10])
        else:
            ph=quotient_planes(u,amin,nd,(ca,cb))
        for p,hist,es in [(1,vh,[ea,eb]),(2,ph,[2*ea,ea+eb,2*eb])]:
            assert all(w%6==0 for w in hist.values())
            co=np.array(list(hist.keys()),np.int64)
            wt=np.array([w//6 for w in hist.values()],np.int64)
            assert co.min()>=0 and int(co.max())<2**52 and int(wt.max())<2**52
            result.append((co,wt,scale**p,es,dual,p))
        # Enclose the sum of bare exponential tails. nu=3 Dirichlet bound.
        ell=(amin*tau).sqrt()
        nv_bound=(1+2*arb(vc+1).sqrt()/ell)**5
        np_bound=(1+4*arb(rc+1).sqrt()/ell)**5*(1+2*arb(rc+1)/ell**2+2*arb(rc+1).sqrt()/ell)**5
        verr.append(min((2*nv_bound).upper(),(vc**3*arb(6).zeta()*ct[dual]).upper())*(-PI*vc).exp())
        perr.append(min((2*np_bound).upper(),(rc**6*arb(6).zeta()*arb(5).zeta()*ct[dual+2]).upper())*(-2*PI*rc).exp())
    from tail_bounds import split_upper
    bucket=[arb(0),arb(0)]
    for co,wt,scale,es,dual,p in result:
        qlower=np.zeros(len(co))
        for j,e in enumerate(es):
            x=low if e>=0 else high
            f=scale*(arb(x)*e.numerator/e.denominator).exp()
            f=np.nextafter(float(f.lower()),-np.inf)
            qlower=np.nextafter(qlower+np.nextafter(co[:,j]*f,-np.inf),-np.inf)
        assert qlower.min()>0
        powers=np.frexp(qlower)[1]-1
        for power in np.unique(powers):
            bucket[p-1]+=int(wt[powers==power].sum())*arb(2)**(-3*int(power))
    vv,pp=split_upper(*bucket,vc,rc)
    vs=min(sum(verr).upper(),vv.upper());ps=min(sum(perr).upper(),pp.upper())
    # Each row gives errors for first, second derivatives in x=log block ratio.
    v=6*vs;w=10*(PI*(vc+1)+1)*vs
    e1=[v/X5,w/X5]
    e3=[(arb(5)/4*v+6*ps)/(X4*X5),(arb(5)/4*w+250*ps)/(X4*X5)]
    wil=[arb(5).zeta()*(a+PI*b/15) for a,b in zip(e1,e3)]
    return result,np.array([[positive_float(t) for t in z] for z in [e3,wil]])
