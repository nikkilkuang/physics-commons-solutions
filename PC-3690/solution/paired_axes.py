"""Stationary comparison proposals marking one shortest vector in each dual lattice."""
import argparse
import json
from functools import lru_cache
from itertools import product
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.special import eval_gegenbauer
from axis_functional import radial
from section_functional import objective_second,traces
from spectral_bound import (rel,laguerres,CONST1,CONST2,X4,X5,Z5)


class Axes:
    def __init__(self,obj,qs,dot,heat,der,angular,projection,ng=5):
        self.obj=obj;self.q=np.array(qs);self.k=dot;self.n=heat;self.d=der;self.h=angular;self.proj=projection
        self.ng=ng;self.N=3
        self.ca=dot/np.sqrt(np.prod(qs));self.sa=np.sqrt(1-self.ca**2)
        self.areas=np.maximum(513/512,np.sqrt(3)*self.q/2)
        self.base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
        self.D=2*(self.d+1)+1
        self.harm=[(m,j) for m in range(2,self.h+1) for j in range(max(0,self.d+3-m)+1)]
        self.part=self.D+len(self.harm)+self.proj+1+3
        self.bounds=[(None,None)]*(2*(self.n+1))+([(None,None)]*(self.part-3)+[(0.,None)]*3)*2
        self.rhs=np.r_[rel((self.n,self.n),np.ones(1),0,obj)[2],
             np.hstack([np.r_[np.zeros(self.D+len(self.harm)),(np.sqrt(q)*(-1.)**np.arange(projection+1)-1)/2,np.zeros(3)] for q in self.q])]
        for s,q in enumerate(qs):
            x=np.pi*q*np.arange(1,self.N+1)**2
            own=np.ones(len(x));other=np.full(len(x),self.ca**2)
            m=[own,other] if s==0 else [other,own]
            A,f=self.features(s,x,m,[np.ones(len(x)) if self.k==0 and i!=s else np.zeros(len(x)) for i in range(2)])
            w=np.exp(-x)
            self.rhs-=w@A;self.base+=w@f

    def features(self,s,x,m,flag):
        p=1+s//2
        A,D,f,_=radial(x,s,self.obj,self.n,self.d)
        dd=objective_second(x,s,self.obj)
        hs=np.stack([laguerres(x,j,2.5+2*k)[:,-1]*np.exp(k*np.log(x))*((-1.)**(j+k) if s%2 else 1.) for k,j in self.harm],axis=1) if self.harm and p==1 else None
        out=[A]
        for o,angle in enumerate(m):
            own=s%2==o
            out.append(D*((1 if own else -1)*(angle-p/5)/p)[:,None])
            if self.harm:
                if p==1:
                    zs=np.column_stack([eval_gegenbauer(2*k,1.5,np.sqrt(np.maximum(0.,angle)))/eval_gegenbauer(2*k,1.5,1.) for k,j in self.harm])
                    # Fourier sign is applied to the dual measure; the order of
                    # the two measures remains H followed by G for either axis.
                    out.append(hs*zs*(1 if s==0 else -1))
                else:out.append(np.zeros((len(x),len(self.harm))))
            if self.proj>=0:
                q=self.q[o]
                if p==1 and not own:E=-np.sqrt(q)*(-1.)**np.arange(self.proj+1)*laguerres(x,self.proj,2)
                elif p==2 and own:
                    z=x*x/(4*np.pi*q)
                    E=(x/(2*np.pi)*np.exp(x-z))[:,None]*laguerres(z,self.proj,2)
                else:E=np.zeros((len(x),self.proj+1))
                out.append(flag[o][:,None]*E)
            t,u=traces(p,angle,angle**2)
            out.append(np.column_stack([dd*a/p**2+D[:,-1]*b/p for a,b in zip(t,u)]))
        return np.column_stack(out),f

    def atoms(self,s,xs):
        o=s%2;b=1-o;p=1+s//2;rows=[]
        q=self.q[o];r=self.q[b];ar=self.areas[o];br=self.areas[b]
        mesh=np.linspace(0,1,self.ng)
        for x in xs:
            t=x/(p*np.pi)
            if p==1:
                high=1. if t>=(self.N+1)**2*q else max(0.,min(1.,t/(4*q),1-ar*ar/(q*t)))
                for j in range(int(np.sqrt(r*t)+1.e-10)+1):
                    mb=min(1.,j*j/(r*t));c=self.ca;d=self.sa
                    low=max(0.,c*np.sqrt(mb)-d*np.sqrt(1-mb))**2
                    upper=min(high,(c*np.sqrt(mb)+d*np.sqrt(1-mb))**2)
                    if low<=upper+1.e-9:
                        for ma in np.unique(low+mesh*(upper-low)):rows.append((x,ma,mb,0,j==0))
            else:
                for contained in (False,True):
                    al=1. if contained else 0.
                    ah=1. if contained or t>=2*ar else max(0.,1-br**2/(q*t*t))
                    for mb0,mb1 in [(0.,0.),(r*0+q/(r*t*t),1.)]:
                        if mb0>mb1+1.e-10:continue
                        for mb in np.unique(np.clip(mb0+mesh*(mb1-mb0),0,1)):
                            low=max(al,max(0.,self.ca*np.sqrt(mb)-self.sa*np.sqrt(1-mb))**2)
                            high=min(ah,1-max(0.,self.ca*np.sqrt(1-mb)-self.sa*np.sqrt(mb))**2)
                            if low<=high+1e-9:
                                for ma in np.unique(low+mesh*(high-low)):rows.append((x,ma,mb,contained,0))
        z=np.array(rows)
        m=[z[:,1],z[:,2]] if o==0 else [z[:,2],z[:,1]]
        flags=[z[:,3],z[:,4]] if o==0 else [z[:,4],z[:,3]]
        return self.features(s,z[:,0],m,flags),z[:,0]

    def solve(self,goal=None):
        A=[];B=[]
        for s in range(4):
            p=1+s//2;low=np.pi*self.q[s] if p==1 else 2*np.pi*self.areas[s%2]
            xs=np.unique(np.r_[np.arange(low,4*self.n+30,.25),np.geomspace(4*self.n+30,400,20)])
            (a,f),x=self.atoms(s,xs)
            sc=np.maximum(1.,np.max(abs(a),axis=1))
            A.append(a/sc[:,None]);B.append((f-.006/(1+x))/sc-3e-9)
        M=np.vstack(A);rhs=np.concatenate(B);L=len(self.rhs)
        if goal is None:
            c=-self.rhs;bd=self.bounds
        else:
            I=sparse.eye(L,format='csr')
            M=sparse.vstack([M,-self.rhs[None,:]],format='csr')
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix(M.shape)]),sparse.hstack([I,-I]),sparse.hstack([-I,-I])],format='csr')
            rhs=np.r_[rhs,self.base-goal,np.zeros(2*L)]
            c=np.r_[np.zeros(L),np.ones(L)];bd=self.bounds+[(0,None)]*L
        res=linprog(c,A_ub=M,b_ub=rhs,bounds=bd,method='highs',options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
        if not res.success:return dict(error=res.message)
        co=res.x[:L]
        return dict(obj=self.obj,qs=self.q.tolist(),dot=self.k,heat=self.n,derivative=self.d,angular=self.h,projection=self.proj,
                    proposal=self.base+self.rhs@co,coeff=co.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('a',type=float);p.add_argument('b',type=float)
    p.add_argument('dot',type=int);p.add_argument('--heat',type=int,default=7);p.add_argument('--derivative',type=int,default=3)
    p.add_argument('--angular',type=int,default=4);p.add_argument('--projection',type=int,default=3);p.add_argument('--grid',type=int,default=5)
    p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();at=perf_counter();M=Axes(a.obj,[a.a,a.b],a.dot,a.heat,a.derivative,a.angular,a.projection,a.grid);r=M.solve(a.goal)
    r['seconds']=perf_counter()-at
    if a.out:a.out.write_text(json.dumps(r)+'\n')
    print({k:v for k,v in r.items() if k!='coeff'},flush=True)
