"""Interval jets of the third-weight coefficient on the rational binary charts."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from functools import lru_cache

import numpy as np
from numba import njit
from flint import arb

from ambient import bounds
from certify import PI,X4,X5
from flat_derivatives import interval
from kernel_table import FILE,phi,up,down,mul
from tail_bounds import split_upper


PAIRS=list(combinations_with_replacement(range(3),2))


def frac(q):
    return arb(q.numerator)/q.denominator


def normal(chart,lo,hi):
    mid=(lo+hi)/2
    a,b,x=[interval(l,h)-arb(v) for l,h,v in zip(lo,hi,mid)]
    d=max(abs(a).upper(),abs(b).upper(),abs((a+b)*chart.r/chart.s).upper())
    shear=abs(x)*((arb(mid[0])-arb(mid[1]))/2).exp()
    bound=((-d).exp()/(1+shear)**2).lower()
    assert bound>0
    return mid,bound


class BinaryJets:
    def __init__(self,chart):
        self.chart=chart
        self.table=np.load(FILE,mmap_mode='r')
        self.kinds=np.array([[1,2],[1,2],[4,-1],[5,-1]])
        self.weights=np.empty((4,2,2))
        self.lin=[]
        for s in range(4):
            self.lin.append(list(chart.linear) if s<2 else
                            [tuple(a+b for a,b in zip(chart.linear[i],chart.linear[j]))
                             for i,j in combinations_with_replacement(range(3),2)])
            for j,c in enumerate(([1,-.25] if s==0 else [-.25,1] if s==1 else [1,0])):
                self.weights[s,j]=bounds(arb(c)/(X4*X5))
    def factors(self,s,pos,lo,hi,order):
        w=[interval(l,h) for l,h in zip(lo,hi)];x=w[2]
        powers=[arb(1),x]
        for _ in range(3):powers.append(powers[-1]*x)
        ans=np.zeros((len(pos),4 if order==1 else 10,2))
        for j,(sec,h) in enumerate(pos):
            par=[frac(r)*(1-2*(s%2)) for r in self.lin[s][sec]]
            exp=(w[0]*par[0]+w[1]*par[1]).exp()
            for k,d in enumerate([()]+[(i,) for i in range(3)]+(PAIRS if order==2 else [])):
                der=d.count(2)
                if der>h:continue
                val=exp*powers[int(h-der)]
                for t in range(der):val*=int(h-t)
                for i in d:
                    if i<2:val*=par[i]
                ans[j,k]=bounds(val)
        assert np.isfinite(ans).all()
        return ans

    def make(self,lo,hi,vc,rc,block_lower=False):
        mid,b=normal(self.chart,lo,hi)
        ds=self.chart.packet(mid,vc,rc,lower_factor=b,lower_pair=self.chart.lower_pair(lo,hi) if block_lower else None)
        raw=[]
        for s,(data,_,weights,pos,_,_,_) in enumerate(ds):
            scale=self.chart.sectors[s][0]
            a,c=bounds(scale)
            low=np.nextafter(np.where(data>=0,data*a,data*c),-np.inf)
            high=np.nextafter(np.where(data>=0,data*c,data*a),np.inf)
            low[data==0]=0.;high[data==0]=0.
            factor=self.factors(s,pos,mid,mid,1)[:,0,:]
            floor=center_bounds(low,high,factor,bounds(b**(1+int(s>=2)))[0])
            assert np.min(floor)>0 and np.isfinite(floor).all()
            raw.append((low,high,weights,pos,floor))
        return raw

    def select(self,master,lo,hi,vc,rc):
        mid,b=normal(self.chart,lo,hi)
        data=[];tot=[arb(0),arb(0)]
        for s,(low,high,w,pos,first) in enumerate(master):
            p=int(s>=2)
            cf=self.factors(s,pos,mid,mid,1)[:,0,:]
            q=np.maximum(first,center_bounds(low,high,cf,bounds(b**(1+p))[0]))
            use=q<=(rc**2 if p else vc)
            data.append((low[use],high[use],w[use],pos,q[use]))
            assert len(w[use])>0 and np.min(q[use])>0
            bins=np.frexp(q[use])[1]-1
            tot[p]+=sum(int(w[use][bins==v].sum())*arb(2)**(-3*int(v)) for v in np.unique(bins))
        vs,ps=split_upper(*tot,vc,rc)
        M=max(arb(1),arb(self.chart.r)/(2*self.chart.s),((arb(hi[0])-arb(lo[1]))/2).exp().upper())
        err=[M*(5*6*vs/4+6*ps)/(X4*X5),
             M**2*(5*10*(PI*(vc+1)+1)*vs/4+250*ps)/(X4*X5)]
        return data,[bounds(a)[1] for a in err]

    def eval(self,pack,lo,hi,order):
        data,err=pack;m=3 if order==1 else 9
        value=np.zeros((m,2))
        for s,(low,high,w,pos,q) in enumerate(data):
            scal=self.factors(s,pos,lo,hi,order)
            z=evaluate(self.table,self.kinds[s],self.weights[s],low,high,w,q,scal,np.array(PAIRS))
            value[:,0]=np.nextafter(value[:,0]+z[:,0],-np.inf)
            value[:,1]=np.nextafter(value[:,1]+z[:,1],np.inf)
        for i in range(m):
            value[i,0]=np.nextafter(value[i,0]-err[int(i>=3)],-np.inf)
            value[i,1]=np.nextafter(value[i,1]+err[int(i>=3)],np.inf)
        return value


@njit(cache=True)
def center_bounds(a,b,sc,scale):
    q=np.zeros(len(a))
    for i in range(len(q)):
        val=0.
        for j in range(a.shape[1]):
            l,h=mul(a[i,j],b[i,j],sc[j,0],sc[j,1])
            val=down(val+l)
        q[i]=down(val*scale)
    return q


@njit(cache=True)
def evaluate(table,kinds,weights,a,b,wt,qfloor,scal,pairs):
    n=scal.shape[1];result=np.zeros((n-1,2))
    for i in range(len(a)):
        q=np.zeros((n,2))
        for j in range(a.shape[1]):
            if b[i,j]==0.:continue
            for k in range(n):
                v,w=mul(a[i,j],b[i,j],scal[j,k,0],scal[j,k,1])
                q[k,0]=down(q[k,0]+v);q[k,1]=up(q[k,1]+w)
        q[0,0]=max(q[0,0],qfloor[i])
        assert q[0,0]<=q[0,1]
        f=np.zeros((2,2))
        for j,t in enumerate(kinds):
            if t<0:break
            for d in range(1 if n==4 else 2):
                l,h=mul(weights[j,0],weights[j,1],phi(table,t,d+1,q[0,1],False),phi(table,t,d+1,q[0,0],True))
                f[d,0]=down(f[d,0]+l);f[d,1]=up(f[d,1]+h)
        for k in range(1,n):
            l,h=mul(-f[0,1],-f[0,0],q[k,0],q[k,1])
            if k>=4:
                v,w=pairs[k-4];v+=1;w+=1
                c,d=mul(q[v,0],q[v,1],q[w,0],q[w,1])
                if v==w:c=max(0.,c)
                u,z=mul(c,d,f[1,0],f[1,1]);l=down(l+u);h=up(h+z)
            result[k-1,0]=down(result[k-1,0]+down(wt[i]*l))
            result[k-1,1]=up(result[k-1,1]+up(wt[i]*h))
    return result
