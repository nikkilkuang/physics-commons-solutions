"""Numerical second-moment lower-bound pilot for the physical coefficient in perfect charts."""
from functools import lru_cache
from itertools import combinations
from math import pi
import argparse
import json

import numpy as np
from scipy import special
from scipy.linalg import null_space
from scipy.optimize import minimize_scalar

from ambient import am
from box_charges import enumerate_box
from certify import lattices
from ewald import compound, X4, X5, Z5, CONST1, CONST2
from flat_support import DATA
from flint import arb
from optimize import FRAME


def exterior(b):
    ij=np.array(list(combinations(range(b.shape[0]),2)));kl=np.array(list(combinations(range(b.shape[1]),2)))
    i,j=ij.T;k,l=kl.T
    return b[np.ix_(i,k)]*b[np.ix_(j,l)]-b[np.ix_(i,l)]*b[np.ix_(j,k)]


def upper(a):
    il,ir=np.triu_indices(a.shape[-1])
    return a[...,il,ir]*np.where(il==ir,1.,np.sqrt(2.))


@lru_cache(None)
def bases(center):
    is_d=center.startswith('D') or center=='Z5'
    coord=np.eye(5) if is_d else null_space(np.ones((1,6)))
    if is_d:
        f=FRAME.copy();n1=4
    else:
        n1=5;P=coord@coord.T
        d=np.array([coord.T@(P@np.diag(t)@P)@coord for t in null_space(np.ones((1,6))).T])
        a=np.einsum('sij,tij->st',FRAME,d);q,r=np.linalg.qr(a,mode='complete')
        f=np.einsum('st,sij->tij',q,FRAME)
    F1=upper(f).T
    L=np.array([(compound(np.eye(5)+v)-compound(np.eye(5)-v))/2 for v in f])
    F2=upper(L).T/np.sqrt(3.)
    p2=upper(np.eye(10))/np.sqrt(10)
    alt=[]
    for a,b,c,d in combinations(range(5),4):
        pairs=list(combinations(range(5),2));z=np.zeros((10,10))
        for s,t,w in [((a,b),(c,d),1),((a,c),(b,d),-1),((a,d),(b,c),1)]:
            i=pairs.index(s);j=pairs.index(t);z[i,j]=z[j,i]=w
        alt.append(upper(z)/np.sqrt(6.))
    Z=null_space(np.vstack([F2.T,p2,*alt]))
    assert Z.shape==(55,35)
    return coord,n1,F1,F2,Z


@lru_cache(None)
def shell_info(name,vc=12,rc=5.5):
    source=lattices()[name];g=source.T*source;sc=1/arb(int(g.det())).root(5)
    u,charges=enumerate_box(am(g)*sc,vc+.1,rc+.1)
    b=np.array(source,int)@u
    coord,n1,F1,F2,Z=bases(name)
    out=[]
    for k,(rows,weights) in enumerate(charges):
        phys=rows@(b if k==0 else exterior(b)).T
        n=(phys*phys).sum(axis=1)
        take=n*float(sc)**(1+k) <= (vc if k==0 else rc**2)
        n=n[take];v=phys[take]@(coord if k==0 else exterior(coord));w=weights[take]
        norm=n*float(sc)**(1+k)
        F=F1 if k==0 else np.concatenate([F2,Z],axis=1)
        Y=upper(v[:,:,None]*v[:,None,:])@F/n[:,None]
        records=[]
        for tag in np.unique(n):
            ids=n==tag;t=Y[ids];wt=w[ids]
            records.append((norm[ids][0],int(wt.sum()),(t.T*wt)@t))
        out.append((np.array([a for a,b,c in records]),np.array([b for a,b,c in records]),np.array([c for a,b,c in records])))
    return out


def kernel(x,s,obj):
    v=Z5/X5 if obj=='Wilson' else 0.;p=Z5*pi/(15*X5*X4) if obj=='Wilson' else 1/(X5*X4)
    if s<2:
        z=pi*x;ex=np.exp(-z);j1=ex/z;j2=(ex+j1)/z
        j15=(ex+.5*np.sqrt(pi/z)*special.erfc(np.sqrt(z)))/z
        j25=(ex+1.5*j15)/z
        if s==0:return p*(j1-.25*j15)+v*j25,-pi*(p*(j2-.25*j25)+v*(ex+2.5*j25)/z)
        return p*(j15-.25*j1)+v*special.exp1(z),-pi*(p*(j25-.25*j2)+v*j1)
    a=np.sqrt(x);y=2*pi*a;ex=np.exp(-y)
    j=special.expn(2,y) if s==2 else ex/y*(1+3/y+6/y**2+6/y**3)
    return 2*p*j/a,-p*(ex if s==2 else ex+5*j)/a**3


