"""Primitive-vector and plane heat constraints from the marked index-two neighbors."""
import argparse
from functools import lru_cache
from math import gcd
from time import perf_counter
import json

import numpy as np
from scipy.optimize import linprog
from flint import ctx

from flat_support import DATA
from polar_heat import Polar
from two_axis_heat import compatible,controls


@lru_cache(1)
def lifts():
    return np.array([sum(a for a in range(1,j+1) if j%a==0)/j for j in range(1,33)])


def factor(side,s,flag):
    p=1+s//2
    return 2.**((1 if side==s%2 else -1)*(.4-flag*(3-p)))


def primitive(m,s,x,rho,indices):
    p=1+s//2
    mats=np.zeros((len(x),m.S+1,len(indices)))
    values=np.zeros(len(x))
    for h in range(1,33):
        ratio=h**(3-p)
        if rho*(ratio-1)*x.min()>165:break
        t=rho*ratio*x
        A,f=m.radial(s,t)
        weight=np.exp(-rho*(ratio-1)*x)*(1 if p==1 else lifts()[h-1]/rho)
        mats+=A[:,:,indices]*weight[:,None,None]
        values+=f*weight
    return mats,values


def angles(m,s,x,nseg,unmarked):
    p=1+s//2;t=x/(np.pi*p)
    if s<2 and s!=m.o:
        ls=[]
        for k in range(int(np.sqrt(m.hi*t)+1.e-10)+1):
            l=k*k/(m.hi*t);h=min(1.,k*k/(m.lo*t))
            if l<=h+1.e-10:ls.append((min(l,h),h,k%2))
    elif s<2:
        ls=[]
        for l,h in m.angles(s,x):
            if l==1:continue
            ls.append((l,h,0))
            if t+1.e-12>=3*m.lo:
                bound=(t-3*m.lo)**2/(4*m.lo*t)
                if min(h,bound)>=l:ls.append((l,min(h,bound),1))
    elif s%2==m.o:
        area=m.areas[1-m.o]
        ls=[(1.,1.,1)]
        for flag in (0,1):
            upper=1-(1+flag)**2*area**2/(m.hi*t*t)
            if upper>=0:ls.append((0.,min(1.,upper),flag))
    else:
        ls=[(0.,0.,0)]
        for flag in (0,1):
            low=(2-flag)**2*m.other/(m.hi*t*t)
            if low<=1:ls.append((low,1.,flag))
    if unmarked:
        ls=[(0.,1.,tag) for tag in (0,1)]
    out=[]
    for a,b,tag in ls:
        z=np.linspace(a,b,1+max(1,int(np.ceil(nseg*(b-a)))))
        out.extend((l,h,tag) for l,h in zip(z,z[1:]))
    return out


