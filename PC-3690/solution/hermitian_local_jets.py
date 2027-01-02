"""Restricted derivative enclosures for the four-parameter binary and Hermitian charts."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import factorial
import json

import numpy as np
import sympy as sy
from flint import arb,arb_mat
from numba import njit

from ambient import bounds
from binary_fast import midrad
from certify import PI,X4,X5
from four_charts import action,am,block_metrics
from four_cover import Model
from four_flat_fast import endpoint,radial_tables
from flat_support import DATA
from kernel_table import mul
from lines import ball
from tail_bounds import split_upper


PAIRS=np.array(list(combinations_with_replacement(range(4),2)),np.int64)


@njit(cache=True)
def accumulate(table,low,high,weights,second):
    n=14 if second else 4
    lower=np.zeros(n);upper=np.zeros(n);mass=np.zeros(n)
    for k in range(len(weights)):
        a,b=low[k],high[k]
        assert .125<=a[0]<=b[0]
        x=endpoint(table,a[0]);y=endpoint(table,b[0])
        fl,fh=x[0,0],min(0.,y[0,1])
        sl,sh=max(0.,y[1,0]),x[1,1]
        assert fl<=fh and sl<=sh
        for j in range(n):
            u,v=mul(fl,fh,a[j+1],b[j+1])
            gross=max(abs(u),abs(v))
            if j>=4:
                p,q=PAIRS[j-4]+1
                il,ih=mul(a[p],b[p],a[q],b[q])
                if p==q:il=max(0.,il)
                g,h=mul(sl,sh,il,ih)
                u+=g;v+=h;gross+=max(abs(g),abs(h))
            lower[j]+=weights[k]*u;upper[j]+=weights[k]*v;mass[j]+=weights[k]*gross
    eps=(len(weights)+32)*2.**-48
    assert eps<.001
    return np.column_stack((np.nextafter(lower-eps*mass-2.**-800,-np.inf),
                            np.nextafter(upper+eps*mass+2.**-800,np.inf)))


def iv(l,h):
    return arb(float(l)).union(arb(float(h)))


class HermitianJets(Model):
    def __init__(self,record,j):
        floors=[None,arb(9)/8,arb(1),arb(1),arb(9)/8]
        super().__init__(record,j,section_floors=floors)
        assert self.n+self.t==4
        self.active=[]
        for s in range(4):
            p=1+s//2;side=s%2
            mon,A,_=self.coefficients(side,p)
            si,mi=np.nonzero(np.any(A!=0,axis=(2,3)))
            self.active.append([(tuple((1-2*side)*self.linear[p-1][ss]),mon[mm]) for ss,mm in zip(si,mi)])
        self.rtab=radial_tables()

    def lower_metrics(self,l,h):
        m=(l+h)*.5;logs=[iv(x,y) for x,y in zip(l[:self.n],h[:self.n])]
        logs.append(-sum(int(r)*v for r,v in zip(self.ranks,logs)))
        dl=[max(abs(arb(float(x))-float(t)),abs(arb(float(y))-float(t))).upper() for x,y,t in zip(l[self.n:],h[self.n:],m[self.n:])]
        mids=[arb(x) for x in m[:self.n]];mids.append(-sum(int(r)*v for r,v in zip(self.ranks,mids)))
        lower=[];ratios=[]
        for side in (0,1):
            sg=1-2*side;sc=[(sg*g).exp().lower() for g in logs]
            d=sum(dl)*((sc[0]/sc[1]) if not side else (sc[1]/sc[0])).sqrt()
            penalty=1/((1+d*d/4).sqrt()+d/2)**2
            sc[:2]=[a*penalty for a in sc[:2]]
            ratios.append(min((a/((sg*t).exp())).lower() for a,t in zip(sc,mids)))
            N=am(sy.eye(5))+sum((arb(t)*am(action(u) if not side else -action(u).T)
                                for t,u in zip(m[self.n:],self.units)),arb_mat(5,5))
            Z=N*am(self.b if not side else self.b.inv().T)
            blocks=block_metrics([u.inv() if side else u for u in self.blocks])
            D=sum((e*am(u) for e,u in zip(sc,blocks)),arb_mat(5,5))
            lower.append(Z.transpose()*D*Z*(self.scale if not side else 1/self.scale))
        return lower,ratios

    def factors(self,s,l,h,order):
        logs=[iv(x,y) for x,y in zip(l[:self.n],h[:self.n])]
        shear=[iv(x,y) for x,y in zip(l[self.n:],h[self.n:])]
        directions=[()]+([(j,) for j in range(4)] if order else [])+(list(map(tuple,PAIRS)) if order==2 else [])
        rr=np.zeros((len(self.active[s]),len(directions),2))
        for k,(v,powers) in enumerate(self.active[s]):
            ex=sum(int(a)*b for a,b in zip(v,logs)).exp()
            for t,d in enumerate(directions):
                val=ex
                for j,z in enumerate(v):
                    if j in d:val*=int(z)**d.count(j)
                for j,e in enumerate(powers):
                    n=d.count(j+self.n)
                    if n>e:val=arb(0);break
                    val*=factorial(e)//factorial(e-n)*shear[j]**(e-n)
                if not val.is_zero():rr[k,t]=bounds(val)
        return rr

    @staticmethod
    def enclose(row,f):
        labels,absolute,scalar,_,_=row
        mid,rad=midrad(f[...,0],f[...,1])
        k=len(f);eps=(k+16)*2.**-48
        z=labels@mid;err=(absolute@(rad+eps*np.abs(mid)))*(1+eps)+2.**-800
        l=np.nextafter(z-err,-np.inf);h=np.nextafter(z+err,np.inf)
        return (np.nextafter(l*np.where(l<0,scalar[1],scalar[0]),-np.inf),
                np.nextafter(h*np.where(h>0,scalar[1],scalar[0]),np.inf))

    def region_packet(self,l,h,vc=10,rc=4.75):
        mid=(l+h)*.5;lower,scale=self.lower_metrics(l,h)
        manager=getattr(self,'charge_manager',None)
        source=(self.packet(mid,False,rc,vc,lower_pair=lower) if manager is None
                else manager.source(l,h,lower,vc,rc))
        rows=[];mass=[arb(0),arb(0)]
        for s,(lab,w,si,mi,c,_) in enumerate(source):
            r=(lab,np.abs(lab),bounds(c),w,None)
            lo,hi=self.enclose(r,self.factors(s,mid,mid,1)[:,:1])
            k=1+s//2
            floor=np.nextafter(lo[:,0]*bounds(scale[s%2]**k)[0],-np.inf)
            take=floor<=(rc**2 if s>=2 else vc)
            assert np.all(floor[take]>.125),(s,float(floor[take].min()))
            bins=np.frexp(floor[take])[1]-1
            mult=w[take];mass[k-1]+=sum(int(mult[bins==j].sum())*arb(2)**(-3*int(j)) for j in np.unique(bins))
            rows.append((lab[take],np.abs(lab[take]),bounds(c),mult,floor[take]))
        v,p=split_upper(*mass,vc,rc)
        M=max(arb(1),((arb(h[0])-arb(l[1]))/2).exp().upper(),
              arb(int(max(self.ranks[:-1])))/2)
        err=[bounds(z/(X4*X5))[1] for z in (M*(arb(15)*v/2+6*p),
                 M**2*(arb(25)*(PI*(vc+1)+1)*v/2+250*p))]
        return rows,err

    def jet(self,data,l,h,order=2):
        rows,err=data;size=4 if order==1 else 14
        v=np.zeros((size,2))
        for s,r in enumerate(rows):
            f=self.factors(s,l,h,order)
            low,high=self.enclose(r,f)
            low[:,0]=np.maximum(low[:,0],r[4])
            v0=accumulate(self.rtab[s],low,high,r[3],order==2)
            v[:,0]=np.nextafter(v[:,0]+v0[:,0],-np.inf)
            v[:,1]=np.nextafter(v[:,1]+v0[:,1],np.inf)
        e=np.r_[np.full(4,err[0]),np.full(size-4,err[1])]
        return np.column_stack((np.nextafter(v[:,0]-e,-np.inf),np.nextafter(v[:,1]+e,np.inf)))


@lru_cache(5)
def chart(i,j):
    return HermitianJets(json.loads((DATA/'four_factors.json').read_text())[i],j)
