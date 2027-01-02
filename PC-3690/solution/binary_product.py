"""Quadratic vector moments represented by complete two-column shell sums."""
import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit
from scipy import sparse
from scipy.optimize import linprog

from binary_poisson import Program, normed_lag
from spectral_bound import laguerres
from flat_support import DATA


@njit(cache=True)
def pair_columns(x,aa,uu,mp,pairs,tags,deg,plane):
    P=np.zeros((len(x),len(tags)))
    for k,z in enumerate(x):
        if plane:
            a=aa[k];u=uu[k]
            for A,B,C,D in mp:
                i=((A+a*C)**2/u+u*C*C)*z*.5
                j=((B+a*D)**2/u+u*D*D)*z*.5
                c=i+j-z
                if c>57:continue
                v=normed_lag(i,deg,2.5);w=normed_lag(j,deg,2.5)
                fac=z/(2*np.pi)*np.exp(-c)
                for h,(l,r) in enumerate(tags):P[k,h]+=fac*v[l]*w[r]
        else:
            for A,B in pairs:
                c=(A*A+B*B-1)*z
                if c>57:continue
                v=normed_lag(A*A*z,deg,2.5);w=normed_lag(B*B*z,deg,2.5)
                fac=np.exp(-c)
                for h,(l,r) in enumerate(tags):P[k,h]+=fac*v[l]*w[r]
    return P


class Products(Program):
    def __init__(self,name,degree,genus,shapes,qs,order,intervals=None):
        super().__init__(name,degree,genus,shapes,qs,.004,False)
        self.order=order
        self.tags=np.array([(i,j) for i in range(order+1) for j in range(i,order+1) if i+j<=order])
        self.center=np.array([1.24,0.,.12,0.,1.,0.,1.,0.,1.])[:order+1]
        self.ranges=None if intervals is None else np.array(intervals,dtype=float)
        self.modes=[('eq',h,0,0,0) for h in range(len(self.tags))]
        for side in (0,1):
            for k,(i,j) in enumerate(self.tags):
                if i==j:self.modes.append(('square',k,side,self.center[i],self.center[i]))
                if self.ranges is None:continue
                for e in range(2):
                    for f in range(2):
                        if i==j and e>f:continue
                        b=self.ranges[i,e]*(-1)**(i*side);d=self.ranges[j,f]*(-1)**(j*side)
                        sign=(-1)**(e+f+(i+j)*side)
                        self.modes.append(('bounded+' if sign==1 else 'bounded-',k,side,b,d))
        rhs=list(self.c)
        for typ,k,side,b,d in self.modes:
            i,j=self.tags[k]
            rhs.append(((-1.)**(i+j)-1) if typ=='eq' else -(1-b)*(1-d)*(-1 if typ=='bounded-' else 1))
            self.bounds.append((None,None) if typ=='eq' else (0,None))
        self.c=np.asarray(rhs)

    def columns(self,s,x,a=None,u=None):
        M,f=super().columns(s,x,a,u);side=s%2
        P=pair_columns(x,a if a is not None else x,u if u is not None else x,
                       self.mats,self.pairs,self.tags,self.order,s>=2)
        U=2*laguerres(x,self.order,2.5) if s<2 else np.zeros((len(x),self.order+1))
        cols=[M]
        for typ,k,o,b,d in self.modes:
            i,j=self.tags[k]
            if typ=='eq':v=P[:,k]*(1 if not side else -(-1.)**(i+j))
            elif side!=o:v=np.zeros(len(x))
            else:v=(P[:,k]-b*U[:,j]-d*U[:,i])*(-1 if typ=='bounded-' else 1)
            cols.append(v)
        return np.column_stack(cols),f


def find(P,goal,more=None,grid=4,spacing=.27):
    mesh=P.meshes(grid,spacing)
    if more:
        for s,group in enumerate(more):
            if not group:continue
            g=np.array(group)
            mesh[s]=tuple(np.r_[a,g[:,j]] if a is not None else None for j,a in enumerate(mesh[s]))
    pieces=[];rhs=[]
    for s,args in enumerate(mesh):
        a,f=P.columns(s,*args)
        scale=np.maximum(1.,np.max(abs(a),axis=1))
        pieces.append(a/scale[:,None]);rhs.append((f-.014/(1+args[0]))/scale-8e-9)
    size=len(P.c)
    npad=0
    if goal is None:
        c=-P.c;bounds=P.bounds;A_ub=np.vstack(pieces);rhs=np.concatenate(rhs)
    else:
        pieces.append(-P.c[None,:]);rhs.append(np.array([P.c0-goal]))
        mat=sparse.csr_matrix(np.vstack(pieces))
        I=sparse.eye(size,format='csr')
        A_ub=sparse.vstack([sparse.hstack([mat,sparse.csr_matrix(mat.shape)]),sparse.hstack([I,-I]),sparse.hstack([-I,-I])],format='csr')
        c=np.r_[np.zeros(size),np.ones(size)];bounds=P.bounds+[(0,None)]*size;rhs=np.r_[np.concatenate(rhs),np.zeros(2*size)]
        npad=size
    res=linprog(c,A_ub=A_ub,b_ub=rhs,bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
    if not res.success:return dict(error=res.message)
    coeff=res.x[:size]
    return dict(objective=P.name,degree=P.n,genus_degree=P.j,shapes=P.shapes,qs=P.qs,squares=False,
                order=P.order,intervals=None if P.ranges is None else P.ranges.tolist(),coeff=coeff.tolist(),
                proposal=P.c0+P.c@coeff,l1=sum(abs(coeff)),rows=sum(len(m[0]) for m in mesh))


def setup(a,intervals):
    sh=[(0.,1.),(.5,np.sqrt(.75))] if not a.square_only else []
    return Products(a.objective,a.degree,a.genus,sh,a.floor,a.order,intervals)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective');p.add_argument('--degree',type=int,default=9)
    p.add_argument('--genus',type=int,default=3);p.add_argument('--order',type=int,default=4)
    p.add_argument('--floor',type=float,nargs=2,default=[75/64]*2);p.add_argument('--square-only',action='store_true')
    p.add_argument('--goal',type=float);p.add_argument('--grid',type=int,default=4);p.add_argument('--intervals',type=Path)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args();at=perf_counter()
    P=setup(a,json.loads(a.intervals.read_text()) if a.intervals else None)
    rec=find(P,a.goal,grid=a.grid);rec['seconds']=perf_counter()-at;a.out.write_text(json.dumps(rec)+'\n')
    print({k:v for k,v in rec.items() if k!='coeff'},flush=True)
