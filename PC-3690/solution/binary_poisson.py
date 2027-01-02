"""Floating proposals from the unintegrated two-column Poisson identity in rank five."""
import argparse
import json
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit
from scipy.optimize import linprog

from spectral_bound import rel, CONST1, CONST2, X4, X5, Z5
from flat_support import DATA


@lru_cache(None)
def indices(N):
    pairs=[(a,b) for a in range(-N,N+1) for b in range(-N,N+1) if gcd(a,b)==1]
    mats=[(a,b,c,d) for a,b in pairs for c,d in pairs if abs(a*d-b*c)==1]
    return np.array(pairs,dtype=float),np.array(mats,dtype=float)


@njit(cache=True)
def normed_lag(x,n,dim):
    P=np.empty(n+1);P[0]=1
    if n>0:P[1]=1-2*x/dim
    for j in range(1,n):P[j+1]=((2*j+dim-2*x)*P[j]-j*P[j-1])/(j+dim)
    return P


@njit(cache=True)
def sum_vectors(v,px,pn,S,deg):
    out=np.zeros((len(v),deg+1))
    for j,(a,b) in enumerate(px):
        m=S[0]*a*a+2*S[1]*a*b+S[2]*b*b
        for i,x in enumerate(v):
            t=(m-1)*x
            if t<58:out[i]+=np.exp(-t)*normed_lag(m*x,deg,5.)
    return out


@njit(cache=True)
def sum_planes(v,sh,ht,rows,S,deg):
    out=np.zeros((len(v),deg+1))
    # A reduced physical binary Gram has entries (1/u, a/u, u+a^2/u) times its area.
    ra=np.empty(len(rows));rb=np.empty(len(rows));rc=np.empty(len(rows))
    for j,(a,b,c,d) in enumerate(rows):
        ra[j]=a*a*S[0]+2*a*b*S[1]+b*b*S[2]
        rb[j]=a*c*S[0]+(a*d+b*c)*S[1]+b*d*S[2]
        rc[j]=c*c*S[0]+2*c*d*S[1]+d*d*S[2]
    for i in range(len(v)):
        a=sh[i];u=ht[i];x=v[i]
        for j in range(len(rows)):
            m=.5*((ra[j]+2*a*rb[j]+a*a*rc[j])/u+u*rc[j])
            t=(m-1)*x
            if t<58:out[i]+=np.exp(-t)*normed_lag(m*x,deg,5.)
        out[i]*=x/(2*np.pi)
    return out


def metric(a,u):
    return np.array([1/u,a/u,u+a*a/u])


class Program:
    def __init__(self,name,degree,genus,shapes,qs,gap=.004,squares=True):
        self.name=name;self.n=degree;self.j=genus;self.shapes=shapes;self.qs=qs;self.gap=gap;self.sq=squares
        self.c0=CONST2/(X4*X5) if name=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
        rhs=rel((degree,degree),np.ones(1),0,name)[2]
        self.c=np.r_[rhs,np.tile((-1.)**np.arange(genus+1)-1,len(shapes)),[-(.24)**2]*2 if squares else []]
        self.bounds=[(None,None)]*(len(self.c)-(2 if squares else 0))+([(0.,None)]*2 if squares else [])
        self.pairs,self.mats=indices(4)
        self.lower=[np.pi*v for v in qs]+[2*np.pi*max(np.sqrt(3)*v/2,513/512) for v in qs]

    def shapes_grid(self,x,grid=5):
        uu=[];aa=[];xx=[]
        for v in x:
            cap=min(5.5,v/(2*np.pi*self.currentq))
            pairs=[]
            for a in np.unique(np.r_[np.linspace(0,.5,grid),[b for b,z in self.shapes]]):
                low=np.sqrt(1-a*a)
                if cap<low-1e-12:continue
                us=np.r_[np.geomspace(low,max(cap,low),grid+3),[u for b,u in self.shapes if low-1e-10<=u<=cap+1e-10]]
                pairs.extend([(a,u) for u in np.unique(us)])
            for a,u in pairs:xx.append(v);aa.append(a);uu.append(u)
        return np.array(xx),np.array(aa),np.array(uu)

    def columns(self,s,x,a=None,u=None):
        p=1+s//2
        arr,f,_=rel((self.n,self.n),x/(np.pi*p),s,self.name)
        parity=(-1.)**np.arange(self.j+1)
        cols=[arr];sq=None
        for al,ht in self.shapes:
            mat=metric(al,ht)
            B=(sum_vectors(x,self.pairs,0,mat,self.j) if p==1 else sum_planes(x,a,u,self.mats,mat,self.j))
            if al==0 and ht==1:sq=B[:,0]-(4*1.24 if p==1 else 0)
            cols.append(B if s%2==0 else -parity*B)
        if self.sq:
            z=np.zeros((len(x),2));z[:,s%2]=sq;cols.append(z)
        return np.column_stack(cols),f

    def meshes(self,grid=4,spacing=.45):
        rs=[]
        for s,l in enumerate(self.lower):
            x=np.unique(np.r_[np.arange(l,6*self.n+38,spacing),np.geomspace(6*self.n+38,640,32)])
            self.currentq=self.qs[s%2]
            rs.append((x,None,None) if s<2 else self.shapes_grid(x,grid))
        return rs

    def fit(self,grid=4,spacing=.45):
        at=perf_counter();mesh=self.meshes(grid,spacing)
        A=[];rhs=[]
        for s,(x,a,u) in enumerate(mesh):
            M,f=self.columns(s,x,a,u)
            scale=np.maximum(1.,np.max(abs(M),axis=1))
            A.append(M/scale[:,None]);rhs.append((f-self.gap/(1+x))/scale-2e-10)
        res=linprog(-self.c,A_ub=np.vstack(A),b_ub=np.concatenate(rhs),bounds=self.bounds,method='highs',
                    options={'primal_feasibility_tolerance':2.e-9,'dual_feasibility_tolerance':2.e-9})
        if not res.success:return dict(error=res.message)
        return dict(objective=self.name,degree=self.n,genus_degree=self.j,shapes=self.shapes,qs=self.qs,
                    squares=self.sq,proposal=self.c0-res.fun,coeff=res.x.tolist(),seconds=perf_counter()-at,
                    counts=[len(m[0]) for m in mesh])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective');p.add_argument('--degree',type=int,default=10);p.add_argument('--genus',type=int,default=4)
    p.add_argument('--floor',type=float,nargs=2,default=[75/64]*2);p.add_argument('--grid',type=int,default=4)
    p.add_argument('--spacing',type=float,default=.45);p.add_argument('--out',type=Path)
    a=p.parse_args();shapes=[(0,1.),(.5,np.sqrt(.75)),(.33,np.sqrt(1-.33**2))]
    rec=Program(a.objective,a.degree,a.genus,shapes,a.floor).fit(a.grid,a.spacing)
    if a.out:a.out.write_text(json.dumps(rec)+'\n')
    print({k:v for k,v in rec.items() if k!='coeff'},flush=True)
