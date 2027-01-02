"""Propose global spectral functionals against successive-minimum spectra and binary sublattices."""
import argparse
import json
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from math import comb, pi

import numpy as np
from scipy.optimize import linprog,minimize_scalar
from numba import njit

from flat_support import DATA
from spectral_bound import rel,rational_lag,CONST1,CONST2,Z5,X4,X5


def weighted(r,s,n,obj):
    a,f,_=rel((n,n),r,s,obj)
    w=np.exp(-(1+(s>=2))*pi*r)/(r if s>=2 else 1)
    return np.column_stack([w*f,-w[:,None]*a])


class Marks:
    def __init__(self,obj,n,D,K,low):
        start=int(np.floor(D*low));q=np.arange(start,int(np.ceil(8*D/(start/D)**4))+1,dtype=float)/D
        self.q=q;self.start=start;self.D=D
        N=len(q);L=2*(n+1)+1
        a,b=np.broadcast_arrays(q[:,None,None],q[None,:,None])
        t=(np.arange(K+1)/(2*K))*np.minimum(a,b)
        a,b,t=np.broadcast_arrays(a,b,t)
        self.plots=[]
        for s in (0,1):
            vec=sum(weighted(q*j*j,s,n,obj) for j in (1,2,3,4))
            pair=np.zeros((N,N,K+1,L))
            vol=np.sqrt(a*b-t*t)
            for j,wt in ((1,1),(2,3),(3,4),(4,7)):
                pair+=wt*weighted((j*vol).ravel(),s+2,n,obj).reshape(pair.shape)
            for i in (1,2,3):
                for j in (1,2,3):
                    base=i*i*a+j*j*b;shift=2*i*j*t
                    for y in (base+shift,base-shift):
                        pair+=weighted(y.ravel(),s,n,obj).reshape(pair.shape)
            self.plots.append((vec,pair))
        self.charges=list(combinations(range(5),2))

    def oracle(self,c):
        coeff=np.r_[1.,c];res=[];worst=[]
        for single,pairs in self.plots:
            values=pairs@coeff
            ang=np.argmin(values,axis=2)
            z,w=worst_spectrum(single@coeff,np.min(values,axis=2),self.start,self.D)
            worst.append((z,w,ang))
        a,b=worst[0][0],worst[1][0];energy=a[:,None]+b
        energy[self.q[:,None]*self.q>2.000001]=1e80
        i,j=np.unravel_index(energy.argmin(),energy.shape)
        for ix,(single,pairs),(_,w,ang) in zip((i,j),self.plots,worst):
            v=w[ix]
            row=single[v].sum(axis=0)
            for a,b in self.charges:
                l,h=v[a],v[b];row+=pairs[l,h,ang[l,h]]
            res.append(row)
        return energy[i,j],res[0]+res[1],(float(self.q[i]),float(self.q[j]))


@njit(cache=True)
def worst_spectrum(single,pair,start,D):
    n=len(single);z=np.full(n,1.e60);w=np.zeros((n,5),np.int64)
    for i in range(n):
        a=start+i
        if a**5>8*D**5:break
        for j in range(i,n):
            b=start+j
            if a*b**4>8*D**5:break
            c=single[i]+single[j]+pair[i,j]
            for k in range(j,n):
                v=start+k
                if a*b*v**3>8*D**5:break
                d=c+single[k]+pair[i,k]+pair[j,k]
                for l in range(k,n):
                    u=start+l
                    if a*b*v*u*u>8*D**5:break
                    e=d+single[l]+pair[i,l]+pair[j,l]+pair[k,l]
                    for m in range(l,n):
                        if a*b*v*u*(start+m)>8*D**5:break
                        f=e+single[m]+pair[i,m]+pair[j,m]+pair[k,m]+pair[l,m]
                        if f<z[i]:
                            z[i]=f
                            w[i,0]=i;w[i,1]=j;w[i,2]=k;w[i,3]=l;w[i,4]=m
    return z,w


