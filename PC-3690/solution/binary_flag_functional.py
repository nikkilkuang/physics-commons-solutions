"""Value and variational proposals using a primitive primal plane and its rank-three annihilator."""
import argparse
import json
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.optimize import linprog
from local_minimum_bound import Proposal
from axis_functional import radial
from section_functional import objective_second,traces
from spectral_bound import laguerres

TARGET={'E3':68.831070127,'Wilson':26.231529092}


def divsum(n):
    return sum(j for j in range(1,n+1) if n%j==0)


class Flag:
    def __init__(self,obj,o,l,h,opp=None,n=9,d=3,k=-1,ambient=False,box=(0.,1.,0.,.5)):
        self.p=Proposal(obj,o,l,h,n,d,k,opp,comparison=None if ambient else TARGET[obj])
        self.ambient=ambient;self.box=box;self.base=0. if ambient else TARGET[obj]
        self.A0=self.p.bl;self.c0=self.p.opp
        self.n=self.p.size

    def specific(self,q,sector,rad,m):
        p=self.p
        s=p.slots[sector];rank=1+(s>=2)
        rad=np.asarray(rad);x=np.pi*rank*rad;m=np.broadcast_to(m,rad.shape)
        A,D,f,_=radial(x,s,p.obj,p.n,p.d);dd=objective_second(x,s,p.obj)
        pe=np.zeros((len(x),p.k+1))
        if p.k>=0:
            if sector==1:pe=-np.sqrt(q)*(-1.)**np.arange(p.k+1)*laguerres(x,p.k,2)
            elif sector==4:
                z=np.pi*rad**2/q
                pe=(rad*np.exp(x-z))[:,None]*laguerres(z,p.k,2)
        T,U=traces(rank,m,m*m)
        H=np.column_stack([dd*t/rank**2+D[:,-1]*u/rank for t,u in zip(T,U)])
        mat=np.column_stack([A,D*((1 if s%2==p.o else -1)*(m-rank/5)/rank)[:,None],pe,H])
        w=np.exp(-x)/rad**(rank-1)
        return np.column_stack([w*f if not self.ambient else np.zeros(len(w)),-w[:,None]*mat])

    def known(self,q,b,x):
        p=self.p
        val=np.r_[p.constant_offset(q),p.constant(q)]
        # All these directions have a nonzero second coefficient; this list is disjoint
        # from the previously marked multiples of the axis. Both signs are identified.
        m=np.array([(j,a) for j in range(1,4) for a in range(-5,6)])
        h=q*(m[:,1]+x*m[:,0])**2;Q=h+b*m[:,0]**2
        val+=self.specific(q,0,Q,h/Q).sum(axis=0)
        A=np.sqrt(q*b);jj=np.arange(1,5)
        val+=self.specific(q,4,jj*A,1.).sum(axis=0)
        val+=(np.array([divsum(j)-1 for j in jj])[:,None]*self.specific(q,3,jj*A,1.)).sum(axis=0)
        return val

    def limits(self,q,x):
        a=max(q*(1-x*x),self.p.al**2/q)
        b=np.sqrt(2.)/q**.25
        return a,b

    def propose(self,opt=False,goal=None):
        t0=perf_counter();p=self.p;n=self.n
        target=(1. if self.ambient else self.base+.002) if goal is None else goal
        local=[];b0=[]
        for s,lo in enumerate(p.starts):
            hi=4*max(p.n+1,p.d+1,p.k+1)+35
            br=np.array([v for v in p.breakpoints[s] if lo<=v<=hi])
            x=np.unique(np.r_[np.arange(lo,hi,.12),hi,np.geomspace(hi+1,1600.,45),br,np.maximum(lo,br-1e-8),br+1e-8])
            a=p.rows(x,s);sc=np.maximum(1,np.amax(abs(a),axis=2))
            local.append((a/sc[:,:,None]).reshape(-1,n))
            b0.append(((p.objective_kernel(x,s)-.005/(1+x))[None,:]/sc-1e-8).flatten())
        tail=p.tail_rows();local.append(tail);b0.append(-3e-9*np.ones(len(tail)))
        A0=np.vstack(local);rhs0=np.concatenate(b0)
        M=np.column_stack([A0,np.zeros((len(A0),5))])
        mats=[M];rs=[rhs0]
        qs=np.linspace(p.l,p.h,3);boxes=[]
        zlo,zhi,xlo,xhi=self.box
        for q in qs:
            for x in np.linspace(xlo,xhi,7):
                low,hi=self.limits(q,x)
                if low>hi:continue
                for z in np.linspace(zlo,zhi,7):
                    b=low+z*(hi-low);boxes.append((q,b,x))
        if not boxes:return 'impossible flag'
        # c1*c2*c3 <=2*q*b and Aij <=sqrt(ci*cj).
        maxqb=max(q*b for q,b,x in boxes)*1.003
        c_hi=2*maxqb/p.opp**2
        A_hi=np.sqrt(2*maxqb/p.opp)
        for q in qs:
            for j,(l,h) in enumerate([(self.c0,c_hi),(self.A0,A_hi)]):
                if l>h:return 'impossible opposite flag'
                v=np.linspace(l,h,240)
                f=np.zeros((len(v),n+1))
                for t in range(1,4):
                    f+=(1 if j==0 else divsum(t))*self.specific(q,1 if j==0 else 5,v*(t*t if j==0 else t),0.)
                a=np.zeros((len(v),n+5));a[:,:n]=-f[:,1:]
                a[:,n+2*j]=1;a[:,n+2*j+1]=np.log(v/l)
                mats.append(a);rs.append(f[:,0]-2.e-6)
        for q,b,x in boxes:
            c=self.known(q,b,x)
            a=np.zeros(n+5);a[:n]=-c[1:]
            a[n:n+4]=[-3.,-np.log(2*q*b/self.c0**3),-3.,-np.log(2*q*b/self.A0**3)]
            a[-1]=1.;mats.append(a[None,:]);rs.append(np.array([c[0]]))
        M=np.vstack(mats);rhs=np.concatenate(rs)
        bd=[(-2000.,2000.)]*(n-3)+[(0.,2000.)]*3+[(-80.,80.),(-80.,0.)]*2+[(None,None) if opt else (target,target)]
        if opt:ans=linprog(-np.eye(1,n+5,n+4).ravel(),A_ub=M,b_ub=rhs,bounds=bd,method='highs',
                           options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
        else:
            m=n+5;I=np.eye(m)
            ans=linprog(np.r_[np.zeros(m),np.ones(m)],A_ub=np.vstack([np.column_stack([M,np.zeros_like(M)]),np.column_stack([I,-I]),np.column_stack([-I,-I])]),
                        b_ub=np.r_[rhs,np.zeros(2*m)],bounds=bd+[(0.,None)]*m,method='highs',
                        options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
        if not ans.success:return ans.message
        x=ans.x[:n+5]
        rec=dict(objective=p.obj,orientation=p.o,qlo=p.l,qhi=p.h,opposite=p.opp,degree=p.n,derivative_degree=p.d,
                 section_degree=p.k,fiber_degree=-1,hessian=True,exclude=self.ambient,known_multiples=p.N,
                 coefficients=x[:n].tolist(),flag_box=self.box,support=x[n:n+4].tolist(),proposed=x[n+4],seconds=perf_counter()-t0)
        return rec


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('side',type=int);p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--opp',type=float);p.add_argument('--degree',type=int,default=9);p.add_argument('--derivative',type=int,default=3)
    p.add_argument('--section',type=int,default=-1);p.add_argument('--box',type=float,nargs=4,default=[0.,1.,0.,.5])
    p.add_argument('--opt',action='store_true');p.add_argument('--ambient',action='store_true');p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();v=Flag(a.obj,a.side,a.lo,a.hi,a.opp,a.degree,a.derivative,a.section,a.ambient,a.box).propose(a.opt,a.goal)
    if isinstance(v,dict):
        if a.out:a.out.parent.mkdir(exist_ok=True);a.out.write_text(json.dumps(v,separators=(',',':'))+'\n')
        print(v['proposed'],v['seconds'],v['support'],flush=True)
    else:print(v,flush=True)
