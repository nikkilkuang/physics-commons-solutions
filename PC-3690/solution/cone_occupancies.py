"""Symmetric moments of the sign and root rays used in the rank-five comparisons."""
from functools import lru_cache
from itertools import combinations,permutations,product
from math import comb, factorial
from pathlib import Path
import json

import numpy as np
from numba import njit
from flat_support import DATA
from frame_bernstein import DEG,OFF,UP,controls,indices

PFLAGS=DATA/'cone_occupancies'


def geometry(kind):
    signs=np.array([(1,*s) for s in product((1,-1),repeat=4)],int)
    perm=np.array(list(permutations(range(5))),int)
    if kind in ('equal','frame'):
        labels=signs
        matrices=np.array([np.eye(5,dtype=int)+np.outer(s,s) for s in labels])
        if kind=='frame':
            matrices=np.concatenate((matrices,[2*(np.eye(5,dtype=int)-np.outer(v,v)) for v in np.eye(5,dtype=int)]))
    elif kind=='D':
        labels=[]
        for i,j in combinations(range(5),2):
            for s in (1,-1):
                v=np.zeros(5,int);v[i]=1;v[j]=s;labels.append(v)
        labels=np.array(labels);matrices=np.array([5*np.outer(s,s) for s in labels])
    else:raise ValueError(kind)
    lookup={tuple(s):i for i,s in enumerate(labels)}
    acts=[]
    for p in perm:
        v=labels[:,p]
        for s in signs:
            u=v*s
            u*=u[np.arange(len(u)),np.argmax(u!=0,axis=1)][:,None]
            act=[lookup[tuple(x)] for x in u]
            if kind=='frame':act+=list(16+np.argsort(p))
            acts.append(act)
    acts=np.array(acts,np.uint8)
    assert len(np.unique(acts,axis=0))==1920
    chars=np.prod(signs[:,None,:]**(1-np.eye(5,dtype=int))[None,:,:],axis=2).T
    if kind=='frame':chars=np.column_stack((chars,np.zeros((5,5),int)))
    return matrices,2,acts,chars if kind!='D' else np.zeros((0,len(labels)),int)


@njit(cache=True)
def rank_id(seq,C):
    k=0
    for j in range(len(seq)):k+=C[seq[j]+j,j+1]
    return k


@njit(cache=True)
def unrank(k,n,d,C):
    seq=np.empty(d,np.uint8);i=n+d-2
    for j in range(d,0,-1):
        while C[i,j]>k:i-=1
        k-=C[i,j];seq[j-1]=i-j+1;i-=1
    return seq


@njit(cache=True)
def orbits(n,d,acts,C):
    N=C[n+d-1,d];classes=np.full(N,-1,np.int32);representatives=[];sizes=[]
    for r in range(N):
        if classes[r]>=0:continue
        seq=unrank(r,n,d,C)
        new=len(representatives);count=0
        for a in acts:
            image=np.sort(a[seq]);idx=rank_id(image,C)
            if classes[idx]<0:count+=1;classes[idx]=new
            else:assert classes[idx]==new
        representatives.append(seq);sizes.append(count)
    reps=np.empty((len(sizes),d),np.uint8)
    for j in range(len(sizes)):reps[j]=representatives[j]
    return classes,reps,np.array(sizes)


def choose_table(n,d):
    return np.array([[comb(i,j) if i>=j else 0 for j in range(d+1)] for i in range(n+d+1)],np.int64)