def tail(n,T=128):
    I=2*(n+1)
    result=[]
    for s in range(4):
        pol=np.zeros((n+1,I))
        for j in range(n+1):
            q=rational_lag(j,F(5,2) if s<2 else F(3))
            for k in range(1,len(q)):
                # Constraints apply to the radial multiplier, which is subtracted.
                a=sum(q[h]*comb(h,k)*T**(h-k) for h in range(k,len(q)))
                pol[k,j+int(s>=2)*(n+1)]=float(a)*(1 if s%2==0 else -(-1.)**j)
        for row in pol[1:]:
            norm=max(abs(row))
            if norm:result.append(row/norm)
    return np.array(result)


def solve(obj,n,D,K,low,tag):
    d=2*(n+1);m=Marks(obj,n,D,K,low)
    starts=np.floor(1024*np.pi*np.array([low,low,2*max(513/512,np.sqrt(3)*low/2),2*max(513/512,np.sqrt(3)*low/2)]))/1024
    hi=4*n+28
    points=[np.r_[np.arange(l,hi,.16),hi,np.geomspace(hi+1,2500,32)] for l in starts]
    base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+pi*CONST2/(15*X4))
    rhs=rel((n,n),np.ones(1),0,obj)[2]
    def sign(x,s):
        a,f,_=rel((n,n),x/(pi if s<2 else 2*pi),s,obj)
        sc=np.maximum(1.,np.max(abs(a),axis=1))
        return a/sc[:,None],(f-.022/(1+x))/sc-1.e-8
    t=tail(n);c=np.zeros(d);cuts=[];cut_rhs=[];bar=0.;initial=None
    for it in range(80):
        z,aff,arg=m.oracle(c)
        bound=base+rhs@c+z
        row=np.r_[-(rhs+aff[1:]),1.]
        if it and bar-bound<2e-6 and not bad:break
        cuts.append(row);cut_rhs.append(base+aff[0])
        rows=[sign(x,s) for s,x in enumerate(points)]
        A=np.vstack([r for r,v in rows]+[t]);b=np.r_[np.concatenate([v for r,v in rows]),-3e-9*np.ones(len(t))]
        Ab=np.vstack([np.column_stack([A,np.zeros(len(A))]),cuts])
        bb=np.r_[b,cut_rhs]
        ans=linprog(np.r_[np.zeros(d),-1],A_ub=Ab,b_ub=bb,
                    bounds=[(-1500.,1500.)]*d+[(None,None)],method='highs',
                    options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
        if not ans.success:raise ArithmeticError(ans.message)
        c=ans.x[:-1];bar=ans.x[-1];bad=0
        for s,l in enumerate(starts):
            xs=np.r_[np.arange(l,hi,.044),hi]
            a,h=sign(xs,s);g=h-a@c
            fresh=[]
            for j in np.flatnonzero((g[1:-1]<g[:-2])&(g[1:-1]<=g[2:])&(g[1:-1]<1e-3))+1:
                def evaluate(v):
                    aa,bb=sign(np.array([v]),s)
                    return float((bb-aa@c)[0])
                w=minimize_scalar(evaluate,bounds=(xs[j-1],xs[j+1]),method='bounded')
                if w.fun< -4e-10:fresh.append(w.x)
            points[s]=np.unique(np.r_[points[s],fresh]);bad+=len(fresh)
        if it%10==0:print(it,'relaxed',bar,'previous minimum',bound,'new signs',bad,flush=True)
    z,aff,arg=m.oracle(c);bound=base+rhs@c+z
    print('proposed',bound,arg,bar,max(abs(c)),flush=True)
    p=DATA/'successive'/f'functional_{obj}_{tag}.json'
    p.write_text(json.dumps(dict(objective=obj,degree=n,coefficients=c.tolist(),certified_starts=starts.tolist(),
                                 lower_systole=low,lp_bound=bar,grid_min=bound),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective',choices=['E3','Wilson'])
    p.add_argument('--degree',type=int,default=11);p.add_argument('--low',type=float,default=1.0625)
    p.add_argument('--grid',type=int,default=16);p.add_argument('--angle',type=int,default=12);p.add_argument('--tag',default='sec11')
    a=p.parse_args();solve(a.objective,a.degree,a.grid,a.angle,a.low,a.tag)
