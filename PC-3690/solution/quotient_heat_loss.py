"""Bound a marked-section functional by summing any adverse radial intervals."""
import argparse
import json
from math import ceil
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx

from ambient import bounds
from polar_cells import angular, radial_controls
from quotient_heat_proof import SectionProof, number
from verify_spectral import PI


class LossProof(SectionProof):
    def count(self, s, hi, special=False):
        if s < 2:
            radius = (arb(hi)/(PI*self.flo[s])).sqrt()
            digits=int((2*radius).upper().floor().unique_fmpz())+1
            return ((arb(digits)**(4 if special else 5)-1)/2).upper()
        area = arb(hi)/(2*PI)
        if special:
            assert s==2+self.o
            # Projecting perpendicular to the mark identifies *saturated*
            # planes containing the line with primitive projected lines.
            relative=area/self.ar[self.o]
            largest=int(relative.upper().floor().unique_fmpz())
            total=arb(0)
            for d in range(1,largest+1):
                ways=sum(k for k in range(1,d+1) if d%k==0)
                digits=int((2*relative/d).upper().floor().unique_fmpz())+1
                total+=ways*(arb(digits)**4-1)/2
            return total.upper()
        radius = (2*area/arb(3).sqrt()).sqrt()
        # Two independent signs in the reduced first vector and projection.
        # Each sublattice is counted at least once, including nonsaturated ones.
        return ((1+2*radius)**5*(1+2*area)**4/4).upper()

    def ordinary_bound(self, s, l, h, level):
        rr = radial_controls(self.residual[s],l,h)
        least = arb(0)
        for a,b in self.ordinary(s,l,h):
            edges = np.linspace(a,b,(1 << level)+1) if a<b else [a,a]
            for u,v in zip(edges,edges[1:]):
                block = rr*angular(float(u),float(v),self.S).transpose()
                least = min(least,min(z.lower() for z in block.entries()))
        return least

    def distinguished_bound(self, s, l, h, qa, qb):
        row = self.vector if s<2 else self.plane
        rr = radial_controls([row],l,h)
        lo,hi = self.extra_lower(s,l,h,qa,qb)
        n = rr.nrows()-1
        return min((rr[j,0]+((n-j)*lo+j*hi)/n).lower() for j in range(n+1))

    def finite(self, s, T, special, tolerance, max_depth):
        start = bounds((1+s//2)*PI*(self.flo[s] if s<2 else self.ar[s%2]))[0]
        grid = np.linspace(start,T,ceil(T-start)+1)
        qa,qb = bounds(self.qL)[0],bounds(self.qH)[1]
        if s<2 or not special:
            qa=qb=1.
        todo=[(float(l),float(h),qa,qb,0) for l,h in zip(grid,grid[1:])]
        intervals=[]
        while todo:
            l,h,q0,q1,k=todo.pop()
            weight=(-arb(l)).exp() if s<2 else 2*PI*(-arb(l)).exp()/arb(l)
            limit=number(tolerance)/max(arb(1),self.count(s,h,special))
            if special:
                v=self.distinguished_bound(s,l,h,q0,q1)
            else:
                v=self.ordinary_bound(s,l,h,0)
                if v*weight < -limit:
                    v=self.ordinary_bound(s,l,h,2)
            loss=(max(arb(0),-v)*weight).upper()
            if loss<=limit or k>=max_depth:
                intervals.append((l,h,bounds(loss)[1] if loss>0 else 0.))
            elif special and s>=2 and (q1-q0)*h>2*(h-l)*q0:
                mid=(q0+q1)/2
                todo.extend([(l,h,q0,mid,k+1),(l,h,mid,q1,k+1)])
            else:
                mid=(l+h)/2
                todo.extend([(l,mid,q0,q1,k+1),(mid,h,q0,q1,k+1)])
        # All sections at different q must use one cumulative count. Sort by
        # right endpoint. Any charge has at least one applicable interval;
        # repeated radial cells only increase the monotone majorant.
        peak=arb(0);total=arb(0);payments=[]
        for l,h,value in sorted(intervals,key=lambda t:-t[1]):
            cur=arb(value)
            if cur>peak:
                total+=(cur-peak)*self.count(s,h,special)
                peak=cur
                payments.append([h,value])
        return dict(cells=len(intervals),adverse=sum(int(v>0) for _,_,v in intervals),
                    loss=bounds(total)[1] if total>0 else 0.,payments=payments)

    def run_losses(self,goal,tolerance,max_depth):
        assert not self.spec.get('fibres',False)
        rows=[];loss=arb(0)
        for s in range(4):
            for T in (80,96,112,136,176,224,280):
                tail=self.large(s,T)
                if tail<number(.00000005):
                    break
            else:
                raise ArithmeticError('tail')
            rows.append(dict(slot=s,T=T,tail=bounds(tail)[1]))
            loss+=tail
            for special in ([False,True] if s in (1-self.o,2+self.o) else [False]):
                result=self.finite(s,T,special,tolerance,max_depth)
                name='section' if special else 'ordinary'
                rows[-1][name]=result
                loss+=arb(result['loss'])
                print(s,name,'cells',result['cells'],'adverse',result['adverse'],'loss',result['loss'],flush=True)
        cells,minimum=self.marked_value(number(goal)+loss)
        lower=bounds(arb(minimum)-loss)[0]
        assert arb(lower)>number(goal)
        return dict(rows=rows,loss=bounds(loss)[1],lower=lower,marked_cells=cells,goal=goal)


class PackingProof(LossProof):
    """Count the first reduced vector and the lifts in its orthogonal projection."""
    def count(self,s,hi,special=False):
        p=1+s//2
        t=arb(hi)/(p*PI)
        def lines(radius,n):
            return (((1+2*radius)**n-1)/2).upper()
        if p==1:
            return min(super().count(s,hi,special),lines((t/self.flo[s]).sqrt(),4 if special else 5)).upper()
        a=self.ar[s%2]
        if special:
            root=t/a
            cap=int(root.upper().floor().unique_fmpz())
            return min(super().count(s,hi,True),sum((sum(k for k in range(1,j+1) if j%k==0)*lines(root/j,4)
                                                      for j in range(1,cap+1)),arb(0))).upper()
        root=(2*t/(arb(3).sqrt()*self.flo[s%2])).sqrt()
        cap=int(root.upper().floor().unique_fmpz())
        return min(super().count(s,hi),sum((lines(root/j,5)*j*lines(t/(j*a),4)
                                            for j in range(1,cap+1)),arb(0))).upper()


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--goal',type=float,required=True)
    p.add_argument('--tolerance',type=float,default=.00012);p.add_argument('--depth',type=int,default=8)
    p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=152
    start=perf_counter();r=LossProof(json.loads(a.file.read_text())).run_losses(a.goal,a.tolerance,a.depth)
    r.update(seconds=perf_counter()-start,tolerance=a.tolerance,depth=a.depth)
    print('lower',r['lower'],'total loss',r['loss'],'seconds',r['seconds'],flush=True)
    if a.out:a.out.write_text(json.dumps(r,indent=1)+'\n')
