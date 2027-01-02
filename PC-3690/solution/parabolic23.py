"""Fourier expansion in the six shears of a rank-five 2+3 parabolic."""
import argparse
from functools import lru_cache
from math import gcd,pi
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import fmpz_mat
from scipy import special

from ewald import lattice_vectors,xi,energy,X2,X4,X5,Z5,XI_FP
from flat_support import DATA

X3=float(xi(3))
Z4=pi**4/90
Z2=pi**2/6


def J(s,x):
    if s==0:
        return special.exp1(x)
    if s<0:
        return (x*J(s+1,x)-np.exp(-x))/s
    return special.gammaincc(s,x)*special.gamma(s)/x**s


def vector_series(G,s,hat=False,cut=14.):
    n=len(G);scale=np.linalg.det(G)**(1/n)
    K=G/scale
    val=-1/(2*s) + (-XI_FP if hat else 1/(2*s-n))
    for M,u in [(K,s),(np.linalg.inv(K),n/2-s)]:
        v=lattice_vectors(np.linalg.cholesky(M).T,np.sqrt(cut))
        q=np.einsum('vi,ij,vj->v',v,M,v)
        val+=J(u,pi*q).sum()
    if hat:
        assert abs(scale-1)<1.e-8
    return val/(float(xi(2*s))*scale**s)


def constant(B,C):
    D=np.linalg.det(B);t=D**(-1/6)
    A0=B/np.sqrt(D);B0=np.linalg.inv(C)*D**(1/3)
    one=t**7.5*vector_series(A0,2.5)+X3/X5*vector_series(B0,1.5,True)-np.log(t)/X5
    three=(t**10*vector_series(B0,2.5)+t**2.5*X3/X5*vector_series(A0,1.5)*vector_series(np.linalg.inv(B0),2.)
           -3*X2*np.log(t)/(X5*X4))
    return np.array([one,three,Z5*(one+pi*three/15)])


@lru_cache(maxsize=128)
def divisors(n):
    return tuple(i for i in range(1,n+1) if n%i==0)


