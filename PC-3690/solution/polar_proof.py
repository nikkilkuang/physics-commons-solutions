"""Directed radial and angular replay of one polarized heat functional on a closed systole interval."""
from functools import lru_cache
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,json
import numpy as np
from flint import arb,ctx
from numba import njit

from ambient import bounds
from check_axis_functional import Radial
from polar_heat import Polar
from verify_spectral import A,PI


@lru_cache(16)
def coefficients(d):
    return np.array([[[float(F(comb(i,j)*comb(d-i,k-j),comb(d,k))) if j<=i and k-j<=d-i and j<=k else 0.
                        for j in range(d+1)] for k in range(d+1)] for i in range(d+1)])


@njit(cache=True)
def angular_lower(c,low,high,a,b):
    d=len(c)-1
    left=np.ones(d+1);right=np.ones(d+1)
    for j in range(d):
        left[j+1]=left[j]*a;right[j+1]=right[j]*b
    mn=1.e300;which=0
    for i in range(d+1):
        z=0.;ab=0.
        for k in range(d+1):
            w=0.
            for j in range(k+1):w+=c[i,k,j]*right[j]*left[k-j]
            # Every exact coefficient and product in w is nonnegative.
            v=w*low[k]
            z+=v;ab+=abs(v)
        h=np.nextafter(z-2.**-44*ab-2.**-800,-np.inf)
        if h<mn:mn=h;which=i
    return mn,which


def exact_bern(l,h,i,d):
    return [sum((A(F(comb(i,j)*comb(d-i,k-j),comb(d,k)))*h**j*l**(k-j)
                   for j in range(max(0,k-d+i),min(k,i)+1)),arb(0)) for k in range(d+1)]


class Proof(Polar):
    def __init__(self,z,lo=None,hi=None,other=None):
        lo=z['lo'] if lo is None else lo;hi=z['hi'] if hi is None else hi
        other=z['other'] if other is None else other
        local_ceiling=z.get('ceiling',False)
        super().__init__(z['obj'],z['orientation'],float(lo),float(hi),float(other),z['degree'],z['order'],z['mixed'],local_ceiling,z.get('local_energy',-1))
        self.qL,self.qH,self.opp=map(lambda q:A(F(str(q))),(lo,hi,other))
        self.flo=[self.opp,self.opp];self.flo[self.o]=self.qL
        self.ar=[arb(3).sqrt()*q/2 for q in self.flo]
        if not local_ceiling:
            self.ar=[max(arb(513)/512,q) for q in self.ar]
        self.co=list(map(lambda v:A(F(str(v))),z['coeff']))
        assert len(self.co)==len(self.labels) and all(v>=0 for v in self.co[-3:])
        self.constant=self.base+sum((v*r for v,r in zip(self.co,self.rhs)),arb(0))
        self.residual=[]
        for s in range(4):
            row=[self.physical[s]]+[Radial()] * self.S
            for v,fp in zip(self.co,self.features[s]):
                if not v.is_zero():row=[a.plus(b.scale(-v)) for a,b in zip(row,fp)]
            self.residual.append(row)
        self.numpy_b=coefficients(self.S)

    def domains(self,s,l,h):
        p=1+s//2;other=1-self.o;own=s%2==self.o
        tl=arb(l)/(p*PI);th=arb(h)/(p*PI)
        def interval(a,b):
            if a>1 or b<0 or b<a:return []
            return [(max(0.,bounds(a)[0]),min(1.,bounds(b)[1]))]
        if p==1 and not own:
            mx=int((self.qH*th).sqrt().upper().floor().unique_fmpz())
            return sum((interval(j*j/(self.qH*th),j*j/(self.qL*tl)) for j in range(mx+1)),[])
        if p==1:
            top=(1-self.ar[self.o]**2/(self.qH*th)).upper()
            # u=t/q ranges on a positive interval, and (u+j^2-1)^2/u
            # is convex there, so both extreme ratios suffice.
            ratios=[tl/self.qH,th/self.qL]
            for j in range(1,5):
                top=min(top,max(((u+j*j-1)**2/(4*j*j*u)).upper() for u in ratios))
            return interval(arb(0),top)+([] if th<(self.N+1)**2*self.qL else [(1.,1.)])
        if own:return [(1.,1.)]+interval(arb(0),1-self.ar[other]**2/(self.qH*th**2))
        return [(0.,0.)]+interval(self.opp/(self.qH*th**2),arb(1))

    def combination(self,s,marks):
        r=Radial()
        for v,q in zip(self.residual[s],marks):r=r.plus(v.scale(q))
        return r

    def tail(self,s,T):
        for j in range(16):
            l,h=arb(j)/16,arb(j+1)/16
            for i in range(self.S+1):
                if not self.combination(s,exact_bern(l,h,i,self.S)).above(T):return False
        return True

    def signs(self,s):
        p=1+s//2;start=bounds(p*PI*(self.flo[s] if p==1 else self.ar[s%2]))[0]
        for T in (64,80,96,128,256,512,1024,2048):
            if self.tail(s,T):break
        else:raise ArithmeticError(('tail',s))
        todo=[(start,float(T),0)];n=ang=0;minv=1.e200
        while todo:
            l,h,depth=todo.pop()
            if depth>37:raise ArithmeticError(('sign',s,l,h,self.domains(s,l,h)))
            bds=[bounds(f.range(l,h)) for f in self.residual[s]]
            lower=np.array([v[0] for v in bds]);upper=np.array([v[1] for v in bds])
            domains=self.domains(s,l,h)
            ok=True
            for a,b in domains:
                stack=[(a,b,0)]
                while stack:
                    u,v,ad=stack.pop()
                    low,ii=angular_lower(self.numpy_b,lower,upper,u,v)
                    if low>0:
                        minv=min(minv,low);ang+=1;continue
                    if v>u and ii not in (0,self.S) and ad<7:
                        mid=(u+v)/2;stack.extend([(u,mid,ad+1),(mid,v,ad+1)]);continue
                    ok=False;break
                if not ok:break
            if ok:n+=1;continue
            m=(l+h)/2;todo.extend([(l,m,depth+1),(m,h,depth+1)])
        return dict(tail=T,radial_cells=n,angular_cells=ang,minimum=minv)

    def marked(self,goal):
        ra=self.combination(self.o,[arb(1)]*(self.S+1))
        todo=[(bounds(self.qL)[0],bounds(self.qH)[1],0)];cells=[];lower=None
        while todo:
            l,h,d=todo.pop();q=arb(l).union(arb(h))
            z=self.constant
            for j in range(1,self.N+1):
                x=PI*j*j*q
                z+=(-x).exp()*ra.range(*bounds(x))
            if z>goal:
                b=bounds(z)[0];cells.append([l,h,b]);lower=b if lower is None else min(lower,b);continue
            if d>34 or h==l:raise ArithmeticError(('marked',l,h,str(z)))
            m=(l+h)/2;todo.extend([(l,m,d+1),(m,h,d+1)])
        return cells,lower

    def run(self,goal):
        cells,lower=self.marked(A(F(str(goal))))
        return dict(signs=[self.signs(s) for s in range(4)],marked=cells,lower=lower)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--goal',type=str,required=True)
    p.add_argument('--lo',type=float);p.add_argument('--hi',type=float);p.add_argument('--other',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=168
    m=Proof(json.loads(a.file.read_text()),a.lo,a.hi,a.other);r=m.run(a.goal)
    if a.out:a.out.write_text(json.dumps(r)+'\n')
    print(r['lower'],r['signs'])