class Model:
    def __init__(self,a):
        self.a=a;self.lo=[a.q,a.r];self.hi=np.array(self.lo)+a.width
        self.c=(a.pair/np.sqrt(np.prod(self.hi)),a.pair/np.sqrt(np.prod(self.lo)))
        self.axis=[Polar(a.obj,s,self.lo[s],self.hi[s],self.lo[1-s],a.degree,a.order,a.mix) for s in range(2)]
        self.neighbor=[Polar(a.obj,s,self.lo[s],self.hi[s],self.lo[1-s],a.neighbor_degree,a.neighbor_order,a.neighbor_mix) for s in range(2)]
        self.groups=[];self.rhs=[];self.bounds=[];self.n=0
        for nbr,axes in enumerate([self.axis,self.neighbor]):
            for side,m in enumerate(axes):
                m.areas=np.maximum(m.areas,151/128)
                ids=[]
                for j,k in enumerate(m.labels):
                    if nbr:
                        if not isinstance(k,tuple) or a.baseline:continue
                    elif side==1 and isinstance(k,tuple) and k[0]==0:continue
                    ids.append(j)
                    self.bounds.append((0,a.limit) if not nbr and j>=len(m.labels)-3 else (-a.limit,a.limit))
                    self.rhs.append(m.rhs_float[j])
                if ids:self.groups.append((self.n,self.n+len(ids),nbr,side,m,np.array(ids,int)))
                self.n+=len(ids)
        self.rhs=np.array(self.rhs)

    def tensors(self,s,xx):
        tab=[];kernel=None
        for a,b,nbr,side,m,ids in self.groups:
            vals={}
            for tag in ((0,1) if nbr else (0,)):
                rho=factor(side,s,tag) if nbr else 1.
                A,f=primitive(m,s,xx,rho,ids)
                vals[tag]=(rho,A)
                if not nbr:kernel=f
            tab.append(vals)
        return tab,kernel

    def block(self,s,x,j,tab,wins):
        d=self.a.order;L=[]
        for side,w in enumerate(wins):
            l,h,tag=w
            L.append(controls(l,h,d))
        nA,nB=len(L[0]),len(L[1])
        out=np.empty((nA,nB,self.n))
        scales=[v[wins[side][2] if nbr else 0][0] for v,(_,_,nbr,side,_,_) in zip(tab,self.groups)]
        alpha=min(scales)
        for i,(a,b,nbr,side,m,ids) in enumerate(self.groups):
            f,A=tab[i][wins[side][2] if nbr else 0]
            # Elevate any lower angular degree to the common control degree
            # by applying the same scale's control functional to its monomials.
            vals=L[side][:,:m.S+1]@A[j]*np.exp(-(f-alpha)*x)
            out[:,:,a:b]=vals[:,None,:] if side==0 else vals[None,:,:]
        return out.reshape(-1,self.n),alpha

    def rows(self,s,xx,unmarked):
        tab,kernel=self.tensors(s,xx)
        out=[];cost=[]
        for j,x in enumerate(xx):
            opts=[angles(m,s,x,self.a.sub,unmarked) for m in self.axis]
            for u in opts[0]:
                for v in opts[1]:
                    if not unmarked and not compatible(s,u,v,self.c):continue
                    M,scale=self.block(s,x,j,tab,(u,v))
                    B=(kernel[j]-self.a.margin/(1+x))*np.exp(-(1-scale)*x)
                    unit=np.maximum.reduce([np.abs(M).max(axis=1),np.full(len(M),abs(B)),np.full(len(M),1.e-24)])
                    out.append(M/unit[:,None]);cost.append(B/unit)
        return np.vstack(out),np.hstack(cost)

    def known(self,q,r):
        rhs=self.rhs.copy();c=float(self.axis[0].base.mid())
        mu=self.a.pair**2/(q*r)
        for s,t in enumerate((q,r)):
            x=np.pi*t
            tab,f=self.tensors(s,np.array([x]))
            u=(1.,1.,1);v=(mu,mu,self.a.pair)
            w=(u,v) if s==0 else (v,u)
            M,alpha=self.block(s,x,0,tab,w)
            assert M.shape[0]==1
            rhs-=M[0]*np.exp(-alpha*x)
            c+=f[0]*np.exp(-x)
        return rhs,c

    def fit(self):
        a=self.a;rows=[];rhs=[]
        for s in range(4):
            side=s%2;p=1+s//2;start=p*np.pi*(self.lo[side] if p==1 else self.axis[0].areas[side])
            br=[]
            if p==1:
                br.extend(np.pi*k*k/self.hi[1-side] for k in range(1,12))
                br.extend([3*np.pi*self.lo[side]])
            else:
                for k in (1,2):
                    br.append(2*np.pi*k*self.axis[0].areas[1-side]/np.sqrt(self.hi[side]))
                    br.append(2*np.pi*k*np.sqrt(self.lo[side]/self.hi[1-side]))
            xx=np.unique(np.r_[start,np.arange(start,30,a.step),np.arange(30,a.tail,1.2),a.tail,[v for v in br if start<=v<=a.tail]])
            for rr,uu in [(xx,False),(np.r_[a.tail+1,np.arange(a.tail+3,141,5.),np.geomspace(142,750,9)],True)]:
                M,b=self.rows(s,rr,uu);rows.append(M);rhs.append(b)
        A=np.vstack(rows);del rows;b=np.hstack(rhs)
        cons=[self.known(q,r) for q in np.unique(np.linspace(self.lo[0],self.hi[0],3)) for r in np.unique(np.linspace(self.lo[1],self.hi[1],3))]
        B=np.array([np.r_[-w,1.] for w,c in cons]);C=np.array([c for w,c in cons])
        active=set(range(0,len(b),max(1,len(b)//1700)));stride=max(120,len(b)//350)
        for it in range(70):
            ids=sorted(active);mat=np.vstack([np.column_stack([A[ids],np.zeros(len(ids))]),B])
            rr=np.r_[b[ids],C];bd=self.bounds+([(20,33)] if a.obj=='Wilson' else [(58,86)])
            for method,presolve in [('highs',True),('highs-ipm',False)]:
                sol=linprog(np.r_[np.zeros(self.n),-1.],A_ub=mat,b_ub=rr,bounds=bd,method=method,
                            options=dict(presolve=presolve,primal_feasibility_tolerance=1.e-8,dual_feasibility_tolerance=1.e-8))
                if sol.success:break
            if not sol.success:return dict(status=sol.message,iteration=it)
            dif=A@sol.x[:-1]-b
            if dif.max()<8.e-8:break
            n=len(active)
            for j in range(0,len(b),stride):
                i=j+int(dif[j:j+stride].argmax())
                if dif[i]>4.e-9:active.add(i)
            if len(active)==n:break
        return dict(status='sampled',iterations=it,rows=len(b),active=len(active),proposal=-sol.fun,maximum_scaled_residual=float(dif.max()),
                    groups=[[l,r,nb,s,ids.tolist()] for l,r,nb,s,m,ids in self.groups],weights=sol.x[:-1].tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj',choices=('Wilson','E3'));p.add_argument('q',type=float);p.add_argument('r',type=float);p.add_argument('pair',type=int,choices=(0,1))
    p.add_argument('--degree',type=int,default=8);p.add_argument('--order',type=int,default=3);p.add_argument('--mix',type=int,default=4)
    p.add_argument('--neighbor-degree',type=int,default=6);p.add_argument('--neighbor-order',type=int,default=2);p.add_argument('--neighbor-mix',type=int,default=3)
    p.add_argument('--width',type=float,default=0.);p.add_argument('--sub',type=int,default=2);p.add_argument('--tail',type=float,default=75.)
    p.add_argument('--step',type=float,default=.65);p.add_argument('--limit',type=float,default=100);p.add_argument('--margin',type=float,default=.003)
    p.add_argument('--baseline',action='store_true');a=p.parse_args();ctx.prec=128;st=perf_counter()
    m=Model(a);o=m.fit();o.update(arguments=vars(a),seconds=perf_counter()-st)
    out=DATA/'neighbor_heat';out.mkdir(exist_ok=True)
    name=f'{a.obj}_{a.q:g}_{a.r:g}_{a.width:g}_{a.pair}_{a.degree}_{a.neighbor_degree}_{int(a.baseline)}'
    (out/(name+'.json')).write_text(json.dumps(o)+'\n')
    print({k:v for k,v in o.items() if k not in ('groups','weights')},flush=True)
