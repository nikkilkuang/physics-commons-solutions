"""Paired angular heat functionals on the two marked shortest directions in rank five."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb,ceil
from pathlib import Path
import argparse,json
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from polar_heat import Polar,DATA


@lru_cache(40)
def moment_transform(d):
    a=np.zeros((d+1,d+1,d+1))
    for i,k in product(range(d+1),repeat=2):
        for j in range(max(0,k-d+i),min(i,k)+1):a[i,k,j]=comb(i,j)*comb(d-i,k-j)/comb(d,k)
    return a


def controls(a,b,d,sub):
    a=np.asarray(a);b=np.asarray(b)
    left=np.linspace(a,b,sub+1).T
    l=left[:,:-1];h=left[:,1:]
    T=moment_transform(d)
    out=np.zeros((len(a),sub,d+1,d+1))
    lp=[np.ones_like(l)];hp=[np.ones_like(h)]
    for i in range(d):lp.append(lp[-1]*l);hp.append(hp[-1]*h)
    for k in range(d+1):
        for j in range(k+1):out[:,:,:,k]+=(lp[k-j]*hp[j])[:,:,None]*T[:,k,j]
    return out.reshape(len(a),-1,d+1)


class Paired:
    def __init__(self,obj,lo,hi,k,heat=9,order=4,mixed=5):
        self.obj=obj;self.lo=np.asarray(lo,float);self.hi=np.asarray(hi,float);self.k=k
        self.m=Polar(obj,0,lo[0],hi[0],lo[1],heat,order,mixed)
        self.order=self.m.S;self.area=np.maximum(513/512,np.sqrt(3)*self.lo/2)
        self.clo=k/np.sqrt(np.prod(self.hi));self.chi=k/np.sqrt(np.prod(self.lo))
        self.shi=np.sqrt(1-self.clo**2)
        self.common=len([z for z in self.m.tags if z[0]==0])
        self.each=len(self.m.labels)-self.common
        self.n=self.common+2*self.each
        self.bounds=[(-2.e4,2.e4)]*self.common+([(-2.e4,2.e4)]*(self.each-3)+[(0,2.e4)]*3)*2

    def domains(self,s,x,ng):
        o=s%2;b=1-o;p=1+s//2;t=x/(np.pi*p)
        own=[]
        if p==1:
            mx=min(1.,1-self.area[o]**2/(self.hi[o]*t))
            for i in range(1,5):mx=min(mx,max((t+(i*i-1)*q)**2/q for q in [self.lo[o],self.hi[o]])/(4*i*i*t))
            if mx>=0:own.append((0.,mx))
            if t>=16*self.lo[o]-1.e-10:own.append((1.,1.))
            opposite=[]
            for j in range(int(np.sqrt(self.hi[b]*t)+1.e-10)+1):
                l=j*j/(self.hi[b]*t);h=min(1.,j*j/(self.lo[b]*t))
                if l<=h+1.e-9:opposite.append((min(l,h),h))
        else:
            own.append((1.,1.))
            mx=1-self.area[b]**2/(self.hi[o]*t*t)
            if mx>=0:own.append((0.,min(1.,mx)))
            opposite=[(0.,0.)]
            lo=self.lo[o]/(self.hi[b]*t*t)
            if lo<=1.:
                cuts=np.linspace(lo,1.,ng+1)
                opposite.extend(zip(cuts[:-1],cuts[1:]))
        for lb,hb in opposite:
            a=max(0.,self.clo*np.sqrt(lb)-self.shi*np.sqrt(1-lb))**2
            if p==1:z=min(1.,(self.chi*np.sqrt(hb)+self.shi*np.sqrt(1-lb))**2)
            else:z=1-max(0.,self.clo*np.sqrt(1-hb)-self.shi*np.sqrt(hb))**2
            for l,h in own:
                u=max(l,a);v=min(h,z)
                if u>v+1.e-10:continue
                w=[min(u,v),v,lb,hb]
                yield w if o==0 else w[2:]+w[:2]

    def known(self,qs):
        c2=self.k**2/np.prod(qs);right=np.r_[self.m.rhs_float[:self.common],np.zeros(2*self.each)]
        offset=float(self.m.base.mid())
        for o,q in enumerate(qs):
            x=np.pi*q*np.arange(1,4)**2
            R,f=self.m.radial(o,x);w=np.exp(-x)
            common=R[:,0,:self.common]
            axis=R[:,:,self.common:]
            combs=[axis.sum(axis=1),np.einsum('ijk,j->ik',axis,c2**np.arange(self.order+1))]
            right-=w@np.column_stack([common,*combs[::1 if o==0 else -1]])
            offset+=w@f
        return right,offset

    def stages(self,step,sub,ng,extra=None):
        result=[]
        for s in range(4):
            p=1+s//2;o=s%2;b=1-o;lo=p*np.pi*(self.lo[o] if p==1 else self.area[o])
            end=4*self.m.degree+30
            br=[16*np.pi*self.lo[o],*[np.pi*j*j/self.hi[b] for j in range(1,11)]] if p==1 else [2*np.pi*np.sqrt(self.lo[o]/self.hi[b])]
            xx=np.unique(np.r_[np.arange(lo,end,step),[x for x in br if lo<=x<=end],end,[x for x in (extra or {}).get(s,[]) if lo<=x<=end],
                               np.arange(end+1,125,2.),np.geomspace(125,700,14)])
            ids=[];ranges=[]
            for i,x in enumerate(xx):
                for dom in (self.domains(s,x,ng) if x<=end else [(0.,1.,0.,1.)]):
                    ids.append(i);ranges.append(dom)
            R,f=self.m.radial(s,xx)
            R=R.reshape(len(xx),self.order+1,-1)
            f-=.045/(1+xx)
            P,js,ker=self.m.tables[s];D=len(P)
            tr=np.array([[comb(j,i)*96.**(j-i) if j>=i else 0. for j in range(D)] for i in range(1,D)])
            pol=(tr@P.reshape(D,-1)).reshape(D-1,self.order+1,-1)
            for i,Z in enumerate(pol):
                if abs(Z).max()>1.e-12:
                    ids.append(len(R));ranges.append((0.,1.,0.,1.))
                    R=np.concatenate([R,Z[None]])
                    f=np.r_[f,0.]
            bounds=np.array(ranges)
            A=R[:,0,:self.common];V=R[:,:,self.common:]
            norm=np.maximum(1.e-12,np.maximum(abs(A).max(axis=1),np.abs(V).sum(axis=1).max(axis=1)))
            # A common scale per radius treats all angular controls identically.
            norm[:len(xx)]=np.maximum(1.,norm[:len(xx)])
            norm=norm[:,None]
            result.append(AngularStage(A/norm,V/norm[:,:,None],f/norm[:,0]-2.e-10,np.array(ids),bounds,sub,self.order))
        return result

    def fit(self,goal=None,step=.18,sub=4,ng=5,extra=None):
        stages=self.stages(step,sub,ng,extra)
        csets=[set() for _ in stages]
        for si,g in enumerate(stages):
            # Start with one angular control at regular radial positions and all tail coordinates.
            for i in range(0,len(g.ids),max(1,len(g.ids)//250)):
                csets[si].add((i,0,0));csets[si].add((i,g.w0.shape[1]-1,g.w1.shape[1]-1))
        cs=[];off=[]
        for qs in product(*[np.linspace(l,h,3) for l,h in zip(self.lo,self.hi)]):
            u,v=self.known(qs);cs.append(-u);off.append(v)
        ident=sparse.eye(self.n,format='csr')
        for exchange in range(90):
            A=[];rhs=[]
            for g,sel in zip(stages,csets):
                a,b=g.rows(sorted(sel));A.append(a);rhs.append(b)
            xx=np.vstack(A);b=np.concatenate(rhs);m=self.n
            if goal is None:
                M=np.vstack([np.column_stack([xx,np.zeros(len(xx))]),np.column_stack([cs,np.ones(len(cs))])])
                b=np.r_[b,off];c=np.r_[np.zeros(m),-1.];bd=self.bounds+[(None,None)]
            else:
                xx=np.vstack([xx,cs]);M=sparse.vstack([sparse.hstack([xx,sparse.csr_matrix(xx.shape)]),
                                      sparse.hstack([ident,-ident]),sparse.hstack([-ident,-ident])],format='csr')
                b=np.r_[b,np.array(off)-goal,np.zeros(2*m)];c=np.r_[np.zeros(m),np.ones(m)];bd=self.bounds+[(0,None)]*m
            res=linprog(c,A_ub=M,b_ub=b,bounds=bd,method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
            if not res.success:return dict(error=res.message,iteration=exchange)
            co=res.x[:m];changes=0;worst=0.
            for j,g in enumerate(stages):
                gaps,i0,i1=g.separate(co,self.common,self.each)
                worst=max(worst,gaps.max())
                N=28;n=(len(gaps)+N-1)//N
                z=np.pad(gaps,(0,n*N-len(gaps)),constant_values=-np.inf).reshape(n,N)
                ix=z.argmax(axis=1)+N*np.arange(n);ix=ix[gaps[ix]>1.e-10]
                old=len(csets[j]);csets[j].update((int(i),int(i0[i]),int(i1[i])) for i in ix);changes+=len(csets[j])-old
            if worst<3.e-9 or not changes:break
        return dict(obj=self.obj,lo=self.lo.tolist(),hi=self.hi.tolist(),dot=self.k,heat=self.m.degree,order=self.m.order,mixed=self.m.mixed,
                    proposal=min(v-np.array(row)@co for v,row in zip(off,cs)),coeff=co.tolist(),L1=sum(abs(co)),
                    exchange=exchange,worst=worst,rows=sum(map(len,csets)))


class AngularStage:
    def __init__(self,A,R,f,ids,intervals,sub,d):
        self.A=A;self.R=R;self.f=f;self.ids=ids
        a,b,c,z=intervals.T
        self.w0=controls(a,b,d,sub);self.w1=controls(c,z,d,sub)
    def rows(self,keys):
        k,i,j=np.array(keys).T;idx=self.ids[k]
        return np.column_stack([self.A[idx],np.einsum('ak,akn->an',self.w0[k,i],self.R[idx]),
                               np.einsum('ak,akn->an',self.w1[k,j],self.R[idx])]),self.f[idx]
    def separate(self,co,shared,n):
        a=self.R@co[shared:shared+n];b=self.R@co[shared+n:]
        va=np.einsum('bik,bk->bi',self.w0,a[self.ids]);vb=np.einsum('bik,bk->bi',self.w1,b[self.ids])
        i=va.argmax(axis=1);j=vb.argmax(axis=1);k=np.arange(len(i))
        return (self.A@co[:shared]-self.f)[self.ids]+va[k,i]+vb[k,j],i,j


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('q',type=float);p.add_argument('r',type=float);p.add_argument('k',type=int)
    p.add_argument('--width',type=float,default=0.);p.add_argument('--heat',type=int,default=9);p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5)
    p.add_argument('--step',type=float,default=.18);p.add_argument('--sub',type=int,default=4);p.add_argument('--ng',type=int,default=5);p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();t=perf_counter();m=Paired(a.obj,[a.q,a.r],[a.q+a.width,a.r+a.width],a.k,a.heat,a.order,a.mixed)
    z=m.fit(a.goal,a.step,a.sub,a.ng);z['seconds']=perf_counter()-t
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'})
