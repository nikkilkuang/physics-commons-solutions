"""Projective comparison on a five-coordinate index-two successive frame."""
import argparse
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
from time import perf_counter

import numpy as np
from numba import njit

from frame_edge_cover import full_domain
from frame_single_test import references,LOW,HIGH,ALPHA
from flat_support import DATA

D5_THRESHOLD=28.93
EXT_THRESHOLD=26.2656
FOLDER=DATA/'frame_projective'


@lru_cache(1)
def bank():
    p,q,_=references()
    P=p*5/p.trace(axis1=1,axis2=2)[:,None,None]
    R=np.linalg.inv(P)
    eye=np.eye(5)
    H=np.array([eye[i]+s*eye[j] for i,j in combinations(range(5),2) for s in [1,-1]])
    S=np.concatenate([P,H[:,:,None]*H[:,None,:]])
    U=np.concatenate([R,np.repeat((eye/5)[None],len(H),axis=0)])
    levels=np.r_[np.full(41,D5_THRESHOLD),np.full(16,EXT_THRESHOLD),np.full(len(H),LOW*ALPHA)]
    return np.ascontiguousarray(U.reshape(-1,25)),np.ascontiguousarray(S.reshape(-1,25)),levels


@njit(cache=True)
def metrics(V,U,S,level):
    nr=len(U);out=np.empty(nr+1);A=V.reshape(5,5)
    d=np.linalg.det(A)
    if d<1.e-14:
        # The only singular vertex is an explicitly diagonal matrix. Zero is a
        # safe lower bound on every reciprocal trace and on its determinant root.
        assert np.abs(A-np.diag(np.diag(A))).max()<1.e-12 and np.diag(A).min()==0
        g=0.;T=np.zeros(25);out[:nr]=-U@V
    else:
        g=d**.2;T=np.linalg.inv(A).ravel();out[:nr]=level/(S@T)-U@V
    out[-1]=LOW*g/ALPHA-A[0,0]
    return out,T,g


@njit(cache=True)
def game(rows,n,eps=1.e-10):
    # Matrix game. The inequalities (2+F)lambda <= 1 have a feasible zero start.
    # Row scaling preserves the existence of a positive convex cover.
    m=len(rows);tab=np.empty((m+1,n+1));base=np.arange(n,n+m);non=np.arange(n)
    for i in range(m):
        f=max(np.max(np.abs(rows[i])),1.e-15);tab[i,:n]=2.+rows[i]/f;tab[i,n]=1.
    tab[m,:n]=-1.;tab[m,n]=0.
    it=0
    while it<180:
        s=-1
        for j in range(n):
            if tab[m,j]<-eps and (s==-1 or tab[m,j]<tab[m,s]-eps or (abs(tab[m,j]-tab[m,s])<=eps and non[j]<non[s])):s=j
        if s<0:break
        r=-1;rat=1.e100
        for i in range(m):
            if tab[i,s]<=eps:continue
            t=tab[i,n]/tab[i,s]
            if t<rat-eps or (abs(t-rat)<=eps and (r<0 or base[i]<base[r])):r=i;rat=t
        if r<0:break
        inv=1./tab[r,s]
        for i in range(m+1):
            if i==r:continue
            u=tab[i,s]*inv
            if u!=0.:
                for j in range(n+1):
                    if j!=s:tab[i,j]-=tab[r,j]*u
            tab[i,s]=-u
        for j in range(n+1):
            if j!=s:tab[r,j]*=inv
        tab[r,s]=inv;base[r],non[s]=non[s],base[r];it+=1
    w=np.zeros(m);b=np.zeros(n)
    for j in range(n):
        if non[j]>=n:w[non[j]-n]=max(0.,tab[m,j])/max(np.max(np.abs(rows[non[j]-n])),1.e-15)
    for i in range(m):
        if base[i]<n:b[base[i]]=max(0.,tab[i,n])
    if w.sum()>0:w/=w.sum()
    if b.sum()>0:b/=b.sum()
    else:b[:]=1./n
    return w,b,it


@njit(cache=True)
def core(V,B,T,g):
    n=len(V);nr=B.shape[1];F=np.zeros((nr+n+1,n));F[:nr]=B.T
    F[-1]=5/(4+8/LOW**5)-V[:,0]
    for j in range(n):
        if g[j]>0:F[nr+j]=ALPHA*V[:,0]-HIGH*g[j]/5*(V@T[j])
    return F


