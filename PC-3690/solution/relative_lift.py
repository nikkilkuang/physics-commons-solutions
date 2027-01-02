"""Feasibility pilots for the two physical perfect charts with exact inverse products."""
import argparse
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from flat_support import DATA, REF
from relative_lp import Pair, minimal, column_set, physical_support
from relative_charts import actions


def flats(ray):
    ids=set()
    for j in range(1,5):
        for seq in combinations(range(len(ray)),j):
            _,s,V=np.linalg.svd(ray[list(seq)],full_matrices=True)
            if s[-1]<1.e-7:
                continue
            mask=tuple(np.flatnonzero(np.linalg.norm(ray@V[j:].T,axis=1)<1.e-8))
            if mask not in ids:
                ids.add(mask)
    return sorted((tuple(map(int,S)),int(np.linalg.matrix_rank(ray[list(S)]))) for S in ids)


class ProductLift:
    def __init__(self,pair,matroid=True,mixed=True):
        self.p=pair;self.n=n=pair.n;self.m=m=pair.m
        self.length=n+m+n*m
        # Extract representatives of the unoriented pure rank-one rays.
        def reps(t):
            k=np.argmax(np.diagonal(t,axis1=1,axis2=2),axis=1)
            return np.array([M[i]/np.sqrt(M[i,i]) for M,i in zip(t,k)])
        self.u=u=reps(pair.aa);self.v=v=reps(pair.ss)
        dot=u@v.T
        self.dot=dot
        prod=np.einsum('ij,ia,jb->abij',dot,u,v).reshape(25,n*m)
        self.E=sparse.hstack([sparse.csr_matrix((25,n+m)),sparse.csr_matrix(prod)],format='csr')
        self.e=np.eye(5).ravel()
        self.A=[];self.b=[]
        for a,b in zip(pair.A,pair.b):
            self.add(a[:n],a[n:],None,b)
        # Pure Schur products of nonnegative linear constraints with generators.
        L=[];R=[]
        for a,b in zip(pair.A,pair.b):
            aa,rr=a[:n],a[n:]
            if not rr.any():L.append((aa,b))
            if not aa.any():R.append((rr,b))
        self.L,self.R=L,R;self.mixed=mixed
        for a,b in L:
            for j in range(m):
                z=np.zeros((n,m));z[:,j]=a
                q=np.zeros(m);q[j]=-b
                self.add(None,q,z,0)
        for a,b in R:
            for i in range(n):
                z=np.zeros((n,m));z[i]=a
                q=np.zeros(n);q[i]=-b
                self.add(q,None,z,0)
        if matroid:
            g=dot**2
            for side,rr in [(0,u),(1,v)]:
                for subset,rank in flats(rr):
                    z=np.zeros((n,m))
                    if side:z[:,subset]=g[:,subset]
                    else:z[list(subset)]=g[list(subset)]
                    self.add(None,None,z,rank)
        self.base=sparse.vstack(self.A,format='csr');self.A=[]
        self.pairs=set()
        self.h=np.ones(self.length)
        self.h[:n+m]=0
        # A positive objective discourages large fictitious product mass.
        self.h[n+m:]*=.001

    def add(self,a,b,z,r):
        A=np.r_[np.zeros(self.n) if a is None else a,np.zeros(self.m) if b is None else b,
                np.zeros(self.n*self.m) if z is None else z.ravel()]
        self.A.append(sparse.csr_matrix(A));self.b.append(r)

    def add_pair(self,i,j):
        a,b=self.L[i];v,d=self.R[j]
        self.add(a*d,v*b,-np.outer(a,v),b*d)
        self.pairs.add((i,j))

    def mat_support(self,U,V,b):
        self.add(np.einsum('aij,ji->a',self.p.aa,U),np.einsum('aij,ji->a',self.p.ss,V),None,b)

    def run(self,obj,iterations,energy=True):
        p=self.p;n,m=self.n,self.m;low,high=p.q
        if self.mixed:
            LL=np.array([a for a,b in self.L]);RR=np.array([a for a,b in self.R])
            B=np.array([b for a,b in self.L]);D=np.array([b for a,b in self.R])
        hist=[]
        for it in range(iterations):
            M=sparse.vstack([self.base,*self.A],format='csr')
            opt=linprog(self.h,A_ub=M,b_ub=self.b,A_eq=self.E,b_eq=self.e,
                        bounds=[*p.bounds,*[(0,None)]*(n*m)],method='highs')
            if not opt.success:return dict(status=opt.status,reason=opt.message,it=it,rows=M.shape[0],history=hist[-4:])
            xx,yy=opt.x[:n],opt.x[n:n+m];z=opt.x[n+m:].reshape(n,m)
            A,S=p.decode(opt.x[:n+m])
            count=0
            if self.mixed:
                gap=B[:,None]*D[None,:]-(LL@xx)[:,None]*D[None,:]-B[:,None]*(RR@yy)[None,:]+(LL@z)@RR.T
                for j in np.argsort(gap.ravel())[:65]:
                    i,k=np.unravel_index(j,gap.shape)
                    if gap[i,k]>=-2.e-7:break
                    if (i,k) not in self.pairs:self.add_pair(i,k);count+=1
            if count:
                continue
            for du,G,dt in [(0,A,4/high**5),(1,S,low**5/4)]:
                if np.linalg.det(G)<dt*(1-2.e-6):
                    e,U=np.linalg.eigh(G);K=(U/np.maximum(e,1.e-5))@U.T
                    self.mat_support(-K if not du else K*0,-K if du else K*0,-5*(dt*np.linalg.det(K))**.2)
                    count+=1
            matrix=np.block([[A,np.eye(5)],[np.eye(5),S]])
            eig,V=np.linalg.eigh(matrix)
            for e,u in zip(eig,V.T):
                if e>=-1.e-6:break
                a,b=u[:5],u[5:]
                self.mat_support(-np.outer(a,a),-np.outer(b,b),2*a@b);count+=1
            value=[0.,0.]
            if energy and min(np.linalg.eigvalsh(A)[0],np.linalg.eigvalsh(S)[0])>.05:
                offset,AA,SS=physical_support(A,S,low,high)
                value=offset-np.trace(AA@A,axis1=1,axis2=2)-np.trace(SS@S,axis1=1,axis2=2)
                if value[obj]>REF[obj]+1.e-6:
                    self.mat_support(-AA[obj],-SS[obj],REF[obj]-offset[obj]);count+=1
            hist.append([it,*value,float(eig[0]),float(np.linalg.norm(A@S-np.eye(5))),float(z.sum())])
            if not count:
                return dict(status=0,it=it,history=hist[-4:],A=A.tolist(),S=S.tolist(),x=xx.tolist(),y=yy.tolist(),
                            Z=z.tolist(),rows=M.shape[0])
        return dict(status=-1,it=iterations,rows=M.shape[0],history=hist[-4:])


