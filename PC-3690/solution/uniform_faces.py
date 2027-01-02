"""Uniform radial derivative bounds on every KZ form, including all ten shears."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb,factorial
from functools import lru_cache
from pathlib import Path
import argparse,json
from flint import arb
import sympy as sp
from certify import PI,X4,X5,X2,xi
from ambient import bounds
from lines import DATA,key,levi
from sympy.functions.combinatorial.numbers import stirling

def A(x):return arb(x.numerator)/x.denominator

def basis(i):return [F(t<i) for t in range(4)]
D=[basis(i) for i in range(5)]

def lin(*parts):
    return tuple(sum(F(s)*v[i] for s,v in parts) for i in range(4))

def average(js):
    return lin(*[(F(1,len(js)),D[j]) for j in js])

def extreme(lam,box,upper=True):
    p=sum(e*F(box[i][int((e>=0)==upper)]) for i,e in enumerate(lam))
    return A(p)

@lru_cache(None)
def mode_poly(n):
    return [(j,comb(n,j)*2**j*(1-(-1)**(n-j))) for j in range(n) if (n-j)%2]

def mode_count(n,q):
    total=arb(0)
    for j,c in mode_poly(n):
        val=q/(1-q) if not j else sum(int(stirling(j,i,kind=2))*factorial(i)*q**i/(1-q)**(i+1) for i in range(1,j+1))
        total+=c*val
    return total

def levi_floor(n,p,twos):
    if p==0 or p==n:
        return arb(1)
    assert twos>n
    if min(p,n-p)==1:
        return (1/arb(twos-n)-1/arb(twos))/xi(arb(twos))
    assert n==4 and p==2 and twos==5
    # F_4(A,1)=F_4(A^{-1},1)>=-1 by the vector split.
    return (X2*(1/arb(twos-n)-1/arb(twos))-
            (1/arb(twos-n+1)-1/arb(twos-1)))/(xi(arb(twos))*xi(arb(twos-1)))

class Face:
    def __init__(self,k):
        self.k=k;l=5-k
        short=tuple(range(k));long=tuple(range(k,5))
        aa=average(short);bb=average(long)
        ratio=lin((1,bb),(-1,aa))
        self.positive=[];self.target=[];self.uniform=[]
        max_slope=0
        for p,t in [(1,6),(4,6),(2,6),(3,6),(1,5),(3,5)]:
            ts=[];us=[]
            for j in range(max(0,p-l),min(k,p)+1):
                h=p-j;sa=t-h;sb=t-k+j
                e=F((5*j-k*p)*t,5)+(k-j)*h
                if t==5 and not e or t==6 and j==min(k,p):continue
                coef=arb(1)
                for i in range(h):coef*=xi(arb(t-k+j-i))/xi(arb(t-i))
                I=list(combinations(short,j));J=list(combinations(long,h))
                if t==6:
                    coef*=levi(k,j,sa,key(sp.eye(k)))*levi(l,h,sb,key(sp.eye(l)))
                else:
                    assert e>0
                    I=I[:1];J=J[:1];coef*=A(e)
                    us.append((coef*levi_floor(k,j,sa)*levi_floor(l,h,sb),lin((e,ratio))))
                exp=[]
                for u,v in product(I,J):
                    lam=lin((e,ratio),(sa*j,aa),(sb*h,bb),
                            *[(-sa,D[i]) for i in u],*[(-sb,D[i]) for i in v])
                    if t==5:assert all(w>=0 for w in lam)
                    else:max_slope=max(max_slope,sum(max(w,0) for w in lam))
                    exp.append(lam)
                ts.append((coef,list(dict.fromkeys(exp))))
            (self.positive if t==6 else self.target).append(ts)
            if t==5:self.uniform.append(us)
        self.slope=max_slope

    def imaginary_norm(self,box):
        k=self.k
        maxnorm=arb(0)
        for i in range(k):
            for j in range(k,5):
                norm=arb(0)
                for u in range(i+1):
                    for v in range(j,5):
                        mult=(F(1) if u==i else F(1,4))*(F(1) if v==j else F(1,4)*F(9,4)**(v-j-1))
                        # d_u/d_v = exp(-sum x_t over u<=t<v).
                        norm+=A(mult)*(-2*sum(arb(box[t][0]) for t in range(u,v))).exp()
                maxnorm=max(maxnorm,norm.upper())
        return maxnorm.sqrt()

    def test(self,box,infinite=True):
        k=self.k;l=5-k
        d=self.imaginary_norm(box)
        ub=[]
        for group in self.positive:
            ub.append(sum(c*max(extreme(a,box,True).upper() for a in es).exp() for c,es in group))
        lb=[]
        for group,us in zip(self.target,self.uniform):
            lb.append(sum(max((c*extreme(es[0],box,False).exp()).lower(),
                              (u*extreme(v,box,False).exp()).lower())
                          for (c,es),(u,v) in zip(group,us)))
        qv=2*arb(6).zeta()*(ub[0]+ub[1])/PI**3
        qp=48*arb(6).zeta()*arb(5).zeta()*(ub[2]+ub[3])/(2*PI)**5
        losses=[]
        for theta,N in [('.52',16),('.6',32),('.72',40),('.8',64),('.88',128),('.94',256),('.97',512)]:
            th=arb(theta);z=2*PI*th/d
            if infinite and not z>A(self.slope):continue
            b=1-th**2-(1+th**2)*((arb('3.2')/N).exp()-1)
            assert b>0
            losses.append((N*mode_count(k*l,(-z).exp())/b**3).upper())
        alpha=max(abs(F(2*k*p,5)-2*j) for p in (1,2,3,4)
                  for j in range(max(0,p-l),min(k,p)+1))
        for raw in ('.3','.4','.5','.6','.7','.8','.88','.94','.97'):
            th=arb(raw);z=2*PI*th/d
            if infinite and not z>A(self.slope):continue
            loss=3*A(alpha)*(1+th**2)/(1-th**2)**4
            losses.append((loss*mode_count(k*l,(-z).exp())).upper())
        if not losses:return [-1e100,-1e100]
        loss=min(losses)
        return [bounds(lb[0]-arb(k)/(5*X5)-loss*qv/X5)[0],
                bounds(lb[1]-arb([3,6,4,2][k-1])*X2/(5*X4*X5)-loss*(arb(5)/4*qv+qp)/(X4*X5))[0]]

def face_cover(k,g,depth=18):
    f=Face(k);box=[[-.15625,g] if i!=k-1 else [g,g] for i in range(4)]
    stack=[('',box)];leaves=[]
    while stack:
        code,rect=stack.pop()
        pos=f.test(rect)
        if min(pos)>0:leaves.append([code,pos]);continue
        # A point at the center can rule out a futile subdivision.
        midbox=[[(l+r)/2]*2 for l,r in rect]
        if len(code)>=depth or min(f.test(midbox))<=0:
            return None,dict(code=code,box=rect,center_lower=f.test(midbox))
        j=max(range(4),key=lambda i:rect[i][1]-rect[i][0])
        a,b=rect[j];mid=(a+b)/2
        for flag,r in [('0',[a,mid]),('1',[mid,b])]:
            sub=rect.copy();sub[j]=r
            stack.append((code+flag,sub))
    return dict(k=k,g=g,lower=-.15625,max_slope=str(f.slope),leaves=leaves),None

if __name__=='__main__':
    result=[]
    for k in range(1,5):
        # Search thresholds by bisection on a 1/16 log-ratio grid.
        lower=10;upper=60;best=None
        for _ in range(8):
            trial=(lower+upper)//2
            ok,fail=face_cover(k,trial/16)
            print(k,trial/16,len(ok['leaves']) if ok else fail['center_lower'],flush=True)
            if ok:upper=trial;best=ok
            else:lower=trial
            if upper-lower<=1:break
        if best is None:best,_=face_cover(k,upper/16)
        assert best
        result.append(best)
        (DATA/'uniform_faces.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
