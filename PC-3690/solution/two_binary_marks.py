"""Compulsory reduced binary sections in both lattices in a polarized heat bound."""
import argparse
import json
from functools import lru_cache
from itertools import product
from math import sqrt
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from flat_support import DATA
from polar_heat import Polar
from polar_boxes import Stage
from spectral_bound import sj


@lru_cache(1)
def indices():
    # All nonzero vectors of the binary section in this index box, modulo sign.
    z=np.array([(i,j) for i in range(-3,4) for j in range(4) if j>0 or i>0])
    return z[:,0],z[:,1]


def geometries(q,r,own,stride,k0=None,fiber=None):
    # q is the marked norm. r is the shortest squared length of this section's side.
    out=[]
    xs=np.linspace(0.,.5,stride)
    for x in xs:
        bmin=r*(1-x*x);bmax=np.sqrt(2.)/r**.25
        if fiber is not None:
            bmin=max(bmin,fiber[0]);bmax=min(bmax,fiber[1])
        if bmin>bmax+1.e-10:continue
        for b in np.linspace(bmin,max(bmin,bmax),stride):
            if own:out.append((q,r,x,b,0,0));continue
            # The actual axis can be sign-changed, so the first pairing is >=0.
            for k in ([k0] if k0 is not None else [0,1]):
                for j in ([-1,0,1] if k else [0,1]):
                    if k*k/r+(j-x*k)**2/b<=q+1.e-8:
                        out.append((q,r,x,b,k,j))
    return out


def rows_at(model,slot,forms):
    if not len(forms):return np.zeros((0,len(model.labels)+1))
    q,r,x,b,k,j=np.array(forms).T
    own=slot==model.o
    vi,ve=indices()
    shift=vi+x[:,None]*ve
    t=r[:,None]*shift**2+b[:,None]*ve**2
    m=(r[:,None]*shift)**2/(q[:,None]*t) if own else (k[:,None]*vi+j[:,None]*ve)**2/(q[:,None]*t)
    area=np.sqrt(r*b)[:,None]*np.arange(1,4)
    m2=np.ones_like(area) if own else ((k*k/r+(j-k*x)**2/b)/q)[:,None]*np.ones_like(area)
    result=np.zeros((len(r),len(model.labels)+1))
    for s,g,ang,mult in [(slot,t,m,np.ones(len(vi))), (slot+2,area,m2,np.array([1,3,4]))]:
        P,ks,K=model.tables[s]
        rank=1+s//2;keys=sorted(set(ks)|set(model.physical[s].k))
        fc=np.array([float(model.physical[s].k.get(a,0)) for a in keys])
        for start in range(0,len(r),120):
            sl=slice(start,start+120)
            xx=g[sl]*rank*np.pi;ax=ang[sl]
            w=np.exp(-xx)*mult/g[sl]**(rank-1)
            am=np.stack([w*ax**i for i in range(model.S+1)],axis=1)
            pp=np.stack([xx**i for i in range(len(P))],axis=2)
            km=np.stack([sj(a,xx) for a in keys],axis=2)
            coef=(am@pp).swapaxes(1,2).reshape(len(xx),-1)@P.reshape((len(P)*(model.S+1),-1))
            if ks:
                kg=km[:,:,[keys.index(h) for h in ks]]
                coef+=(am@kg).swapaxes(1,2).reshape(len(xx),-1)@K.reshape(len(ks)*(model.S+1),-1)
            result[sl,:-1]=-coef
            if s>=2:result[sl,:-1]+=vec[sl,:-1]
            result[sl,-1]=np.einsum('ij,ijk,k->i',w,km,fc)
            if s>=2:result[sl,-1]+=vec[sl,-1]
        if s<2:vec=result.copy()
    return result


def datasets(model,lo,hi,n,fine,k0=None,binner=None):
    # Use the same q-interval for both geometric minima. In the proposal their
    # q variables may vary independently; that relaxation remains a lower bound.
    sets=[[],[]]
    for q in np.linspace(model.lo,model.hi,n):
        sets[0].extend(geometries(q,q,True,fine,fiber=binner))
        for r in np.linspace(lo,hi,n):sets[1].extend(geometries(q,r,False,fine,k0))
    return [rows_at(model,s,X) for s,X in zip([model.o,1-model.o],sets)]


