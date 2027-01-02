"""Conditional functionals for four independent projected directions and their opposite frame."""
import argparse,json
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from binary_flag_functional import Flag,TARGET,divsum


class ProjectedFrame(Flag):
    def fiber(self,q,B,x,mixed=False):
        B,x=np.broadcast_arrays(np.asarray(B),np.asarray(x))
        N=self.n+1;total=np.zeros(B.shape+(N,))
        # A representative for each positive projected multiple; shifts along the marked axis remain integral.
        for j in range(1,3 if mixed else 4):
            for a in range(-3,4) if mixed else range(-4,5):
                z=q*(a+j*x)**2;Q=z+B*j*j
                total+=self.specific(q,0,Q.ravel(),(z/Q).ravel()).reshape(total.shape)
        A=np.sqrt(q*B)
        for j in range(1,4):
            z=(j*A).ravel()
            total+=self.specific(q,4,z,1.).reshape(total.shape)
            if j>1:total+=(divsum(j)-1)*self.specific(q,3,z,1.).reshape(total.shape)
        return total

    def dual(self,q,V,plane=False,mixed=False):
        V=np.asarray(V);total=np.zeros(V.shape+(1+self.n,))
        for j in range(1,4 if not mixed else 3):
            total+=(divsum(j) if plane else 1)*self.specific(q,5 if plane else 1,
                    (V*(j if plane else j*j)).ravel(),0.).reshape(total.shape)
        return total

    def fit(self,fraction=(0.,1.),mix=True,opt=False,goal=None):
        t0=perf_counter();p=self.p;n=self.n
        ng=6 if mix else 4
        # Groups: first projected vector, other projected vectors, opposite vectors, opposite planes,
        # projected sum/difference fibers, and opposite sum/difference vectors.
        pieces=[];rhs=[]
        for s,lo in enumerate(p.starts):
            hi=4*max(p.n+1,p.d+1,p.k+1)+35
            bp=np.array([v for v in p.breakpoints[s] if lo<=v<=hi])
            x=np.unique(np.r_[np.arange(lo,hi,.14),hi,np.geomspace(hi+1,1600.,44),bp,np.maximum(lo,bp-1e-8),bp+1e-8])
            M=p.rows(x,s);sc=np.maximum(1.,np.amax(abs(M),axis=2))
            pieces.append(sparse.csr_matrix((M/sc[:,:,None]).reshape(-1,n)))
            rhs.append(((p.objective_kernel(x,s)-.006/(1+x))[None,:]/sc-1e-8).ravel())
        tail=p.tail_rows()
        pieces.append(sparse.csr_matrix(tail));rhs.append(np.full(len(tail),-3.e-9))
        A=sparse.vstack(pieces)
        blocks=[sparse.hstack([A,sparse.csr_matrix((A.shape[0],2*ng+1))])]
        def add(group,features,v,l):
            m=features.reshape(-1,n+1)
            A=sparse.csr_matrix(-m[:,1:])
            supp=np.zeros((len(m),2*ng+1));supp[:,2*group]=1
            supp[:,2*group+1]=np.log((v/l).ravel())
            blocks.append(sparse.hstack([A,sparse.csr_matrix(supp)]));rhs.append(m[:,0]-4.e-7)
        for q in np.linspace(p.l,p.h,3):
            bmin=max(.75*q,p.al**2/q);bfirst=np.sqrt(2)/q**.25
            lo=bmin+fraction[0]*(bfirst-bmin);hi=bmin+fraction[1]*(bfirst-bmin)
            bmax=4/(q*lo**3);clo=p.opp;cmax=4*q/clo**3
            if bmax<lo or cmax<clo:continue
            for gr,mn,mx in [(0,lo,hi),(1,lo,bmax)]+([(4,lo,3*bmax)] if mix else []):
                b=np.geomspace(mn,max(mx,mn),56 if gr!=4 else 85)
                v=np.repeat(b,11)
                least=np.sqrt(np.maximum(0.,1-v/q))
                x=least+(.5-least)*np.tile(np.linspace(0.,1.,11),len(b))
                add(gr,self.fiber(q,v,x,gr==4),v,mn)
            for gr,mn,mx,plane in [(2,clo,cmax,False),(3,p.bl,np.sqrt(4*q/clo**2),True)]+([(5,clo,3*cmax,False)] if mix else []):
                v=np.geomspace(mn,max(mn,mx),200)
                add(gr,self.dual(q,v,plane,gr==5),v,mn)
            c=np.r_[p.constant_offset(q),p.constant(q)]
            v=np.zeros(n+2*ng+1);v[:n]=-c[1:];v[-1]=1
            # The same reference lo applies to the first and the remaining three.
            # Scale-log of the first is marked by u. Minimize the summed affine
            # supports at both of its endpoints with product of all four <=4/q.
            for u in [0.,np.log(hi/lo)]:
                v[n:n+8]=[-1,-u,-3,-np.log(4/(q*lo**4))+u,-4,-np.log(4*q/clo**4),-6,-np.log((4*q)**1.5/p.bl**6)]
                if mix:
                    llog=6*np.log(2)+6*np.log(1+bmax/lo)
                    clog=6*np.log(2)+6*np.log(1+cmax/clo)
                    v[n+8:n+12]=[-12.,-llog,-12.,-clog]
                blocks.append(sparse.csr_matrix(v.copy()[None,:]));rhs.append(np.array([c[0]]))
        A=sparse.vstack(blocks,format='csr');b=np.concatenate(rhs)
        target=goal if goal is not None else (1. if self.ambient else TARGET[p.obj]+.0025)
        bounds=[(-800.,800.)]*(n-3)+[(0.,800.)]*3+[(-50.,50.),(-50.,0.)]*ng+([(None,None)] if opt else [(target,target)])
        size=A.shape[1]
        if opt:
            c=np.zeros(size);c[-1]=-1.
            r=linprog(c,A_ub=A,b_ub=b,bounds=bounds,method='highs')
        else:
            I=sparse.eye(size,format='csr')
            M=sparse.vstack([sparse.hstack([A,sparse.csr_matrix(A.shape)]),sparse.hstack([I,-I]),sparse.hstack([-I,-I])],format='csr')
            r=linprog(np.r_[np.zeros(size),np.ones(size)],A_ub=M,b_ub=np.r_[b,np.zeros(2*size)],bounds=bounds+[(0.,None)]*size,method='highs')
        if not r.success:return r.message
        v=r.x[:size]
        return dict(objective=p.obj,orientation=p.o,qlo=p.l,qhi=p.h,opposite=p.opp,degree=p.n,derivative_degree=p.d,
                    section_degree=p.k,fiber_degree=-1,hessian=True,exclude=self.ambient,known_multiples=p.N,
                    coefficients=v[:n].tolist(),first_projected=fraction,mixed=mix,support=v[n:-1].tolist(),
                    proposed=v[-1],seconds=perf_counter()-t0)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('side',type=int)
    p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--opp',type=float);p.add_argument('--degree',type=int,default=9);p.add_argument('--derivative',type=int,default=3)
    p.add_argument('--section',type=int,default=2);p.add_argument('--first',type=float,nargs=2,default=[0.,1.])
    p.add_argument('--no-mix',action='store_true');p.add_argument('--opt',action='store_true');p.add_argument('--ambient',action='store_true')
    p.add_argument('--out',type=Path)
    a=p.parse_args();z=ProjectedFrame(a.obj,a.side,a.lo,a.hi,a.opp,a.degree,a.derivative,a.section,a.ambient)
    v=z.fit(tuple(a.first),not a.no_mix,a.opt)
    if isinstance(v,dict):
        if a.out:a.out.parent.mkdir(exist_ok=True);a.out.write_text(json.dumps(v,separators=(',',':'))+'\n')
        print(v['proposed'],v['seconds'],v['support'],flush=True)
    else:print(v,flush=True)