def jet(s,ys,n1,ss,obj,adjust):
    val=ys if s<2 else np.array([ys[i]*ys[j] for i,j in combinations(range(5),2)])
    m=val.mean();mx=val.max();mn=val.min()
    if s<2:
        U=ys-m
        w=0.
    else:
        U=(ys*(ys.sum()-ys)-4*m)/3
        rem=val-m-np.array([U[i]+U[j] for i,j in combinations(range(5),2)])
        w=rem@rem;U=np.sqrt(3.)*U
    b,N,rec=ss
    # Collocation for a quadratic Hermite minorant with a double left node
    # and a simple right node at the largest possible squared norm.
    h=b*mx
    a=np.maximum(1.,b*(m-adjust*np.var(val)/(mx-m)))
    a=np.minimum(a,h-.00000002)
    f,df=kernel(a,s,obj);end=kernel(h,s,obj)[0]
    cv=(end-f-df*(h-a))/(h-a)**2
    assert min(cv)>-1e-12
    A=N@(f+df*(b*m-a)+cv*(b*m-a)**2)
    G=np.einsum('i,ijk->jk',cv*b*b,rec)
    return U,w,A,(G+G.T)/2


def specgap(G,w,n1,alphas):
    if w<1e-20 or G.shape[0]==14:
        return [(np.trace(G[:n1,:n1])/n1,np.trace(G[n1:14,n1:14])/(14-n1),0.)]
    R=G[:14,14:];d,Q=np.linalg.eigh(G[14:,14:]);R=R@Q
    diag=np.diag(G)[:14]
    a0=diag[:n1].mean();b0=diag[n1:].mean()
    c1=np.sum(R[:n1]**2,axis=0)/n1;c2=np.sum(R[n1:]**2,axis=0)/(14-n1)
    return [(a0-c1@(1/(d+a)),b0-c2@(1/(d+a)),a*w) for a in alphas if a+d[0]>1e-9]


DUAL={'D5':'D5dual','D5dual':'D5','A5':'A5dual','A5dual':'A5','A5plus2':'A5plus3','A5plus3':'A5plus2'}


def spectral(center,logs,obj,adjust=.25,short=False):
    _,n1,*_=bases(center);l=np.exp(logs);Us=[];cs=[];bounds=[]
    for s in range(4):
        name=DUAL[center] if s%2 else center
        U,w,A,G=jet(s,l if s%2==0 else 1/l,n1,shell_info(name)[s//2],obj,adjust)
        Us.append(U);cs.append(A)
        bounds.append(specgap(G,w,n1,np.r_[0.,np.geomspace(.0001,100,15)] if not short else np.array([.1,1,10.])))
    Us=np.array(Us)
    off=CONST2/(X5*X4) if obj=='E3' else Z5/X5*(CONST1+pi*CONST2/(15*X4))
    best=-np.inf;arg=None
    for rows in __import__('itertools').product(*bounds):
        a,b,c=np.array(rows).T
        B=Us.T@((a-b)[:,None]*Us)
        delta=np.minimum(0.,np.linalg.eigvalsh(B)).sum()
        z=np.einsum('i,ij,ij->',b,Us,Us)+delta-sum(c)
        if z>best:best=z;arg=rows
    return off+sum(cs)+best,off+sum(cs),best


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('center');p.add_argument('--random',type=int,default=0);p.add_argument('--adjust',type=float,default=.25);p.add_argument('--obj',default='Wilson');t=p.parse_args()
    rng=np.random.default_rng(3690)
    for r in (.05,.15,.25,.35,.5,.7,1.):
        directions=([np.r_[np.ones(k)*(5-k),-np.ones(5-k)*k] for k in range(1,5)] +
                    [rng.normal(size=5) for j in range(t.random)])
        directions=[v-v.mean() for v in directions]
        a=[spectral(t.center,r*v/np.linalg.norm(v),t.obj,t.adjust) for v in directions]
        val=np.array(a)
        print(r,np.round(val[:4,0],6),val[:,0].min(),val[:,0].max(),flush=True)
