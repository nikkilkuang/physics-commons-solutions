"""Directed tensor-Bernstein replay of a marked heat functional, including all half-lines."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, ceil
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, arb_mat, arb_poly, ctx

from ambient import bounds
from polar_proof import Proof, exact_bern
from verify_spectral import A, PI, scaled


@lru_cache(32)
def conversion(d):
    return arb_mat([[A(F(comb(i,k),comb(d,k))) if k<=i else arb(0) for k in range(d+1)] for i in range(d+1)])


@lru_cache(36000)
def angular(l,h,d):
    return arb_mat([exact_bern(arb(l),arb(h),i,d) for i in range(d+1)])


def radial_controls(functions,l,h):
    degree=max(1,max(v.p.degree() for v in functions))
    keys=set().union(*(v.k for v in functions));left=arb(l);right=arb(h);width=right-left
    su={}
    for j in keys:
        a=scaled(j,l);b=scaled(j,h)
        a1=(1+j*a)/left;a2=(1+(j+1)*a1)/left
        curv=a2-2*a1+a
        assert curv>0
        su[j]=a,b,curv*width**2/8
    pol=arb_mat(degree+1,len(functions));ker=arb_mat(degree+1,len(functions))
    alpha=arb_poly([left,width])
    for n,v in enumerate(functions):
        p=v.p(alpha)
        for k in range(len(p)):pol[k,n]=p[k]
        lower=sum((-max(arb(0),c.upper())*e
                   for j,c in v.k.items() for a,b,e in [su[j]]),arb(0))
        start=sum((c*su[j][0] for j,c in v.k.items()),arb(0))+lower
        end=sum((c*su[j][1] for j,c in v.k.items()),arb(0))+lower
        for i in range(degree+1):ker[i,n]=((degree-i)*start+i*end)/degree
    return conversion(degree)*pol+ker


class BoxProof(Proof):
    def signs(self,s):
        r=self.residual[s];p=1+s//2
        start=bounds(p*PI*(self.flo[s] if p==1 else self.ar[s%2]))[0]
        for T in (64,80,96,128,256,512,1024,2048):
            if self.tail(s,T):break
        else:raise ArithmeticError(('tail',s))
        points=np.linspace(start,T,ceil((T-start)/1.1)+1)
        assert points[0]<=start and points[-1]==T
        todo=[(float(l),float(h),0) for l,h in zip(points[:-1],points[1:])]
        cells=angcells=0;least=1.e100
        while todo:
            l,h,depth=todo.pop();poly=radial_controls(r,l,h)
            if depth>33:raise ArithmeticError(('sign',s,l,h,self.domains(s,l,h)))
            ang=[(a,b,0) for a,b in self.domains(s,l,h)]
            ok=True;acount=0;minimum=1.e100
            while ang:
                a,b,ad=ang.pop()
                block=poly*angular(a,b,self.S).transpose()
                e=min((v.lower() for v in block.entries()),default=arb(1))
                if e>0:
                    minimum=min(minimum,bounds(e)[0]);acount+=1;continue
                if a==b or ad>=8 or any(not block[i,j]>0 for i in range(block.nrows()) for j in (0,self.S)):
                    ok=False;break
                m=(a+b)/2;ang.extend([(a,m,ad+1),(m,b,ad+1)])
            if ok:cells+=1;angcells+=acount;least=min(least,minimum)
            else:
                mid=(l+h)/2;todo.extend([(l,mid,depth+1),(mid,h,depth+1)])
        return dict(tail=T,radial_cells=cells,angular_cells=angcells,minimum=least)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--goal',required=True);p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=192;z=json.loads(a.file.read_text());z=z.get('spec',z);at=perf_counter()
    r=BoxProof(z).run(a.goal);print(r['lower'],r['signs'],perf_counter()-at,flush=True)
    if a.out:a.out.write_text(json.dumps(dict(spec=z,goal=float(a.goal),certificate=r,seconds=perf_counter()-at))+'\n')
