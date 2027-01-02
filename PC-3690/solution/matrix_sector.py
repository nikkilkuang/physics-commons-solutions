"""Directed physical eigenvalue and variation supports on ordered log-spectrum sectors."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations

import numpy as np
import sympy as sp
from flint import arb,ctx
from scipy.spatial import ConvexHull
from angular_spectrum import vertices
from verify_spectral import A

D=2**32


def outer(v):
    return (F(int((v*D).lower().floor().unique_fmpz()),D),
            F(int((v*D).upper().ceil().unique_fmpz()),D))


@lru_cache(1024)
def gram(code):
    V=sp.Matrix(vertices(code));G=V*V.T
    return V,[(ids,G.extract(ids,ids).inv()) for n in range(1,5) for ids in combinations(range(4),n)]


def angular(code,w):
    V,inv=gram(code)
    if min(w)==max(w):return arb(0)
    v=V*sp.Matrix(w);can=[]
    for ids,G in inv:
        s=v.extract(ids,[0]);z=G*s
        b=A(F((s.T*z)[0])).sqrt()
        if min(z)>=0:can.append(b)
        if max(z)<=0:can.append(-b)
    return min(q.lower() for q in can).union(max(q.upper() for q in can))


class Support:
    def __init__(self,points):
        self.lo=min(v[0] for v in points);self.hi=max(v[0] for v in points)
        hull=ConvexHull(np.array(points,float))
        slopes={F(0)}
        for a,b in hull.simplices:
            x,y=points[a];u,v=points[b]
            if x!=u:slopes.add(F(round(1024*(y-v)/(x-u)),1024))
        lower=[];upper=[]
        for m in sorted(slopes):
            t=[y-m*x for x,y in points]
            lower.append((m,min(t)));upper.append((m,max(t)))
        self.lines=[lower,upper]
        self.floats=[np.array(v,float) for v in self.lines]
        self.rate_lo=min(y/x for x,y in points);self.rate_hi=max(y/x for x,y in points)
    def bounds(self,y):
        m,b=self.floats[0].T;n,c=self.floats[1].T
        return np.max(y[...,None]*m+b,axis=-1),np.min(y[...,None]*n+c,axis=-1)
    def local(self,y):
        # A fixed enclosing line chosen at the center stays valid on the whole box.
        l,h=self.floats
        i=np.argmax(l[:,0]*y+l[:,1]);j=np.argmin(h[:,0]*y+h[:,1])
        return [[A(q) for q in row] for row in (self.lines[0][i],self.lines[1][j])]


@lru_cache(48)
def regions(code,lo,hi):
    slo,shi=A(F(str(lo))),A(F(str(hi)))
    cap=(4*shi/5).sqrt()
    r=(slo*cap**2/(2*(cap.cosh()-1))).sqrt().lower().union(shi.sqrt().upper())
    def log(w):
        return angular(code,tuple(w))*r
    eye=np.eye(5,dtype=int)
    ex=[log(tuple(map(int,row))) for row in eye]
    C=2*sum((t.sinh()-t for t in ex),arb(0))/5
    # Enclose sinh(t)-t by monotonicity before summing.
    C=2*sum(((t.lower().sinh()-t.lower()).union(t.upper().sinh()-t.upper()) for t in ex),arb(0))/5
    C=C.intersection((-shi/5).lower().union((shi/5).upper()))
    result=[]
    for p,side in [(1,0),(1,1),(2,0),(2,1)]:
        sign=1-2*side;boxes=[]
        for idx in combinations(range(5),p):
            L=sign*log(tuple(int(i in idx) for i in range(5)));e=L.exp()
            if p==2:
                d=log(tuple(int(i==idx[1])-int(i==idx[0]) for i in range(5)))/2
                cc=d.cosh()
            lo0,hi0=outer(e)
            for j in range(24):
                a=lo0+(hi0-lo0)*j/24;b=lo0+(hi0-lo0)*(j+1)/24
                q=A(a).union(A(b))
                rate=(q*q-1 if p==1 else 2*q.sqrt()*(q-1)*cc)-p*sign*C*q
                l,h=outer(rate)
                boxes.extend([(a,l),(a,h),(b,l),(b,h)])
        result.append(Support(sorted(set(boxes))))
    return result


def rate_supports(mode,code,lo,hi):
    if mode in ('conditioned','conditioned_mesh'):
        assert not code
        from conditional_rates import conditioned
        return conditioned(lo,hi)
    return regions(code,lo,hi) if mode else None


if __name__=='__main__':
    import sys
    ctx.prec=144
    for b in regions(sys.argv[1],.8,1.):
        print(float(b.lo),float(b.hi),[len(q) for q in b.lines],float(b.rate_lo),float(b.rate_hi))