def fit_sections(model,sets,goal,step,angular):
    nc=len(model.labels);stages=[Stage(model,s,step,angular,94,[]) for s in range(4)]
    off=np.cumsum([0]+[len(s.keys) for s in stages]);nk=off[-1]
    nv=nc+nk+2
    def pad(a,s=0,ker=None):
        z=np.zeros((len(a),nv));z[:,:nc]=a
        if ker is not None:z[:,nc+off[s]:nc+off[s+1]]=ker
        return z
    base=[];rhs=[]
    for i,g in enumerate(stages):
        base.append(pad(g.tail));rhs.extend(np.full(len(g.tail),-3.e-11))
        for j,W in enumerate(g.kerrows):
            for sign in [-1,1]:
                a=pad(sign*W);a[:,nc+off[i]+j]=-1
                base.append(a);rhs.extend(np.full(len(a),sign*g.physical[j]))
    if goal is not None:
        v=pad(-model.rhs_float[None]);v[0,-2:]=-1
        base.append(v);rhs.append(float(model.base.mid())-goal)
    A=np.vstack(base);b=np.array(rhs)
    active=[set(range(0,g.rows,max(1,g.rows//170))) for g in stages]
    marks=[set(range(0,len(z),max(1,len(z)//35))) for z in sets]
    bd=[(-15000.,15000.)]*(nc-3)+[(0.,15000.)]*3+[(0,None)]*nk+[(None,None)]*2
    cost=np.r_[-model.rhs_float,np.full(nk,1.e-6),-np.ones(2)]
    if goal is not None:
        cost=np.r_[np.zeros(nc),np.full(nk,1.e-5),np.zeros(2),np.ones(nc)]
        bd+= [(0,None)]*nc
        eye=sparse.eye(nc);zero=sparse.csr_matrix((nc,nk+2))
        extra=sparse.vstack([sparse.hstack([eye,zero,-eye]),sparse.hstack([-eye,zero,-eye])])
    for it in range(100):
        mats=[A];bs=[b]
        for i,(g,ix) in enumerate(zip(stages,active)):
            rr,k,t=g.get(np.array(sorted(ix)));mats.append(pad(rr,i,k));bs.append(t)
        for s,(z,ix) in enumerate(zip(sets,marks)):
            vals=z[sorted(ix)];a=pad(-vals[:,:-1]);a[:,nc+nk+s]=1.
            mats.append(a);bs.append(vals[:,-1])
        M=sparse.csr_matrix(np.vstack(mats));d=np.concatenate(bs)
        if goal is not None:
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((M.shape[0],nc))]),extra],format='csr');d=np.r_[d,np.zeros(2*nc)]
        lp=linprog(cost,A_ub=M,b_ub=d,bounds=bd,method='highs',
                   options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
        if not lp.success:return dict(error=lp.message,it=it)
        co=lp.x[:nc];changes=0;worst=0.
        for s,g in enumerate(stages):
            gap=g.losses(co,lp.x[nc+off[s]:nc+off[s+1]])
            worst=max(worst,gap.max())
            K=260;h=(len(gap)+K-1)//K
            z=np.pad(gap,(0,h*K-len(gap)),constant_values=-np.inf).reshape(h,K)
            idx=z.argmax(axis=1)+K*np.arange(h);idx=idx[gap[idx]>1.e-10]
            pre=len(active[s]);active[s].update(map(int,idx));changes+=len(active[s])-pre
        values=[];worstmarks=[]
        for s,(z,sel) in enumerate(zip(sets,marks)):
            v=z[:,-1]+z[:,:-1]@co;values.append(v.min());worstmarks.append(int(v.argmin()))
            if v.min()<lp.x[nc+nk+s]-1.e-9:
                pre=len(sel);sel.update(map(int,np.argsort(v)[:8]));changes+=len(sel)-pre
        if not changes:
            break
    return dict(proposal=float(model.base.mid())+model.rhs_float@co+sum(values),coeff=co.tolist(),it=it,
                worst=worst,sector_min=values,marks=worstmarks)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('obj');a.add_argument('o',type=int)
    a.add_argument('q',type=float);a.add_argument('r',type=float);a.add_argument('--width',type=float,default=0.)
    a.add_argument('--degree',type=int,default=9);a.add_argument('--order',type=int,default=4);a.add_argument('--mixed',type=int,default=5)
    a.add_argument('--stride',type=int,default=7);a.add_argument('--samples',type=int,default=2);a.add_argument('--angular',type=int,default=6)
    a.add_argument('--k0',type=int);a.add_argument('--goal',type=float);a.add_argument('--step',type=float,default=.4);a.add_argument('--out',type=Path)
    args=a.parse_args();at=perf_counter();M=Polar(args.obj,args.o,args.q,args.q+args.width,args.r,args.degree,args.order,args.mixed)
    tensors=datasets(M,args.r,args.r+args.width,args.samples,args.stride,args.k0)
    z=fit_sections(M,tensors,args.goal,args.step,args.angular)
    z.update(q=args.q,r=args.r,width=args.width,side=args.o,objective=args.obj,degree=args.degree,order=args.order,
             mixed=args.mixed,k0=args.k0,seconds=perf_counter()-at)
    if args.out:args.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'})