@njit(cache=True)
def attempt(F):
    n=F.shape[1];ix=np.empty(len(F),np.int64);nn=0
    for k in range(len(F)):
        if F[k].min()>1.e-8:
            u=np.zeros(len(F));u[k]=1.;return True,u,np.zeros(n)
        if F[k].max()>1.e-8:
            ix[nn]=k;nn+=1
    if nn==0:return False,np.zeros(len(F)),np.ones(n)/n
    ids=ix[:nn];w,b,_=game(F[ids],n);full=np.zeros(len(F));full[ids]=w
    return np.min(w@F[ids])>1.e-8,full,b


@njit(cache=True)
def edge_rows(V,B,F,mid,U,S,level,depth):
    n=len(V);nr=B.shape[1];zs=metrics(mid,U,S,level)[0];F2=[];labels=[]
    ids=np.argsort(-zs)
    for k in ids[:8]:
        if zs[k]<-1.e-5:continue
        b=B[:,k];pos=np.flatnonzero(b>1.e-7);neg=np.flatnonzero(b<=1.e-7)
        if len(pos)==0 or len(neg)==0:continue
        ratios=np.zeros((len(pos),len(neg)))
        for pi,i in enumerate(pos):
            for pj,j in enumerate(neg):
                # The strictly positive endpoint if the inside direction has been chosen.
                l=0.;h=1.
                for it in range(depth):
                    m=(l+h)*.5;A=((1-m)*V[i]+m*V[j]).reshape(5,5)
                    if k==nr-1:score=LOW*np.linalg.det(A)**.2/ALPHA-A[0,0]
                    else:score=level[k]/(S[k]@np.linalg.inv(A).ravel())-(U[k]@A.ravel())
                    if score>1.e-7:l=m
                    else:h=m
                ratios[pi,pj]=l/max(1.e-15,1-l)
        # Fix the costs on outside vertices and choose the largest admitted gains.
        for kind in range(3):
            vals=np.full(n,-1.)
            if kind==1:vals[neg]=np.minimum(-1.e-5,b[neg])
            if kind==2:vals[neg]=-np.sqrt(np.maximum(1.e-8,-b[neg]))
            for i,kp in enumerate(pos):vals[kp]=np.min(-vals[neg]*ratios[i])
            if vals.max()>1.e-7:F2.append(vals);labels.append(k)
    return F2,labels


@njit(cache=True)
def current(V,U,S,level,edge):
    n=len(V);B=np.empty((n,len(level)+1));T=np.empty((n,25));g=np.empty(n)
    for i in range(n):B[i],T[i],g[i]=metrics(V[i],U,S,level)
    F=core(V,B,T,g)
    ok,w,b=attempt(F)
    if not ok and edge:
        more,lab=edge_rows(V,B,F,b@V,U,S,level,edge)
        if len(more):
            F2=np.empty((len(F)+len(more),n));F2[:len(F)]=F
            for i,v in enumerate(more):F2[len(F)+i]=v
            ok,w,b=attempt(F2)
    if ok:return -1,-1
    ai=0;aj=1;largest=-1.
    for i in range(n):
        for j in range(i):
            d=np.sum((V[i]-V[j])**2)
            score=d*(.018+np.sqrt(b[i]*b[j]));
            if score>largest:ai,aj=i,j;largest=score
    return ai,aj


@njit(cache=True)
def visit(V,U,S,level,cap,edge):
    n=len(V);stack=np.zeros((150,n,25));stack[0]=V;h=np.zeros(150,np.int64);nr=1;count=0;depth=0
    while nr and count<cap:
        nr-=1;A=stack[nr].copy();hh=h[nr];count+=1;depth=max(depth,hh)
        i,j=current(A,U,S,level,edge)
        if i<0:continue
        M=(A[i]+A[j])/2
        assert nr+2<len(stack)
        stack[nr]=A;stack[nr,i]=M;h[nr]=hh+1;nr+=1
        stack[nr]=A;stack[nr,j]=M;h[nr]=hh+1;nr+=1
    return count,nr,depth


def run(i,cap,edge):
    V=full_domain(i);V=5*V/V.trace(axis1=1,axis2=2)[:,None,None]
    V=np.ascontiguousarray(V.reshape(len(V),25));T=perf_counter()
    n,nr,d=visit(V,*bank(),cap,edge);z=dict(index=i,cap=cap,edge=edge,nodes=int(n),remaining=int(nr),depth=int(d),seconds=perf_counter()-T)
    print(z,flush=True);FOLDER.mkdir(exist_ok=True);(FOLDER/f'pilot_{i}_{cap}_{edge}.json').write_text(json.dumps(z)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('indices',type=int,nargs='+');p.add_argument('--cap',type=int,default=10001);p.add_argument('--edge',type=int,default=0)
    a=p.parse_args()
    for i in a.indices:run(i,a.cap,a.edge)