class Occupancy:
    def __init__(self,kind,degree):
        self.kind=kind;self.d=degree
        self.vertex,self.den,group,self.characters=geometry(kind)
        self.n=len(self.vertex);self.C=choose_table(self.n,degree)
        self.level=[]
        folder=PFLAGS/kind;folder.mkdir(parents=True,exist_ok=True)
        for k in range(degree+1):
            path=folder/f'level_{k}.npz';idsfile=folder/f'classes_{k}.npy'
            if not path.exists():
                if k:
                    ids,reps,sizes=orbits(self.n,k,group,self.C)
                else:ids,reps,sizes=np.zeros(1,np.int32),np.zeros((1,0),np.uint8),np.ones(1,np.int64)
                assert sizes.sum()==comb(self.n+k-1,k)
                np.save(idsfile,ids);np.savez(path,reps=reps,sizes=sizes)
            z=np.load(path)
            self.level.append((np.load(idsfile,mmap_mode='r'),z['reps'],z['sizes']))
        self.starts=np.cumsum([0]+[len(r) for i,r,n in self.level])
        self.variables=self.starts[-1]
        self.gamma={0:np.zeros((1,0),np.uint8)}
        self.control={0:np.ones((1,1))}
        for p in range(1,6):
            self.gamma[p]=indices(self.n,p)[-1].astype(np.uint8)
            path=folder/f'minors_{p}.npy'
            if not path.exists():
                a,b=controls(self.vertex,self.den,degree=p)
                ix=DEG[:a.shape[1]]==p
                np.save(path,a[:,ix]/b[ix])
            self.control[p]=np.load(path,mmap_mode='r')
        self.factorials=np.array([factorial(i) for i in range(degree+1)],np.int64)

    def conditional(self,k,index,p):
        return conditional(self.level[k][1][index],self.level[k][2][index],
                           self.gamma[p],self.control[p],self.level[k+p][0],
                           self.level[k+p][2],self.C,self.factorials,self.n)

    def distribution(self,mu,group):
        proj=np.zeros(self.variables)
        for k,(ids,reps,sizes) in enumerate(self.level):
            for j,seq in enumerate(reps):
                orbit=group[:,seq]
                prob=(mu[orbit].prod(axis=1)).mean()
                fac=factorial(k)
                for c in np.bincount(seq,minlength=self.n):fac//=factorial(c)
                proj[self.starts[k]+j]=sizes[j]*fac*prob
        return proj


@njit(cache=True)
def conditional(beta,bsize,gamma,features,classes,sizes,C,fac,n):
    k=len(beta);p=gamma.shape[1]
    count0=np.zeros(n,np.int64)
    for v in beta:count0[v]+=1
    result=np.zeros((len(sizes),features.shape[1]))
    touched=np.zeros(len(sizes),np.uint8)
    seq=np.empty(k+p,np.uint8);seq[:k]=beta
    for j in range(len(gamma)):
        seq[k:]=gamma[j]
        index=classes[rank_id(np.sort(seq),C)]
        coeff=1;i=0
        while i<p:
            u=gamma[j,i];end=i+1
            while end<p and gamma[j,end]==u:end+=1
            coeff*=C[count0[u]+end-i,end-i]
            i=end
        scale=(float(bsize)*coeff)/(float(sizes[index])*C[k+p,p])
        result[index]+=scale*features[j]
        touched[index]=1
    idx=np.nonzero(touched)[0]
    return idx,result[idx]


if __name__=='__main__':
    import argparse
    from time import perf_counter
    p=argparse.ArgumentParser();p.add_argument('--kind',default='equal');p.add_argument('--degree',type=int,default=8)
    a=p.parse_args();at=perf_counter();m=Occupancy(a.kind,a.degree)
    print(m.kind,m.d,[len(t[1]) for t in m.level],perf_counter()-at,flush=True)
    # Independent orbit-average test, including nonscalar matrix entries.
    _,_,group,ch=geometry(a.kind);rng=np.random.default_rng(369077)
    mu=rng.dirichlet(np.ones(m.n));dist=m.distribution(mu,group)
    mu_images=mu[group]
    M=(mu_images@m.vertex.reshape(m.n,25)).reshape(-1,5,5)/m.den
    maxerr=0.
    for k in (0,2,3):
        if k+5>m.d:continue
        index=len(m.level[k][1])//2;beta=m.level[k][1][index]
        w=mu_images[:,beta].prod(1);w=w/w.mean()
        for p in (1,2,3,4,5):
            ids,feat=m.conditional(k,index,p)
            lower=dist[m.starts[k]+index]
            calc=dist[m.starts[k+p]+ids]@feat/lower
            subsets=list(combinations(range(5),p))
            actual=np.stack([np.linalg.det(M[:,subsets[i]][:,:,subsets[j]]) for i,j in UP[p]],axis=1)
            maxerr=max(maxerr,float(np.max(abs(calc-w@actual/len(w)))))
    print('conditional weighted moment error',maxerr,flush=True)
    assert maxerr<1.e-12
