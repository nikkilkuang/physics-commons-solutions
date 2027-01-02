"""Zonal projections of higher metric derivatives of the rank-five vector and binary heat identities."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from math import comb, ceil
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb, ctx
from scipy.optimize import linprog
from scipy import sparse

from check_axis_functional import Radial, combination
from check_section_functional import trace_coeffs
from certify import PI,X5,X4,CFP,X2,XI2DER
from spectral_bound import sj
from ambient import bounds
from verify_spectral import A
from flat_support import DATA


@lru_cache(40)
def zonal(k,p):
    # Unique monic polynomial orthogonal to all smaller powers of m on S^4.
    mom=[F(1)]
    for i in range(2*k):mom.append(mom[-1]*F(2*i+p,2*i+5))
    if k==0:return (F(1),)
    h=sp.Matrix(k,k,lambda i,j:mom[i+j])
    low=h.inv()*sp.Matrix([-mom[k+j] for j in range(k)])
    return tuple(map(F,low))+(F(1),)


def radial_power(r,p,k):
    for i in range(k):
        r=r.dilation(p).scale(arb(1)/p).plus(r.scale(-i))
    return r


def bernstein(a,b,i,d):
    # Coordinates of the degree-d Bernstein functional applied to 1,m,...,m^d.
    return [sum(comb(k,j)*F(comb(i,j),comb(d,j))*(b-a)**j*a**(k-j)
                for j in range(min(k,i)+1)) for k in range(d+1)]


def make_feature(rad,pol,k):
    return [rad.scale(A(z)) for z in pol]+[Radial() for _ in range(k+1-len(pol))]


class Polar:
    def __init__(self,obj,orient,lo,hi,other,heat=9,order=4,mixed=5,local_ceiling=False,local_energy=-1):
        self.obj=obj;self.o=orient;self.lo=lo;self.hi=hi;self.other=other
        self.degree=heat;self.order=order;self.mixed=mixed;self.N=3
        self.S=max(2,order)
        self.floors=[other,other];self.floors[orient]=lo
        self.areas=np.maximum(513/512,np.sqrt(3)*np.array(self.floors)/2)
        cv,cp=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X5*X4)) if obj=='Wilson' else (arb(0),1/(X5*X4))
        self.base=cv*(-arb(1)/5-CFP)+cp*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
        self.tags=[(k,t,j) for k in range(order+1) for t in (0,1)
                   for j in range((heat if k==0 else max(0,mixed+1-k))+1)]
        self.labels=self.tags+['stationary','axial','shear','transverse']
        self.rhs=[]
        for k,t,j in self.tags:
            c=arb(0)
            if k==0 and j%2:c=arb(-1) if t==0 else arb(5)/6-PI/6*(1+arb(2*j)/3)
            self.rhs.append(c)
        self.rhs += [arb(0)]*4
        self.rhs_float=np.array([float(w.mid()) for w in self.rhs])
        self.features=[];self.physical=[]
        self.tables=[]
        for s in range(4):
            p=1+s//2;sigma=1-2*(s%2)
            ob=combination(s,[F(0)],[F(0)],(cv,cp));self.physical.append(ob)
            fs=[]
            for k,t,j in self.tags:
                v=[F(0)]*j+[F(1)]
                raw=combination(s,v if t==0 else [F(0)],v if t==1 else [F(0)],(0,0))
                rad=radial_power(raw,p,k)
                # A common rescaling of each identity controls the LP coefficient units.
                scale=F(sigma**k,(j+k+1)**k) if k else F(1)
                fs.append(make_feature(rad,[scale*z for z in zonal(k,p)],self.S))
            d1=ob.dilation(p);d2=d1.dilation(p)
            fs.append(make_feature(d1,[F(-sigma,5),F(sigma,p)],self.S))
            tr,uu=trace_coeffs(p)
            for t,u in zip(tr,uu):
                fs.append([d2.scale(A(t[i]/p**2)).plus(d1.scale(A(u[i]/p))) for i in range(3)]+[Radial()]*(self.S-2))
            self.features.append(fs)
            D=max(len(r.p) for fp in fs for r in fp)
            ks=sorted({j for fp in fs for r in fp for j in r.k})
            P=np.zeros((D,self.S+1,len(fs)));K=np.zeros((len(ks),self.S+1,len(fs)))
            for i,fp in enumerate(fs):
                for m,r in enumerate(fp):
                    for j,c in enumerate(r.p):P[j,m,i]=float(c.mid())
                    for j,c in r.k.items():K[ks.index(j),m,i]=float(c.mid())
            self.tables.append((P,ks,K))
        self.optbounds=[(-1.e5,1.e5)]*(len(self.labels)-3)+[(0.,1.e5)]*3
        if local_ceiling:
            # At a minimum the constrained Hessian is that of the original
            # objective. Only the scalar energy part is multiplied.
            assert local_energy in (-1,0,1)
            self.base=self.base*local_energy
            self.physical=[r.scale(local_energy) for r in self.physical]
            self.areas=np.sqrt(3.)*np.array(self.floors)/2

    def radial(self,s,x):
        P,j,K=self.tables[s]
        xs=np.vander(x,len(P),increasing=True)
        M=(xs@P.reshape(len(P),-1)).reshape(len(x),self.S+1,-1)
        # The radial recurrences retain only the original scaled kernels.
        if j:M+=(np.column_stack([sj(b,x) for b in j])@K.reshape(len(j),-1)).reshape(M.shape)
        r=self.physical[s];f=sum((float(c.mid())*sj(k,x) for k,c in r.k.items()),np.zeros_like(x))
        return M,np.asarray(f)

    def angles(self,s,x):
        p=1+s//2;t=x/(p*np.pi);own=s%2==self.o
        if p==1 and not own:
            pairs=[]
            for k in range(int(np.sqrt(self.hi*t)+1.e-10)+1):
                l=k*k/(self.hi*t);r=min(1.,k*k/(self.lo*t))
                if l<=r+1.e-9:pairs.append((min(l,r),r))
            return pairs
        if p==1:
            low=0.;h=min(1.,1-self.areas[self.o]**2/(self.hi*t))
            for i in range(1,5):
                v=max((t+(i*i-1)*q)**2/q for q in (self.lo,self.hi))/(4*i*i*t)
                h=min(h,v)
            extra=[(1.,1.)] if t+1.e-10>=(self.N+1)**2*self.lo else []
            return ([] if h<0 else [(0.,h)])+extra
        if own:
            h=1-self.areas[1-self.o]**2/(self.hi*t*t)
            return ([(0.,h)] if h>=0 else [])+[(1.,1.)]
        low=self.other/(self.hi*t*t)
        return [(0.,0.)]+([(low,1.)] if low<=1 else [])

    def known(self,q):
        x=np.pi*q*np.arange(1,self.N+1)**2
        A0,f=self.radial(self.o,x);w=np.exp(-x)
        return self.rhs_float-w@A0.sum(axis=1),float(self.base.mid())+w@f

    def angle_rows(self,s,xs,subdiv,full=False):
        d=self.S
        ids=[];limits=[];ii=[]
        for j,x in enumerate(xs):
            cuts=[(0.,1.)] if full else self.angles(s,x)
            for a,b in cuts:
                n=max(1,ceil((b-a)*subdiv))
                for l,r in zip(np.linspace(a,b,n+1)[:-1],np.linspace(a,b,n+1)[1:]):
                    for i in range(1 if l==r else d+1):
                        ids.append(j);ii.append(i);limits.append((l,r))
        ids=np.array(ids,int);idx=np.array(ii);l,h=np.array(limits).T
        bs=[np.ones(len(l))]
        for k in range(1,d+1):
            v=np.zeros(len(l))
            for j in range(k+1):
                co=np.array([comb(i,j) if i>=j else 0 for i in range(d+1)])
                v+=comb(k,j)*co[idx]/comb(d,j)*(h-l)**j*l**(k-j)
            bs.append(v)
        R,f=self.radial(s,xs)
        mat=np.einsum('bcn,bc->bn',R[ids,:d+1],np.stack(bs,axis=1))
        return mat,f[ids],ids

    def fit(self,target=None,step=.32,sub=4,margin=.015,limit=2.e4,extra=None,derivatives=2,conditions=None):
        mats=[];rhs=[];n=len(self.labels)
        bd=[(-limit,limit)]*(n-3)+[(0,limit)]*3
        if derivatives<2:bd[-3:]=[(0,0)]*3
        if derivatives<1:bd[-4]=(0,0)
        for s in range(4):
            p=1+s//2;own=s%2==self.o;start=np.pi*p*(self.floors[s] if p==1 else self.areas[s%2])
            breaks=[]
            if p==1 and not own:breaks=[np.pi*j*j/self.hi for j in range(1,10)]
            if p==1 and own:breaks=[(self.N+1)**2*np.pi*self.lo]
            if p==2 and not own:breaks=[2*np.pi*np.sqrt(self.other/self.hi)]
            end=4*self.degree+30
            grid=np.unique(np.r_[start,np.arange(start,end,step),end,[v for v in breaks if start<=v<end],
                                 [v for v in (extra or {}).get(s,[]) if start<=v<=end]])
            # At large radii the angular interval may be relaxed to [0,1] in every slot.
            for xx,full in [(grid,False),(np.r_[np.arange(end,130,2.),np.geomspace(130,600,12)],True)]:
                b,f,ids=self.angle_rows(s,xx,sub,full)
                sc=np.maximum(1.,abs(b).max(axis=1))
                mats.append(b/sc[:,None]);rhs.append((f-margin/(1+xx[ids]))/sc-2.e-10)
        # A positive margin on the continuous polynomials translated at T.
        for s in range(4):
            rad,_,_=self.tables[s];d=self.S;D=len(rad)
            tr=np.array([[comb(j,i)*80.**(j-i) if j>=i else 0. for j in range(D)] for i in range(1,D)])
            pp=(tr@rad.reshape(D,-1)).reshape(D-1,self.S+1,-1)
            al=[]
            for l in range(8):
                for i in range(d+1):al.append([float(v) for v in bernstein(F(l,8),F(l+1,8),i,d)])
            tm=np.einsum('kmn,bm->kbn',pp[:,:d+1],np.array(al)).reshape(-1,n)
            norms=abs(tm).max(axis=1);good=norms>1.e-13
            mats.append(tm[good]/norms[good,None]);rhs.append(np.full(good.sum(),-3.e-11))
        M=np.vstack(mats);b=np.hstack(rhs)
        cons=(conditions if conditions is not None else
              [self.known(q) for q in np.linspace(self.lo,self.hi,7)])
        # Constraint generation keeps the LP small. All finite collocation rows
        # are tested after each solve; the directed verifier checks the continuum.
        base_rows=len(M)
        tail_count=sum(len(v) for v in rhs[-4:])
        active=set(range(0,base_rows,max(1,base_rows//1300)))
        active.update(range(base_rows-tail_count,base_rows))
        valM=np.stack([-v for v,c in cons]);valb=np.array([u for v,u in cons])
        options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10)
        for exchange in range(60):
            ids=np.fromiter(sorted(active),dtype=int);g=M[ids];h=b[ids]
            if target is None:
                G=np.vstack([np.column_stack([g,np.zeros(len(g))]),np.column_stack([valM,np.ones(len(cons))])])
                rr=np.r_[h,valb];cost=np.r_[np.zeros(n),-1.];bounds_lp=bd+[(None,None)]
            else:
                g=np.vstack([g,valM]);I=sparse.eye(n,format='csr')
                G=sparse.vstack([sparse.hstack([g,sparse.csr_matrix(g.shape)]),sparse.hstack([I,-I]),sparse.hstack([-I,-I])],format='csr')
                rr=np.r_[h,valb-target,np.zeros(2*n)];cost=np.r_[np.zeros(n),np.ones(n)];bounds_lp=bd+[(0,None)]*n
            ans=linprog(cost,A_ub=G,b_ub=rr,bounds=bounds_lp,method='highs',options=options)
            if not ans.success:return dict(error=ans.message,iteration=exchange)
            loss=M@ans.x[:n]-b
            if np.max(loss)<1.e-8:break
            # One additional extremal row from each short consecutive block.
            batch=192;nb=(len(loss)+batch-1)//batch
            z=np.pad(loss,(0,nb*batch-len(loss)),constant_values=-np.inf).reshape(-1,batch)
            indices=z.argmax(axis=1)+batch*np.arange(nb)
            pick=indices[loss[indices]>1.e-9];count=len(active);active.update(map(int,pick))
            if len(active)==count:break
        co=ans.x[:n]
        return dict(obj=self.obj,orientation=self.o,lo=self.lo,hi=self.hi,other=self.other,degree=self.degree,order=self.order,
                    mixed=self.mixed,coeff=co.tolist(),proposal=min(y@co+f for y,f in cons),L1=sum(abs(co)),rows=len(b),active=len(active),exchange=exchange)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('orient',type=int);p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--other',type=float);p.add_argument('--degree',type=int,default=9);p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5)
    p.add_argument('--step',type=float,default=.32);p.add_argument('--sub',type=int,default=4);p.add_argument('--goal',type=float);p.add_argument('--limit',type=float,default=2.e4)
    p.add_argument('--out',type=Path);a=p.parse_args();start=perf_counter();ctx.prec=160
    m=Polar(a.obj,a.orient,a.lo,a.hi,a.other or a.lo,a.degree,a.order,a.mixed)
    z=m.fit(a.goal,a.step,a.sub,limit=a.limit);z['seconds']=perf_counter()-start
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'})
