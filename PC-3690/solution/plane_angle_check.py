"""Arb check of the four heat residuals for a marked binary plane."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, ceil, floor
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb, arb_mat, arb_poly, ctx

from ambient import bounds
from check_axis_functional import Radial
from polar_cells import radial_controls
from rank23_heat import BLOCK_TRACE_ROWS, PlaneHeat
from verify_spectral import A, PI, scaled

R,H=sp.symbols("r h")


@lru_cache(80)
def substitution(degree,tag):
    if tag=="vector":
        m,n=R,0
    elif tag=="mixed_in":
        m,n=2-R,1-R
    elif tag=="mixed_out":
        m,n=R,0
    elif tag=="full_in":
        m,n=2-2*R-(1-R)**2*H,(1-R)**2*(1-H)
    else:
        assert tag=="full_out"
        m,n=2*R+(1-R)**2*H,R**2
    result={}
    for a,b in degree:
        poly=sp.Poly(sp.expand(m**a*n**b),R,H)
        result[(a,b)]=[(i,int(c)) for i,c in poly.terms() if c]
    return result


def rows(model,s,tag):
    output={}
    for (a,b),terms in substitution(tuple(model.angles),tag).items():
        raw=model.res[s][a,b]
        for idx,val in terms:
            output[idx]=output.get(idx,Radial()).plus(raw.scale(val))
    return {i:r for i,r in output.items() if r.k or len(r.p)>0}


def numerical_count(p,x):
    t=x/(p*PI)
    if p==1:
        return (1+2*t.sqrt())**5
    a=(2*t/arb(3).sqrt()).sqrt()
    b=(t*t+t/(2*arb(3).sqrt())).sqrt()
    return (1+2*a)**5*(1+2*b)**5


class ProjectedProof(PlaneHeat):
    def __init__(self,z):
        super().__init__(z['objective'],z['degree'],z['order'],z['mixed'],
                         trace_order=z.get('trace_order',-1))
        self.o=z['orientation']
        self.lo,self.hi,self.q=[A(F(str(z[t]))) for t in ['lo','hi','q']]
        self.cut=[A(F(str(z[t]))) for t in ['cutv','cutp']]
        self.sgn=z['sign']
        self.co=[A(F(str(v))) for v in z['coeff']]
        assert self.sgn in (-1,0,1) and self.q>=1 and self.lo>0 and self.hi>=self.lo
        assert len(self.co)==len(self.labels)
        if z.get('block_trace', False):
            weights = [F(str(z['coeff'][j])) for j in self.hessian]
            assert all(sum(w*row[j] for w,row in zip(weights, BLOCK_TRACE_ROWS)) >= 0
                       for j in range(4))
        else:
            assert all(self.co[j]>=0 for j in self.hessian)
        from polar_heat import Polar
        axial=Polar(z['objective'],0,1.,1.,1.,z['degree'],z['order'],z['mixed'])
        rhs=axial.rhs+[arb(0)]*(len(self.co)-len(axial.rhs))
        self.offset=self.sgn*self.base+sum((c*b for c,b in zip(self.co,rhs)),arb(0))
        self.res=[]
        for s in range(4):
            out={t:Radial() for t in self.angles}
            out[0,0]=self.physical[s].scale(self.sgn)
            for c,f in zip(self.co,self.raw[s]):
                for t,g in f.items():
                    out[t]=out[t].plus(g.scale(-c))
            self.res.append(out)

    def pure(self,s):
        p=1+s//2
        m=(p if s%2==self.o else 0)
        n=int(p==2 and s%2==self.o)
        return sum_radials((r,m**a*n**b) for (a,b),r in self.res[s].items())

    def domain(self,s,left,right):
        p=1+s//2
        l,h=arb(left)/(p*PI),arb(right)/(p*PI)
        same=s%2==self.o
        def segment(tag,a,b,hmax=0.):
            if a>b or b<0 or a>1:
                return []
            return [(tag,max(0.,bounds(a)[0]),min(1.,bounds(b)[1]),0.,hmax)]
        if p==1:
            res=segment('vector',arb(0),1-1/h) if same else segment('vector',self.q/(self.hi**2*h),arb(1))
            if not h<self.cut[0]:
                res.append(('vector',float(same),float(same),0.,0.))
            return res
        mix='mixed_in' if same else 'mixed_out'
        full='full_in' if same else 'full_out'
        out=segment(mix,(self.q if same else self.q**2/self.hi**2)/h**2,arb(1))
        if not h<self.cut[1]:
            out.append((mix,0.,0.,0.,0.))
        if same:
            return out+segment(full,self.q.sqrt()/(self.hi*h),arb(1),1.)
        jmax=int((self.hi*h).upper().ceil().unique_fmpz())
        for j in range(1,jmax+1):
            out+=segment(full,j/(self.hi*h),j/(self.lo*l),1.)
        return out

    def tail(self,s,T):
        p=1+s//2
        deg=max(0,*(g.p.degree() for g in self.res[s].values()))
        v=arb(0)
        for (a,b),g in self.res[s].items():
            v+=2**a*(sum((abs(c)*(T+1)**j for j,c in enumerate(g.p)),arb(0))
                     +sum((abs(c)*scaled(j,T) for j,c in g.k.items()),arb(0)))
        first=v*numerical_count(p,arb(T+1))*(-arb(T)).exp()
        ratio=(arb(T+2)/(T+1))**(10+deg)/arb(1).exp()
        assert ratio<1 and arb(T)>p*PI
        return (first/(1-ratio)).upper()


def sum_radials(items):
    v=Radial()
    for r,k in items:
        if k:
            v=v.plus(r.scale(k))
    return v


@lru_cache(14000)
def axis_bern(lo,hi,degree):
    a,b=arb(lo),arb(hi)
    mat=[]
    for i in range(degree+1):
        v=[]
        for k in range(degree+1):
            v.append(sum((A(F(comb(i,j)*comb(degree-i,k-j),comb(degree,k)))*a**(k-j)*b**j
                          for j in range(max(0,k-degree+i),min(k,i)+1)),arb(0)))
        mat.append(v)
    return mat


@lru_cache(18000)
def angular(exponents,a,b,c,d):
    na=max(i for i,j in exponents);nb=max(j for i,j in exponents)
    v=axis_bern(a,b,na);w=axis_bern(c,d,nb)
    return arb_mat([[x[i]*y[j] for i,j in exponents]
                    for x in (v[:1] if a==b else v) for y in (w[:1] if c==d else w)])


def finite(model,s,T,budget):
    p=1+s//2
    start=bounds(p*PI*(model.q if p==1 else model.lo))[0]
    names=['vector'] if p==1 else ['mixed_in','full_in'] if s%2==model.o else ['mixed_out','full_out']
    polys={k:rows(model,s,k) for k in names}
    # Each integer cell is charged at most 1/T of the allowed total loss.
    edges=sorted(set([start,*map(float,range(ceil(start),T+1))]))
    assert edges[0]==start and edges[-1]==T
    stack=[(a,b,0) for a,b in zip(edges,edges[1:])]
    radial=0;angular_boxes=0;least=float("inf")
    while stack:
        l,h,dep=stack.pop()
        if dep>25:
            raise ArithmeticError(('unresolved physical sign',s,l,h))
        # At high radial arguments a tiny negative physical mass is permissible.
        k=floor(l)
        allowed=budget/T*arb(k).exp()/numerical_count(p,arb(k+1)) if k>=20 else arb(0)
        tags=model.domain(s,l,h)
        rtable={}
        local=0;minimum=float("inf");ok=True
        for tag,a,b,c,d in tags:
            if tag not in rtable:
                rs=polys[tag]
                if not rs:
                    raise ArithmeticError(('zero residual',s,tag))
                rtable[tag]=radial_controls(list(rs.values()),l,h)
            pol=rtable[tag]
            exponents=tuple(polys[tag])
            todo=[(a,b,c,d,0)]
            while todo:
                u,v,w,y,n=todo.pop()
                block=pol*angular(exponents,u,v,w,y).transpose()
                low=min(z.lower() for z in block.entries())
                if low+allowed>0:
                    local+=1;minimum=min(minimum,bounds(low)[0]);continue
                if n>=12 or (u==v and w==y):
                    ok=False;break
                # A failed corner in the true angular rectangle requires a radial split.
                nc=(1 if w==y else 1+max(j for i,j in exponents))
                if any(not block[i,j]+allowed>0 for i in (0,block.nrows()-1)
                       for j in (0,nc-1,block.ncols()-nc,block.ncols()-1)):
                    ok=False;break
                if v-u>=y-w:
                    mid=(u+v)/2;todo.extend([(u,mid,w,y,n+1),(mid,v,w,y,n+1)])
                else:
                    mid=(w+y)/2;todo.extend([(u,v,w,mid,n+1),(u,v,mid,y,n+1)])
            if not ok:
                break
        if ok:
            radial+=1;angular_boxes+=local;least=min(least,minimum)
        else:
            mid=(l+h)/2
            stack.extend([(l,mid,dep+1),(mid,h,dep+1)])
    return dict(radial=radial,angular=angular_boxes,smallest_scaled=least)


def cert(file,T,budget):
    ctx.prec=170
    z=json.loads(file.read_text());m=ProjectedProof(z)
    total=arb(0);rr=[]
    for s in range(4):
        side=A(F(budget))/4
        tail=m.tail(s,T)
        r=dict(slot=s,tail=bounds(tail)[1],**finite(m,s,T,side))
        print(r,flush=True);rr.append(r);total+=side+tail
    return dict(source=file.name,T=T,budget=budget,offset=bounds(m.offset),loss=bounds(total)[1],slots=rr)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('file',type=Path);ap.add_argument('--T',type=int,default=72)
    ap.add_argument('--budget',default='.008');ap.add_argument('--out',type=Path)
    a=ap.parse_args();t=perf_counter();r=cert(a.file,a.T,a.budget)
    r['seconds']=perf_counter()-t
    if a.out:
        a.out.write_text(json.dumps(r)+'\n')
    print(r['loss'],r['seconds'])
