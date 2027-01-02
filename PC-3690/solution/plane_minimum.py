"""Stationary heat comparison conditioned on a least-area plane of either metric."""
import argparse
import json
from functools import lru_cache
from itertools import product
from math import ceil, gcd
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from rank23_heat import PlaneHeat
from flat_support import DATA


@lru_cache(8)
def integer_box(dim, radius):
    return np.array([z for z in product(range(-radius,radius+1),repeat=dim)
                     if any(z) and next(v for v in z if v)>0],dtype=int)


def binary_shapes(A,q,n):
    for x in np.linspace(0,.5,n):
        top=A/np.sqrt(1-x*x)
        if top<q-1.e-10:
            continue
        for a in np.unique(np.linspace(q,max(q,top),n)):
            yield np.array([[a,a*x],[a*x,A*A/a+a*x*x]])


def ternary_shapes(A,q,n,minimum_projection=1.):
    # Reduced projected lengths, then test necessary norms in each of the two metrics.
    caps=integer_box(3,1)
    for a in np.linspace(q,(2*A*A)**(1/3),n):
        if q>(2*A*A)**(1/3)+1.e-10:
            continue
        bmax=2*A/np.sqrt(3*a)
        for x in np.linspace(0.,.5,n):
            bmin=a*(1-x*x)
            if bmin>bmax+1.e-10:
                continue
            for b in np.linspace(bmin,max(bmin,bmax),n):
                c=A*A/(a*b)
                for z in np.linspace(0.,.5,n):
                    if c+b*z*z<b-1.e-9:
                        continue
                    for y in np.linspace(-.5,.5,2*n-1):
                        T=np.array([[1.,x,y],[0.,1.,z],[0.,0.,1.]])
                        C=T.T@(np.array([a,b,c])[:,None]*T)
                        if ((caps@C*caps).sum(axis=1)<a-1.e-8).any():
                            continue
                        inv=np.linalg.inv(C)
                        if ((caps@inv*caps).sum(axis=1)<minimum_projection-1.e-8).any():
                            continue
                        yield C


def divisor_sum(n):
    return sum(i for i in range(1,n+1) if n%i==0)


