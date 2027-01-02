"""Couple all vector lifts to the rank-two sublattices in their primitive axial plane."""
import argparse
import json
from functools import lru_cache
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from paired_axes import Axes
from binary_flag_functional import divsum


class Fibres(Axes):
    def __init__(self,obj,qs,dot,heat=8,der=3,angular=4,projection=3,ng=5):
        super().__init__(obj,qs,dot,heat,der,angular,projection,ng)
        self.vtail=40.;self.ptail=30.

    def pieces(self,s,x,own,other,fx,fy):
        order=[own,other] if not s%2 else [other,own]
        flags=[fx,fy] if not s%2 else [fy,fx]
        v,f=self.features(s,x,order,flags)
        return np.column_stack([v,f])

    def fibre_kernel(self,s,B,t,k):
        q=self.q[s];r=self.q[1-s];A=np.sqrt(q*B)
        ref=np.minimum(np.pi*B,2*np.pi*A)
        result=np.zeros((len(B),len(self.rhs)+1))
        for j in range(1,4):
            for i in range(-6,7):
                lift=i+j*t
                Q=j*j*B+q*lift**2
                v=i*self.k+j*k
                x=np.pi*Q
                use=x-ref<64
                if not use.any():continue
                v=v[use];Q=Q[use]
                M=self.pieces(s,x[use],q*lift[use]**2/Q,np.minimum(1.,v*v/(r*Q)),np.zeros(len(v)),v==0)
                result[use]+=M*np.exp(ref[use]-x[use])[:,None]
        other=np.minimum(1.,self.ca**2+(k-self.k*t)**2/(r*B))
        for j in range(1,5):
            n=divsum(j);x=j*2*np.pi*A
            M=self.pieces(2+s,x,np.ones(len(x)),other,np.full(len(x),1./n),np.zeros(len(x)))
            result+=M*(n*np.exp(ref-x)/(j*A))[:,None]
        return result

    def fibre_mesh(self,s,step,ng):
        q=self.q[s];r=self.q[1-s]
        out=[]
        for t in np.linspace(0,.5,ng):
            low=max(q*(1-t*t),self.areas[s]**2/q)
            cap=max(self.vtail/np.pi,(self.ptail/(2*np.pi))**2/q)
            for k in range(-int(np.ceil(np.sqrt(r*cap)))-1,int(np.ceil(np.sqrt(r*cap)))+2):
                bot=max(low,(k-self.k*t)**2/(r-self.k**2/q))
                if bot>cap:continue
                vals=np.r_[np.arange(bot,cap,step),cap]
                out.extend((v,t,k) for v in vals)
        return np.asarray(out).T

    def other_planes(self,s,step,ng):
        q=self.q[s];r=self.q[1-s]
        rows=[];mesh=np.linspace(0,1,ng)
        for A in np.r_[np.arange(self.areas[s],self.ptail/(2*np.pi),step/4),self.ptail/(2*np.pi)]:
            ah=1-self.areas[1-s]**2/(q*A*A)
            if ah<0:continue
            for mb in np.unique(np.r_[0.,q/(r*A*A)+mesh*(1-q/(r*A*A))]):
                if not 0<=mb<=1:continue
                low=max(0.,self.ca*np.sqrt(mb)-self.sa*np.sqrt(1-mb))**2
                high=min(ah,1-max(0.,self.ca*np.sqrt(1-mb)-self.sa*np.sqrt(mb))**2)
                if high<low:continue
                for ma in np.unique(low+mesh*(high-low)):rows.append((A,ma,mb))
        A,ma,mb=np.array(rows).T
        return self.remaining_kernel(s,A,ma,mb)

    def remaining_kernel(self,s,A,ma,mb):
        ref=2*np.pi*A;V=np.zeros((len(A),len(self.rhs)+1))
        for j in range(1,5):
            x=j*ref
            M=self.pieces(2+s,x,ma,mb,np.zeros(len(x)),np.zeros(len(x)))
            V+=M*(divsum(j)*np.exp(ref-x)/j)[:,None]
        return V

    def large(self,s):
        p=1+s//2;xs=np.r_[np.arange(self.vtail if p==1 else self.ptail,6*self.n+44,.5),np.geomspace(6*self.n+44,600,26)]
        # Separate positivity even with arbitrary projections and flags, beyond the last marked term.
        grid=np.linspace(0.,1.,5)
        x,ma,mb=np.meshgrid(xs,grid,grid,indexing='ij');x=x.ravel();ma=ma.ravel();mb=mb.ravel()
        Z=0.*x
        base=self.pieces(s,x,ma,mb,Z,Z)
        if self.proj<0:return base
        # A marked projected plane has ma=1 and an annihilator vector has mb=0.
        mark=self.pieces(s,x,ma,np.zeros(len(x)),Z,Z+1) if p==1 else self.pieces(s,x,Z+1,mb,Z+1,Z)
        return np.vstack([base,mark])

    def program(self,goal=None,step=.22,ng=5,lim=1500.):
        points=[self.fibre_mesh(s,step,ng) for s in (0,1)]
        mats=[self.fibre_kernel(s,*pt) for s,pt in enumerate(points)]
        mats.extend([self.other_planes(s,step,ng) for s in (0,1)])
        mats.extend([self.large(s) for s in range(4)])
        A=[];rhs=[]
        for i,V in enumerate(mats):
            M,f=V[:,:-1],V[:,-1];mag=np.maximum(1.,np.amax(abs(M),axis=1))
            A.append(M/mag[:,None]);rhs.append((f-(.0001 if i<4 else .00003))/mag-3e-9)
        M=np.vstack(A);b=np.hstack(rhs);n=len(self.rhs)
        bd=[(-lim if a is None else a,lim) for a,h in self.bounds]
        if goal is None:c=-self.rhs
        else:
            I=sparse.eye(n,format='csr');M=sparse.vstack([M,-self.rhs[None,:]],format='csr')
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix(M.shape)]),sparse.hstack([I,-I]),sparse.hstack([-I,-I])],format='csr')
            b=np.r_[b,self.base-goal,np.zeros(2*n)];c=np.r_[np.zeros(n),np.ones(n)];bd+=([(0,None)]*n)
        ans=linprog(c,A_ub=M,b_ub=b,bounds=bd,method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
        if not ans.success:return dict(error=ans.message)
        v=ans.x[:n]
        return dict(obj=self.obj,qs=self.q.tolist(),dot=self.k,heat=self.n,derivative=self.d,angular=self.h,projection=self.proj,
                    proposal=self.base+self.rhs@v,coeff=v.tolist(),l1=sum(abs(v)),sizes=[len(Z) for Z in mats])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('a',type=float);p.add_argument('b',type=float);p.add_argument('dot',type=int)
    p.add_argument('--heat',type=int,default=8);p.add_argument('--derivative',type=int,default=3);p.add_argument('--angular',type=int,default=4)
    p.add_argument('--projection',type=int,default=3);p.add_argument('--grid',type=int,default=5);p.add_argument('--step',type=float,default=.22)
    p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();at=perf_counter();M=Fibres(a.obj,[a.a,a.b],a.dot,a.heat,a.derivative,a.angular,a.projection,a.grid)
    r=M.program(a.goal,a.step,a.grid)
    r['seconds']=perf_counter()-at
    if a.out:a.out.write_text(json.dumps(r)+'\n')
    print({k:v for k,v in r.items() if k!='coeff'},flush=True)
