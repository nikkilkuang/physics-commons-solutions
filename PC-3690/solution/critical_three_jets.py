"""Interval enclosures of both fixed-space jets using a common radial sum."""
from functools import lru_cache
from math import factorial

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from binary_fast import midrad,products
from critical_three_models import kernel_data,radial_index
from flat_derivatives import get_scales,interval
from kernel_table import FIRST,PARTS


@lru_cache(1)
def tables():
    T,kinds,W,d1=kernel_data()
    ds=np.zeros((4,2,2,len(T),8))
    ds[:,0]=d1
    step=np.repeat(2.**np.arange(FIRST,FIRST+len(T)//PARTS)/PARTS,PARTS)
    for s,ki in enumerate(kinds):
        for o in (0,1):
            out=ds[s,1,o]
            err=np.zeros(len(T));mass=np.zeros(len(T));slope=np.zeros(len(T))
            for h in range(5):
                lo=np.zeros(len(T));hi=np.zeros(len(T))
                for j,k in enumerate(ki):
                    a,b=W[o,s,j];c,d=T[:,k,h+2].T
                    terms=np.array([a*c,a*d,b*c,b*d])
                    lo=np.nextafter(lo+np.nextafter(terms.min(axis=0),-np.inf),-np.inf)
                    hi=np.nextafter(hi+np.nextafter(terms.max(axis=0),np.inf),np.inf)
                v=(lo+hi)/(2*factorial(h));out[:,h]=(-1)**h*v
                err+=((hi-lo)/factorial(h)+np.abs(v)*2.**-45+2.**-850)*step**h
                mass+=np.abs(v)*step**h
            for j,k in enumerate(ki):
                w=max(abs(W[o,s,j]));err+=w*T[:,k,7,1]*step**5/120
                slope+=w*T[:,k,3,1]
            out[:,6]=(err+mass*2.**-43)*(1+2.**-42)+2.**-800
            out[:,7]=slope*(1+2.**-44)+2.**-800
    return ds


@njit(cache=True)
def sum_jets(T,lo,hi,w):
    n=lo.shape[1]-1
    total=np.zeros((2,n));absval=np.zeros_like(total);error=np.zeros_like(total)
    qmid=np.empty(n+1);qrad=np.empty(n+1)
    for i in range(len(w)):
        for k in range(n+1):
            qmid[k]=(lo[i,k]+hi[i,k])*.5
            qrad[k]=max(qmid[k]-lo[i,k],hi[i,k]-qmid[k])*(1+2.**-47)+2.**-800
        it,origin=radial_index(qmid[0]);jt,_=radial_index(lo[i,0])
        assert jt>=0 and it<T.shape[2] and 0<lo[i,0]<=hi[i,0]
        dx=qmid[0]-origin
        for o in (0,1):
            f=np.zeros(2);er=np.zeros(2)
            for d in range(1 if n==3 else 2):
                v=T[d,o,it];z=v[5]
                for j in range(4,-1,-1):z=z*dx+v[j]
                f[d]=z;er[d]=(v[6]+T[d,o,jt,7]*qrad[0])*(1+2.**-44)+2.**-800
            for k in range(n):
                q=qmid[k+1];r=qrad[k+1]
                z=f[0]*q;loss=abs(f[0])*r+er[0]*(abs(q)+r);gross=abs(z)
                if k>=3:
                    j=(1,1,1,2,2,3)[k-3];h=(1,2,3,2,3,3)[k-3]
                    m=qmid[j]*qmid[h];rad=qrad[j]*(abs(qmid[h])+qrad[h])+abs(qmid[j])*qrad[h]
                    val=f[1]*m;z+=val;gross+=abs(val)
                    loss+=abs(f[1])*rad+er[1]*(abs(m)+rad)
                total[o,k]+=w[i]*z;absval[o,k]+=w[i]*gross;error[o,k]+=w[i]*loss
    eps=(len(w)+48)*2.**-48
    assert eps<.001
    ans=np.empty((2,n,2))
    for o in (0,1):
        for k in range(n):
            loss=(error[o,k]+eps*absval[o,k])*(1+eps)+2.**-800
            ans[o,k,0]=np.nextafter(total[o,k]-loss,-np.inf)
            ans[o,k,1]=np.nextafter(total[o,k]+loss,np.inf)
    return ans


class Fast:
    def __init__(self,sp):
        self.sp=sp
        self.cache=tables()

    def packet(self,l,h,vc,rc):
        data,errors=self.sp.packet(l,h,vc,rc)
        out=[]
        for s,row in enumerate(data):
            a,b,w=row[:3];m,e=midrad(a,b)
            if self.sp.mode=='binary':pos,floor=row[3:]
            else:
                sc=get_scales(self.sp.c,s,l,h)
                floor=np.zeros(len(w))
                for k in range(a.shape[1]):floor=np.nextafter(floor+np.nextafter(a[:,k]*sc[k,0],-np.inf),-np.inf)
                pos=None
            out.append((m,np.abs(m),e,w,pos,floor))
        return out,errors

    def factors(self,s,pos,lo,hi,order):
        if self.sp.mode=='binary':return self.sp.bs[0].factors(s,pos,lo,hi,order)
        g=self.sp.g
        es=get_scales(self.sp.c,s,lo,hi)
        nv=3+(6 if order==2 else 0)
        scal=np.zeros((len(es),nv+1,2))
        for j,((v,z),r) in enumerate(zip(es,g.f.slopes[s])):
            scal[j,0]=v,z
            co=list(r)+([r[i]*r[k] for i,k in g.pairs] if order==2 else [])
            for k,f in enumerate(co):
                if f:scal[j,k+1]=bounds(interval(v,z)*f.numerator/f.denominator)
        return scal

    def eval(self,packet,lo,hi,order):
        data,err=packet
        n=3 if order==1 else 9
        val=np.zeros((2,n,2))
        for s,(a,aa,ae,w,pos,floor) in enumerate(data):
            factors=self.factors(s,pos,lo,hi,order)
            l,h=products(a,aa,ae,factors)
            l[:,0]=np.maximum(l[:,0],floor)
            vv=sum_jets(self.cache[s],l,h,w)
            val[:,:,0]=np.nextafter(val[:,:,0]+vv[:,:,0],-np.inf)
            val[:,:,1]=np.nextafter(val[:,:,1]+vv[:,:,1],np.inf)
        rad=err[:,np.array([int(j>=3) for j in range(n)])]
        val[:,:,0]=np.nextafter(val[:,:,0]-rad,-np.inf)
        val[:,:,1]=np.nextafter(val[:,:,1]+rad,np.inf)
        return val