def pure_packet(model,o,gram,binary,cutv,cutp):
    slot=o if binary else 1-o
    vector=integer_box(len(gram),4)
    q=((vector@gram)*vector).sum(axis=1)
    q=q[q<cutv+1.]
    D=np.linalg.det(gram)
    if binary:
        j=np.arange(1,7,dtype=int)
        area=np.sqrt(D)*j
    else:
        p=integer_box(3,4)
        area=np.sqrt(D*((p@np.linalg.inv(gram))*p).sum(axis=1))
        j=np.gcd.reduce(abs(p),axis=1)
    indices=area<cutp+.6
    area=area[indices]
    mult=np.array([divisor_sum(i) for i in j[indices]])
    total=np.zeros(len(model.labels)+1)
    for s,t,w,cut,taper,M,N in ((slot,q,np.ones(len(q)),cutv,1.,int(binary),0),
                                  (slot+2,area,mult,cutp,.6,2*int(binary),int(binary))):
        x=(1+s//2)*np.pi*t
        R,f=model.radial(s,x)
        weights=w*np.clip((cut+taper-t)/taper,0,1)*np.exp(-x)/t**(s//2)
        total[:-1]-=weights@np.einsum('a,ban->bn',model.moments(M,N),R)
        total[-1]+=weights@np.broadcast_to(f,x.shape)
    return total


def projectors(slot,o,t,lo,hi,q,cutv,cutp,n,unrestricted=False):
    # Return pairs of principal squared cosines, using an extra zero for vectors.
    same=slot%2==o
    rank=1+slot//2
    u=np.linspace(0.,1.,n+1)
    if unrestricted:
        if rank==1:
            return np.stack([u,np.zeros_like(u)],axis=1)
        return np.array([(a,b) for a in u for b in u if a>=b])
    if rank==1:
        a=(1-1/t) if same else q/(hi**2*t)
        arr=list(u*min(1,max(0,a))) if same and a>=-1.e-10 else []
        if not same and a<=1+1.e-10:
            arr.extend(np.clip(a+(1-a)*u,0,1))
        if t>=cutv-1.e-9:
            arr.append(float(same))
        return np.array([(v,0.) for v in arr]).reshape(-1,2)
    out=[]
    if t>=cutp-1.e-9:
        out.append((float(same),float(same)))
    floor=q/(t*t) if same else q*q/(hi*hi*t*t)
    if floor<=1+1.e-9:
        for z in np.clip(floor+(1-floor)*u,0,1):
            out.append((1.,1-z) if same else (z,0.))
    if same:
        low=q/(hi*hi*t*t)
        if low<=1+1.e-9:
            for a in np.clip(np.sqrt(low)+(1-np.sqrt(low))*u,0,1):
                for b in (low/a+(a-low/a)*u):
                    out.append((1-b,1-a))
    else:
        for j in range(1,int(hi*t+1.e-9)+1):
            low=(j/(hi*t))**2
            high=min(1.,(j/(lo*t))**2)
            for val in np.unique([low,high]):
                for a in np.sqrt(val)+(1-np.sqrt(val))*u:
                    out.append((a,val/a))
    return np.array(out).reshape(-1,2)


def sign_samples(model,o,lo,hi,q,cutv,cutp,step,n):
    mats=[];rhs=[]
    for s in range(4):
        p=1+s//2
        floor=q if p==1 else lo
        C=62.
        breaks=[q,1.,q/hi**2,cutv] if p==1 else [cutp,np.sqrt(q),q/hi,np.sqrt(q)/hi]
        if p==2 and s%2!=o:
            breaks.extend([k/h for h in (lo,hi) for k in range(1,12)])
        edges=np.array(breaks)*p*np.pi
        xs=np.unique(np.r_[p*np.pi*floor,np.arange(p*np.pi*floor,C,step),C,
                           edges[(edges>=p*np.pi*floor)&(edges<C)],
                           np.arange(C+1,132,2),np.geomspace(135,800,18)])
        R,f=model.radial(s,xs); f=np.broadcast_to(f,xs.shape); sets=[];ids=[]
        for i,x in enumerate(xs):
            a=projectors(s,o,x/(p*np.pi),lo,hi,q,cutv,cutp,n,x>=C)
            if len(a):
                sets.append(model.moments(a[:,0]+a[:,1],a[:,0]*a[:,1]))
                ids.extend([i]*len(a))
        angles=np.vstack(sets);ids=np.array(ids,int)
        m=np.vstack([np.einsum('ba,ban->bn',angles[i:i+1400],R[ids[i:i+1400]])
                     for i in range(0,len(ids),1400)])
        scale=np.maximum(1.,abs(m).max(axis=1))
        mats.append(m/scale[:,None])
        rhs.append((f[ids]-.01/(1+xs[ids]))/scale-1.e-9)
    return np.vstack(mats),np.hstack(rhs)


def proposal(obj,o,lo,hi,q,sign,deg,order,mixed,n,step,angular,goal,cutv=4.,cutp=2.6):
    model=PlaneHeat(obj,deg,order,mixed)
    model.base*=sign
    model.physical=[r.scale(sign) for r in model.physical]
    M,f=sign_samples(model,o,lo,hi,q,cutv,cutp,step,angular)
    groups=[[],[]]
    for A in np.unique(np.linspace(lo,hi,3)):
        for k,shapes in enumerate((binary_shapes(A,q,n+2),ternary_shapes(A,q,n))):
            groups[k].extend(pure_packet(model,o,g,k==0,cutv,cutp) for g in shapes)
    if any(not rows for rows in groups):
        return dict(error='no sampled geometry',counts=list(map(len,groups)))
    nco=len(model.labels)
    section=[np.array(g) for g in groups]
    points=np.vstack([np.pad(M,((0,0),(0,2))),*[
        np.column_stack([-r[:,:-1],np.tile(np.eye(2)[i],(len(r),1))]) for i,r in enumerate(section)]])
    costs=np.r_[f,*(r[:,-1] for r in section)]
    right=np.r_[model.rhs,1.,1.]
    base=float(model.base.mid())
    active=set(range(0,len(f),max(1,len(f)//1100)))
    offset=len(f)
    for r in section:
        active.update(range(offset,offset+len(r),max(1,len(r)//70)))
        offset+=len(r)
    limits=[(0 if i in model.hessian else -1.e4,1.e4) for i in range(nco)]+[(None,None)]*2
    l1=sparse.eye(nco)
    ext=sparse.vstack([sparse.hstack([l1,sparse.csr_matrix((nco,2)),-l1]),
                       sparse.hstack([-l1,sparse.csr_matrix((nco,2)),-l1])])
    for iteration in range(100):
        ix=sorted(active);rows=points[ix];b=costs[ix]
        if goal is None:
            c=-right;bd=limits
        else:
            rows=np.vstack([rows,-right]);b=np.r_[b,base-goal]
            rows=sparse.vstack([sparse.hstack([rows,sparse.csr_matrix((len(rows),nco))]),ext])
            b=np.r_[b,np.zeros(2*nco)];c=np.r_[np.zeros(nco+2),np.ones(nco)];bd=limits+[(0,None)]*nco
        z=linprog(c,A_ub=rows,b_ub=b,bounds=bd,method='highs',
                  options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
        if not z.success:
            return dict(error=z.message,it=iteration)
        co=z.x[:nco+2]
        loss=points@co-costs
        if np.max(loss)<1.e-8:
            break
        cp=230
        tail=np.pad(loss,(0,(-len(loss))%cp),constant_values=-np.inf).reshape(-1,cp)
        idx=tail.argmax(axis=1)+cp*np.arange(len(tail))
        old=len(active);active.update(map(int,idx[loss[idx]>1.e-9]))
        if old==len(active):
            break
    return dict(proposal=base+right@co,coeff=co[:-2].tolist(),parts=co[-2:].tolist(),
                residual=float(loss.max()),it=iteration,counts=list(map(len,groups)),rows=len(costs))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective',choices=['E3','Wilson']);p.add_argument('o',type=int)
    p.add_argument('lo',type=float);p.add_argument('hi',type=float);p.add_argument('q',type=float)
    p.add_argument('--sign',type=int,choices=(-1,0,1),default=1);p.add_argument('--degree',type=int,default=7)
    p.add_argument('--order',type=int,default=3);p.add_argument('--mixed',type=int,default=4)
    p.add_argument('--grid',type=int,default=3);p.add_argument('--step',type=float,default=.40)
    p.add_argument('--angles',type=int,default=5);p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();at=perf_counter()
    rec=proposal(a.objective,a.o,a.lo,a.hi,a.q,a.sign,a.degree,a.order,a.mixed,a.grid,a.step,a.angles,a.goal)
    rec.update(objective=a.objective,orientation=a.o,lo=a.lo,hi=a.hi,q=a.q,sign=a.sign,degree=a.degree,
               order=a.order,mixed=a.mixed,seconds=perf_counter()-at,cutv=4.,cutp=2.6)
    if a.out:
        a.out.write_text(json.dumps(rec)+'\n')
    print({k:v for k,v in rec.items() if k!='coeff'},flush=True)