def test(file,chart,index,p0,q0,q1,obj,niter,energy):
    records=json.loads(file.read_text())['charts'];result=[]
    for name,rr in records.items():
        if chart and chart!=name:continue
        for i,r in enumerate(rr['rows']):
            if (index is not None and i!=index) or r['product_upper']<p0:continue
            tic=perf_counter();P=Pair(name,r,p0,2.,q0 or p0/1.414125,q1,True,True,True)
            model=ProductLift(P);z=model.run(obj,niter,energy)
            z.update(chart=name,index=i,product=p0,seconds=perf_counter()-tic)
            result.append(z)
            print(name,i,z['status'],z['it'],z.get('rows'),z.get('history',[])[-1:],z['seconds'],flush=True)
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('file',type=Path);ap.add_argument('--chart');ap.add_argument('--index',type=int)
    ap.add_argument('--product',type=float,default=1.94);ap.add_argument('--q0',type=float);ap.add_argument('--q1',type=float,default=1.414125)
    ap.add_argument('--obj',type=int,default=1);ap.add_argument('--iterations',type=int,default=75);ap.add_argument('--no-energy',action='store_true')
    ap.add_argument('--out',type=Path);a=ap.parse_args()
    v=test(a.file,a.chart,a.index,a.product,a.q0,a.q1,a.obj,a.iterations,not a.no_energy)
    if a.out:a.out.write_text(json.dumps(v)+'\n')