@lru_cache(maxsize=1024)
def divisor_weight(content,index):
    right=index//content
    return sum(gcd(d,right//f)/(d*f)**2 for d in divisors(content) for f in divisors(right))


@lru_cache(maxsize=8192)
def nullplane(k):
    v=fmpz_mat([[int(i)] for i in k])
    h,u=v.hnf(transform=True)
    assert h[0,0]==1
    return np.array(u.tolist(),int)[1:,:]


def characteristic(x,y,points=24):
    # Equal to e^-x for y=0. Here both singular frequencies are positive.
    gauss,w=np.polynomial.legendre.leggauss(points)
    s=x+y
    hi=np.arccosh(1+44/s)
    u=hi[:,None]*(gauss[None]+1)/2
    t=np.cosh(u)
    f=t*special.kve(1,x[:,None]*t)*special.kve(1,y[:,None]*t)*np.exp(-s[:,None]*t)
    return x*y/pi*hi*(f@w)


def rank_one(rows,B,C,cut):
    if not len(rows):
        return np.empty((0,2,3),int),np.empty((0,3))
    D=np.linalg.det(B);Bi=np.linalg.inv(B);Ci=np.linalg.inv(C)
    a2={};out=[]
    for w in rows:
        cc=int(np.gcd.reduce(abs(w).ravel()))
        idx=int(np.flatnonzero(w.any(axis=1))[0])
        a=w[idx]//np.gcd.reduce(abs(w[idx]))
        if next(i for i in a if i)<0:a=-a
        pos=int(np.flatnonzero(a)[0])
        b=w[:,pos]//(a[pos]*cc)
        assert np.array_equal(cc*np.outer(b,a),w)
        key=tuple(map(int,a))
        if key not in a2:
            V=nullplane(key);a2[key]=vector_series(V@C@V.T,2.)
        u=b@Bi@b;v=a@Ci@a
        z=2*pi*cc*np.sqrt(u*v)
        scale=8*pi*pi/(3*Z5*np.sqrt(D))*np.exp(-z)*(1+1/z)
        fac=sum(r/(cc//r)**2 for r in divisors(cc))
        c1=scale*np.sqrt(u)/v*fac
        c3=scale*np.sqrt(v)/u*a2[key]*fac + (8*pi**3*Z2/(3*Z5*Z4))*np.exp(-z)*sum(1/i for i in divisors(cc))
        out.append([c1,c3,Z5*(c1+pi*c3/15)])
    return rows,np.array(out)


class Expansion:
    def __init__(self,B,C,cut=24.,quadrature=24):
        self.B=np.array(B,float);self.C=np.array(C,float)
        D=np.linalg.det(self.B);assert abs(np.linalg.det(self.C)/D-1)<1e-8
        self.const=constant(self.B,self.C)
        metric=np.kron(np.linalg.inv(self.B),np.linalg.inv(self.C))
        charge=lattice_vectors(np.linalg.cholesky(metric).T,cut/(2*pi))
        rows=charge.reshape(-1,2,3)
        cross=np.cross(rows[:,0],rows[:,1])
        p1=~cross.any(axis=1)
        f=np.einsum('vi,ij,vj->v',charge,metric,charge)
        products=np.sqrt(np.maximum(0,np.einsum('vi,ij,vj->v',cross,self.C,cross)))/D
        sums=np.sqrt(f+2*products)
        keep=~p1 & (sums<=cut/(2*pi)+1.e-12)
        w,vec=rank_one(rows[p1],self.B,self.C,cut)
        if np.count_nonzero(keep):
            rr=rows[keep]
            diffs=np.sqrt(np.maximum(0,f[keep]-2*products[keep]))
            x=pi*(sums[keep]+diffs);y=(2*pi)**2*products[keep]/x
            content=np.gcd.reduce(abs(rr.reshape(-1,6)),axis=1)
            index=np.gcd.reduce(abs(cross[keep]),axis=1)
            kappas=np.array([divisor_weight(int(c),int(i)) for c,i in zip(content,index)])
            coeff=np.empty(len(rr))
            for start in range(0,len(rr),4000):
                sl=slice(start,start+4000)
                coeff[sl]=8*pi**3/(3*Z5*Z4)*kappas[sl]*characteristic(x[sl],y[sl],quadrature)
            mat=np.column_stack([np.zeros(len(rr)),coeff,pi*Z5/15*coeff])
            self.freq=np.vstack([w,rr]).reshape(-1,6)
            self.coeff=np.vstack([vec,mat])
        else:
            self.freq=w.reshape(-1,6);self.coeff=vec
        self.n1=len(w);self.n2=int(np.count_nonzero(keep))
        self.length=np.r_[2*pi*np.sqrt(f[p1]),2*pi*sums[keep]]

    def value(self,X):
        return self.const+np.cos(2*pi*(np.asarray(X).reshape(-1,6)@self.freq.T))@self.coeff


def gram(B,C,X):
    n=np.eye(5);n[:2,2:]=X
    M=np.zeros((5,5));M[:2,:2]=B;M[2:,2:]=np.linalg.inv(C)
    return n.T@M@n


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cut',type=float,nargs='+',default=[18.,26.,34.])
    p.add_argument('--samples',type=int,default=5);p.add_argument('--quadrature',type=int,default=24)
    p.add_argument('--out',type=Path);a=p.parse_args()
    B=np.array([[1.35,.54],[.54,1.416]])
    C=np.array([[1.6,.31,-.4],[.31,1.45,.26],[-.4,.26,1.53]])
    C*=(np.linalg.det(B)/np.linalg.det(C))**(1/3)
    rng=np.random.default_rng(369023)
    X=rng.uniform(-.5,.5,(a.samples,2,3));X[0]=0.
    true=np.array([energy(gram(B,C,x),6.1,15.) for x in X])
    result=[]
    for cutoff in a.cut:
        tic=perf_counter();E=Expansion(B,C,cutoff,a.quadrature);elapsed=perf_counter()-tic
        T=perf_counter();val=E.value(X);ev=(perf_counter()-T)/len(X)
        row=dict(cut=cutoff,constant=E.const.tolist(),preparation=elapsed,
                 evaluation=ev,rank1=E.n1,rank2=E.n2,maxerr=np.abs(val-true).max(axis=0).tolist(),
                 first=val[0].tolist(),rank2mass=E.coeff[E.n1:,1].sum())
        result.append(row);print(row,flush=True)
    if a.out:
        a.out.write_text(json.dumps(dict(B=B.tolist(),C=C.tolist(),X=X.tolist(),ewald=true.tolist(),runs=result),indent=2)+'\n')
