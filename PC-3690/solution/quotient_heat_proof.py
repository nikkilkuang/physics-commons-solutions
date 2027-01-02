"""Directed sign, marked-value and tail checks for the quaternary section functional."""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import ceil
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import arb, arb_mat, arb_poly, ctx
from sympy import mobius

from ambient import bounds
from check_axis_functional import Radial
from polar_cells import angular, radial_controls
from polar_proof import Proof
from spectral_bound import rational_lag
from verify_spectral import A, PI, scaled


def number(x):
    return A(Fraction(str(x)))


def whole(l,h):
    return arb(l).union(arb(h))


def magnitude(p,x):
    return sum((abs(c)*x**j for j,c in enumerate(p)),arb(0))


def enclosure(p,x):
    mid=x.mid()
    q=p(arb_poly([mid,1]))
    rad=abs(x-mid).upper()
    error=sum((abs(q[i])*rad**i for i in range(1,len(q))),arb(0))
    return q[0]+arb(0,error.upper())


class SectionProof(Proof):
    def __init__(self,record):
        spec=record['parameters'];self.spec=spec
        degree=spec['section']
        nt=len(spec['scales']) if degree>=0 else 0
        n=nt*(degree+1)
        coeff=record['coefficients']
        params=dict(obj=spec['objective'],orientation=spec['orientation'],lo=spec['lo'],hi=spec['hi'],
                    other=spec['other'] or spec['lo'],degree=spec['heat'],order=spec['order'],
                    mixed=spec['mixed'],coeff=coeff[:len(coeff)-n],ceiling=spec.get('local_ceiling',False),
                    local_energy=spec.get('local_energy',-1))
        super().__init__(params)
        area=arb(1) if spec.get('local_ceiling') else arb(151)/128
        self.ar=[max(area,x) for x in self.ar]
        self.quot=[]
        self.aq=arb(0)
        self.bc=arb(0)
        for k in range(nt):
            t=number(spec['scales'][k])
            assert 1<=t<=2
            c=coeff[len(coeff)-n+k*(degree+1):len(coeff)-n+(k+1)*(degree+1) or None]
            assert len(c)==degree+1
            v=arb_poly([]);w=arb_poly([])
            for j,y in enumerate(c):
                val=number(y);eps=(-1)**j
                pol=arb_poly([A(h) for h in rational_lag(j,Fraction(2))])
                v+=val*pol(arb_poly([0,t]))
                w+=eps*val*pol
                self.aq+=eps*val/(2*t*t)
                self.bc-=val/2
            one=w.derivative()-w
            two=one.derivative()-one
            self.quot.append((t,v,w,one,two))
        self.vector=self.residual[1-self.o][0]
        for t,v,*_ in self.quot:
            if t==1:
                self.vector=self.vector.plus(Radial(list(-v)))
        self.plane=self.combination(self.o+2,[arb(1)]*(self.S+1))
        self.mob=[(d,int(mobius(d))) for d in range(1,8) if mobius(d)]

    def ordinary(self,s,l,h):
        domains=self.domains(s,l,h)
        if s in (1-self.o,2+self.o):
            # The first domain always contains exactly the distinguished branch.
            # The zero-vector pairing is enclosed with one outward rounding unit.
            first=domains.pop(0)
            assert first[0]==0 if s<2 else first==(1.,1.)
        return domains

    def plane_remainder(self,l,h,qlo,qhi,start):
        """Absolute bound on the omitted Möbius sum on a finite radial rectangle."""
        ans=arb(0)
        for t,_,p,*_ in self.quot:
            low=arb(l)**2/(4*PI*t*arb(qhi))
            high=arb(h)**2/(4*PI*t*arb(qlo))
            D=max(0,p.degree())
            ratio=(1+arb(1)/start)**(2*D+1)*(-low*(2*start+1)).exp()
            assert ratio<1
            first=arb(start)*magnitude(p,high*start**2)*(arb(h)-low*start**2).exp()
            ans+=arb(h)/(2*PI*t*t*arb(qlo).sqrt())*first/(1-ratio)
        return ans.upper()

    def extra(self,s,x,q,derivatives=False):
        a=b=c=arb(0)
        if s<2:
            for t,v,*_ in self.quot:
                if t==1:continue
                delta=t-1;ex=(-delta*x).exp()
                if derivatives:
                    b-=ex*enclosure(v.derivative().derivative()-2*delta*v.derivative()+delta**2*v,x)
                else:a-=ex*enclosure(v,x)
            return a,b,c
        for t,_,p,p1,p2 in self.quot:
            base=x*x/(4*PI*t*q)
            # p includes the eigenvalue (-1)^j; the residual has the plus sign.
            for d,mu in self.mob:
                y=d*d*base
                pref=mu*d*(x-y).exp()/(2*PI*t*t*q.sqrt())
                z=enclosure(p,y)
                if derivatives:
                    z1=y*enclosure(p1,y);z2=y*y*enclosure(p2,y)
                    b+=pref*((x+2)*z+(4+6/x)*z1+4*z2/x)
                    c+=pref*x/q**2*(3*z/4+3*z1+z2)
                else:a+=pref*x*z
        return a,b,c

    def extra_lower(self,s,l,h,qa,qb):
        x=whole(l,h);q=whole(qa,qb)
        _,dx,dq=self.extra(s,x,q,True)
        err=(max(arb(0),dx.upper())*(arb(h)-arb(l))**2+
             max(arb(0),dq.upper())*(arb(qb)-arb(qa))**2)/8
        if s>=2:err+=self.plane_remainder(l,h,qa,qb,8)
        lower=[]
        for v in [l,h]:
            ends=[self.extra(s,arb(v),arb(j))[0].lower() for j in set([qa,qb])]
            lower.append(min(ends)-err)
        return lower

    def large(self,s,T):
        """Total absolute contribution of all normalized residuals from x >= T."""
        U=arb(T)+1
        base=arb(0);degree=0
        for r in self.residual[s]:
            base+=magnitude(r.p,U)
            base+=sum((abs(c)*scaled(k,T) for k,c in r.k.items()),arb(0))
            degree=max(degree,r.p.degree())
        if s==1-self.o:
            for t,v,*_ in self.quot:
                base+=magnitude(v,U)
                degree=max(degree,v.degree())
        if s==2+self.o:
            # Every positive monomial bound in plane_remainder is decreasing
            # on [T,infinity); its logarithmic derivative is bounded below in modulus.
            for t,_,p,*_ in self.quot:
                assert 1+arb(2*max(0,p.degree())+1)/T < arb(T)/(2*PI*t*self.qH)
            base+=self.plane_remainder(T,T,self.qL,self.qH,1)
        if s<2:
            count=(1+2*(U/PI).sqrt())**5
        else:
            size=U/(2*PI)
            count=(1+2*(2*size/arb(3).sqrt()).sqrt())**5*(1+4*size)**5
        ratio=(-arb(1)).exp()*(1+1/U)**(10+degree)
        assert ratio<1
        return (count*base*(-arb(T)).exp()/(1-ratio)).upper()

    def ordinary_cover(self,s,start,T):
        cells=0;angles=0;least=1.e200
        grid=np.linspace(start,T,ceil((T-start)/.9)+1)
        todo=[(float(l),float(h),0) for l,h in zip(grid,grid[1:])]
        while todo:
            l,h,k=todo.pop()
            rr=radial_controls(self.residual[s],l,h)
            domains=self.ordinary(s,l,h)
            stack=[(a,b,0) for a,b in domains]
            ok=True;local=1.e200;count=0
            while stack:
                a,b,d=stack.pop()
                matrix=rr*angular(a,b,self.S).transpose()
                value=min(v.lower() for v in matrix.entries())
                if value>0:
                    local=min(local,bounds(value)[0]);count+=1;continue
                if a==b or d>=7 or any(not matrix[i,j]>0 for i in range(matrix.nrows()) for j in (0,self.S)):
                    ok=False;break
                m=(a+b)/2
                stack.extend([(a,m,d+1),(m,b,d+1)])
            if ok:cells+=1;angles+=count;least=min(least,local);continue
            if k>24:raise ArithmeticError(('ordinary',s,l,h,a,b,bounds(value)))
            mid=(l+h)/2;todo.extend([(l,mid,k+1),(mid,h,k+1)])
        return dict(radial=cells,angular=angles,minimum=least)

    def distinguished_cover(self,s,start,T):
        row=self.vector if s<2 else self.plane
        grid=np.linspace(start,T,ceil((T-start)/.75)+1)
        ql,qh=bounds(self.qL)[0],bounds(self.qH)[1]
        if s<2:ql=qh=1.
        todo=[(float(l),float(h),ql,qh,0) for l,h in zip(grid,grid[1:])]
        cells=0;least=1.e200
        while todo:
            l,h,qa,qb,k=todo.pop()
            rr=radial_controls([row],l,h)
            lo,hi=self.extra_lower(s,l,h,qa,qb)
            n=rr.nrows()-1
            value=min((rr[j,0]+((n-j)*lo+j*hi)/n).lower() for j in range(n+1))
            if value>0:
                cells+=1;least=min(least,bounds(value)[0]);continue
            if k>34:raise ArithmeticError(('section',s,l,h,qa,qb,bounds(value)))
            # The Gaussian argument varies quadratically with x and inversely with q.
            if s>=2 and (qb-qa)*h>2*(h-l)*qa:
                m=(qa+qb)/2;todo.extend([(l,h,qa,m,k+1),(l,h,m,qb,k+1)])
            else:
                m=(l+h)/2;todo.extend([(l,m,qa,qb,k+1),(m,h,qa,qb,k+1)])
        return dict(cells=cells,minimum=least)

    def marked_value(self,goal):
        r=self.combination(self.o,[arb(1)]*(1+self.S))
        todo=[(bounds(self.qL)[0],bounds(self.qH)[1],0)]
        cells=0;least=1.e200
        while todo:
            a,b,k=todo.pop();q=whole(a,b)
            z=self.constant+self.bc+self.aq/q.sqrt()
            for j in range(1,self.N+1):
                x=PI*j*j*q;z+=(-x).exp()*r.range(*bounds(x))
            if z>goal:
                cells+=1;least=min(least,bounds(z)[0]);continue
            if k>30:raise ArithmeticError(('marked',a,b,bounds(z)))
            m=(a+b)/2;todo.extend([(a,m,k+1),(m,b,k+1)])
        return cells,least

    def run(self,goal,verbose=False):
        assert not self.spec.get('fibres',False)
        result=[];tail=arb(0)
        for s in range(4):
            for T in (88,104,128,160,208,272):
                loss=self.large(s,T)
                if loss<number(.00000005):break
            else:raise ArithmeticError('tail')
            tail+=loss
            start=bounds(PI*(1+s//2)*(self.flo[s] if s<2 else self.ar[s%2]))[0]
            primary=self.ordinary_cover(s,start,T)
            special=self.distinguished_cover(s,start,T) if s in (1-self.o,2+self.o) else None
            result.append(dict(slot=s,T=T,loss=bounds(loss)[1],ordinary=primary,section=special))
            if verbose:print(result[-1],flush=True)
        cells,value=self.marked_value(number(goal)+tail)
        lower=bounds(arb(value)-tail)[0]
        assert arb(lower)>number(goal)
        return dict(signs=result,marked_cells=cells,lower=lower,goal=goal)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--goal',type=float,required=True)
    p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=180
    start=perf_counter();r=SectionProof(json.loads(a.file.read_text())).run(a.goal,True)
    r['seconds']=perf_counter()-start;print(r,flush=True)
    if a.out:a.out.write_text(json.dumps(r,indent=1)+'\n')
