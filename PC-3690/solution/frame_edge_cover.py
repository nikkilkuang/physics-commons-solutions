"""Projective simplex cover by convex paired-shape balls and shortest-length gates."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from time import perf_counter

import numpy as np
from numba import njit
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from five_frame_cover import domain
from frame_single_test import ALPHA,LOW,HIGH,references
from flat_support import DATA


@njit(cache=True)
def kernel(t, d0, eigs, co, rhs, kind, l0, l1):
    v=1.+t*(eigs-1.)
    g=d0*(v[0]*v[1]*v[2]*v[3]*v[4])**.2
    ell=(1.-t)*l0+t*l1
    if kind==1:
        return ell/g-rhs
    rho=0.
    for k in range(5):rho+=co[k]/v[k]
    if kind==2:
        return ell*rho-rhs
    return ell/g+g*rho-rhs


@njit(cache=True)
def edges(a,b,d0,eigs,co,limits,left,right,l0,l1):
    out=np.zeros(len(limits))
    for i in range(len(limits)):
        if left[i]==right[i]:continue
        inside=0. if left[i] else 1.
        outside=1.-inside
        for step in range(18):
            t=(inside+outside)/2
            v=kernel(t,d0,eigs,co[i],limits[i],(2 if i>57 else int(i==57)),l0[i],l1[i])
            if v< -1.e-8:inside=t
            else:outside=t
        out[i]=inside
    return out


class Region:
    def __init__(self,shape):
        self.P,self.I,r=references()
        Z=np.eye(5)
        roots=np.array([Z[i]+t*Z[j] for i,j in combinations(range(5),2) for t in (-1,1)])
        self.dual=roots[:,:,None]*roots[:,None,:]
        self.limits=np.r_[10+np.r_[np.full(41,shape),r[41:]],LOW,np.full(len(roots),ALPHA*LOW)]
        self.tr=np.concatenate([self.I,np.diag([ALPHA,0,0,0,0])[None],np.repeat((Z/5)[None],len(roots),axis=0)])
        self.values={}
        self.borders={}

    def value(self,A):
        key=A.tobytes()
        if key not in self.values:
            if A[0,0]==0:
                inside=np.zeros(len(self.limits),bool);inside[57]=True
                self.values[key]=(A,0.,None,self.tr.reshape(-1,25)@A.ravel(),inside)
                return self.values[key]
            d=np.linalg.det(A)**.2
            inv=np.linalg.inv(A)
            ls=self.tr.reshape(-1,25)@A.ravel()
            vs=np.r_[ls[:57]/d+d*(self.P.reshape(-1,25)@inv.ravel()),ls[57]/d,ls[58:]*(self.dual.reshape(-1,25)@inv.ravel())]
            self.values[key]=(A,d,inv,ls,vs<self.limits-1.e-7)
        return self.values[key]

    def boundary(self,A,B):
        k,l=A.tobytes(),B.tobytes()
        if k>l:return 1.-self.boundary(B,A)
        if (k,l) in self.borders:return self.borders[k,l]
        _,d,ia,L,g=self.value(A);_,_,ib,T,f=self.value(B)
        if ia is None or ib is None:
            u=self.singular_edge(A,B,g,f)
            self.borders[k,l]=u
            return u
        R=np.linalg.inv(np.linalg.cholesky(A))
        eigs,U=np.linalg.eigh(R@B@R.T);J=U.T@R
        co=np.r_[np.diagonal(J@self.P@J.T,axis1=1,axis2=2),[[0.]*5],np.diagonal(J@self.dual@J.T,axis1=1,axis2=2)]
        u=edges(A,B,d,eigs,co,self.limits,g,f,L,T)
        if len(self.borders)>90000:self.borders.clear()
        self.borders[k,l]=u
        return u

    def singular_edge(self,A,B,g,f):
        # Only the low-first-vector region claims the singular endpoint. Its
        # interior crossings all have positive definite matrices.
        if B[0,0]==0:
            return 1.-self.singular_edge(B,A,f,g)
        R=np.linalg.inv(np.linalg.cholesky(B));lamb,U=np.linalg.eigh(R@A@R.T);lamb[0]=0.
        _,d,_,L,_=self.value(B);T=self.tr.reshape(-1,25)@A.ravel();J=U.T@R
        co=np.r_[np.diagonal(J@self.P@J.T,axis1=1,axis2=2),[[0.]*5],np.diagonal(J@self.dual@J.T,axis1=1,axis2=2)]
        return 1.-edges(B,A,d,lamb,co,self.limits,f,g,L,T)


def solve(V,Reg,debug=False):
    n=len(V);flags=np.stack([Reg.value(v)[-1] for v in V]).T
    if flags.all(axis=1).any():return True,None,1.
    kept=flags.any(axis=1);flags=flags[kept]
    K=len(flags);a=[];bc=[];ri=[];ci=[];data=[]
    def row(pairs,b):
        k=len(bc)
        for j,t in pairs:
            if t:
                ri.append(k);ci.append(j);data.append(t)
        bc.append(b)
    for i,j in combinations(range(n),2):
        mixed=flags[:,i]^flags[:,j]
        if not any(mixed):continue
        params=Reg.boundary(V[i],V[j])[kept]
        for z in np.flatnonzero(mixed):
            t=params[z];row([(z*n+i,1-t),(z*n+j,t)],0.)
    # Globally linear exclusions for an overly long first vector. The tangent
    # to det^(1/5) at any U bounds that root from above in all directions.
    dat=np.stack([v.ravel() for v in V]);VT=np.r_[V,V.mean(axis=0)[None]]
    upper=[]
    for U in VT:
        if U[0,0]==0:continue
        T=np.linalg.det(U)**.2*np.linalg.inv(U)*(-HIGH/5);T[0,0]+=ALPHA
        e=dat@T.ravel()
        if e.max()>1.e-7:upper.append(e/np.abs(e).max())
    sizes=K*n+len(upper)
    for i in range(n):
        row([(k*n+i,-1.) for k in range(K)]+[(K*n+j,-e[i]) for j,e in enumerate(upper)]+[(sizes,1.)],0.)
    A=coo_matrix((data,(ri,ci)),shape=(len(bc),sizes+1)).tocsr()
    bounds=[(0.,1.) if good else (-100.,0.) for good in flags.flat]+[(0.,1.)]*len(upper)+[(None,None)]
    f=np.zeros(sizes+1);f[-1]=-1.
    z=linprog(f,A_ub=A,b_ub=bc,bounds=bounds,method='highs')
    assert z.success,z.message
    if debug:print('feasible margin',z.x[-1],len(bc),K,flush=True)
    if z.x[-1]>1.e-7:return True,None,z.x[-1]
    w=np.maximum(0.,-z.ineqlin.marginals[-n:]);w/=w.sum()
    return False,w,0.


def run(i,p,cap,shape):
    start=perf_counter();base=full_domain(i) if p==-2 else domain(i,p);reg=Region(shape)
    todo=[(base,0)];n=0;closed=0;depth=0;first=None;small=10
    while todo and n<cap:
        V,h=todo.pop();n+=1;depth=max(depth,h)
        ok,w,sl=solve(V,reg)
        if ok:
            closed+=1;small=min(small,sl);continue
        if first is None:first=w.tolist()
        # Degree-two diameter, weighted by the adverse convex combination.
        regv=V+np.array([np.diag([.09,0,0,0,0]) if q[0,0]==0 else np.zeros((5,5)) for q in V]);X=np.array([M/np.linalg.det(M)**.2 for M in regv]);Y=np.linalg.inv(X)
        T=X.reshape(len(V),25)@Y.reshape(len(V),25).T;D=(T+T.T-10)*(.03+np.sqrt(w[:,None]*w[None,:]))
        a,b=np.unravel_index(D.argmax(),D.shape);assert a!=b
        W=(V[a]+V[b])/2
        for k in (a,b):
            Z=V.copy();Z[k]=W;todo.append((Z,h+1))
    return dict(index=i,prism=p,shape=shape,nodes=n,closed=closed,pending=len(todo),depth=depth,
                worst_margin=small,first_relaxation=first,elapsed=perf_counter()-start)


def full_domain(i):
    face=domain(i,-1)
    extra=[]
    for j in (2,3,4,1):
        d=np.eye(5);d[range(j),range(j)]=1-1/j;extra.append(d)
    return np.concatenate([face,extra])


if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('--index',nargs='+',type=int,default=[233]);q.add_argument('--prism',nargs='+',type=int,default=[6])
    q.add_argument('--cap',type=int,default=51);q.add_argument('--shape',type=float,default=.76);a=q.parse_args()
    d=DATA/'frame_edge_pilots';d.mkdir(exist_ok=True)
    for i in a.index:
        for p in a.prism:
            z=run(i,p,a.cap,a.shape);print(z,flush=True)
            (d/f'{i}_{p}_{a.cap}_{a.shape:g}_dual.json').write_text(json.dumps(z)+'\n')
