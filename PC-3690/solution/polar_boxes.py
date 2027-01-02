"""Fit marked heat identities on closed radial cells using tensor Bernstein controls."""
import argparse
import json
from fractions import Fraction
from math import comb, ceil
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from paired_polar import controls
from polar_heat import Polar, DATA
from spectral_bound import sj


def angular_domains(model, slot, left, right):
    """Relax all allowed projection values over one radial cell, for the fit."""
    rank = 1 + slot // 2
    tl, th = np.array([left, right]) / (rank * np.pi)
    if slot % 2 != model.o:
        if rank == 1:
            return [(j*j/(model.hi*th), min(1., j*j/(model.lo*tl)))
                    for j in range(int(np.sqrt(model.hi*th) + 2.e-12) + 1)
                    if j*j <= model.hi*th]
        lower = model.other / (model.hi * th**2)
        return [(0., 0.)] + ([(lower, 1.)] if lower <= 1 else [])
    if rank == 2:
        upper = 1 - model.areas[1-model.o]**2/(model.hi*th**2)
        return [(1., 1.)] + ([(0., upper)] if upper >= 0 else [])
    upper = min(1., 1 - model.areas[model.o]**2/(model.hi*th))
    ratios = [tl/model.hi, th/model.lo]
    for j in range(1, 5):
        upper = min(upper, max((u+j*j-1)**2/(4*j*j*u) for u in ratios))
    return ([(0., upper)] if upper >= 0 else []) + ([(1., 1.)] if th>=16*model.lo else [])


def radial_conversion(l, h, degree):
    """Bernstein coefficients of each power of x on [l,h], including degree elevation."""
    c = np.zeros((len(l), degree+1, degree+1))
    for i in range(degree+1):
        for k in range(degree+1):
            for n in range(min(i,k)+1):
                c[:,i,k] += (comb(k,n)*comb(i,n)/comb(degree,n))*(h-l)**n*l**(k-n)
    return c


def angle_controls(domains, d, sub):
    ids=[]; coeff=[]
    for i,dd in enumerate(domains):
        for l,h in dd:
            num=max(1,ceil((h-l)*sub))
            vals=controls(np.array([l]),np.array([h]),d,num)[0]
            if l==h:vals=vals[:1]
            ids.extend([i]*len(vals));coeff.extend(vals)
    return np.array(ids,dtype=int),np.array(coeff)


class Stage:
    def __init__(self, model, s, step, sub, T, splits):
        self.slot=s
        P,keys0,K0=model.tables[s]
        self.keys=sorted(set(keys0)|set(model.physical[s].k))
        d=model.S;degree=len(P)-1
        src=np.zeros((len(self.keys),d+1,len(model.labels)))
        for j,raw in zip(keys0,K0):src[self.keys.index(j)]=raw
        phys=np.array([float(model.physical[s].k.get(j,0)) for j in self.keys])
        rank=1+s//2
        start=rank*np.pi*(model.floors[s] if rank==1 else model.areas[s%2])
        # Discontinuities in discrete projection counts get separate cells.
        breaks=[np.pi*j*j/model.hi for j in range(1,12)] if rank==1 and s!=model.o else []
        if rank==1 and s==model.o:breaks.append(16*np.pi*model.lo)
        if rank==2 and s%2!=model.o:breaks.append(2*np.pi*np.sqrt(model.other/model.hi))
        pivot=4*model.degree+21
        edges=np.unique(np.r_[start,np.arange(start,pivot,step),pivot,np.arange(pivot,T,2*step),T,
                              [z for z in breaks+list(splits) if start<z<T]])
        self.l,self.h=edges[:-1],edges[1:]
        self.xnodes=degree+1
        ids,vals=angle_controls([angular_domains(model,s,l,h) for l,h in zip(self.l,self.h)],d,sub)
        self.ids,self.w=ids,vals
        trans=radial_conversion(self.l,self.h,degree)
        R=trans@P.reshape(degree+1,-1)
        sh=(len(self.l),degree+1,d+1,len(model.labels))
        R=R.reshape(sh)
        frac=np.arange(degree+1)/degree
        left=np.array([sj(j,self.l) for j in self.keys]).T
        right=np.array([sj(j,self.h) for j in self.keys]).T
        ker=left[:,None,:]+frac[None,:,None]*(right-left)[:,None,:]
        self.f=ker@phys
        if self.keys:R+=(ker@src.reshape(len(self.keys),-1)).reshape(sh)
        norm=np.maximum(1.,np.max(np.abs(R).sum(axis=2),axis=2))
        self.R=R/norm[:,:,None,None]
        first=(1+left*np.array(self.keys))/self.l[:,None]
        second=(1+first*(np.array(self.keys)+1))/self.l[:,None]
        curv=second-2*first+left
        assert (curv>0).all()
        self.eps=(curv*(self.h-self.l)[:,None]**2/8)[:,None,:]/norm[:,:,None]
        self.f=(self.f-.025/(1+self.l[:,None]))/norm-3.e-10
        self.kernel,self.physical=src,phys
        _,ang=angle_controls([[(0.,1.)]],d,10)
        lens=np.arange(1,degree+1)
        mat=np.array([[comb(k,i)*float(T)**(k-i) if k>=i else 0. for k in range(degree+1)] for i in lens])
        translated=(mat@P.reshape(degree+1,-1)).reshape(-1,d+1,len(model.labels))
        rows=np.einsum('ba,ian->ibn',ang,translated).reshape(-1,len(model.labels))
        norm=abs(rows).max(axis=1);keep=norm>1.e-14
        self.tail=rows[keep]/norm[keep,None]
        self.kerrows=np.einsum('sa,jan->jsn',ang,src)
        self.rows=len(ids)*self.xnodes

    def get(self, selected):
        kk,ix=np.divmod(selected,self.xnodes)
        cell=self.ids[kk]
        rr=np.einsum('ba,ban->bn',self.w[kk],self.R[cell,ix])
        return rr,self.eps[cell,ix],self.f[cell,ix]

    def losses(self,co,kbounds):
        by=self.R@co
        v=np.einsum('ba,bia->bi',self.w,by[self.ids])
        return (v+(self.eps@kbounds-self.f)[self.ids]).ravel()


def fit(model, goal, step=.35, sub=6, T=90, splits=None, known_rows=None):
    stages=[Stage(model,s,step,sub,T,(splits or {}).get(s,[])) for s in range(4)]
    nc=len(model.labels);nk=sum(len(s.keys) for s in stages);nv=nc+nk
    offsets=np.cumsum([0]+[len(s.keys) for s in stages])
    bounded=[]
    def pad(a, ofs, b):
        out=np.zeros((len(a),nv));out[:,:nc]=a
        if b is not None:out[:,nc+offsets[ofs]:nc+offsets[ofs+1]]=b
        return out
    for s,g in enumerate(stages):
        bounded.append((pad(g.tail,s,None),np.full(len(g.tail),-3.e-11)))
        for j,ww in enumerate(g.kerrows):
            for sign in (-1,1):
                mat=pad(sign*ww,s,None);mat[:,nc+offsets[s]+j]=-1.
                bounded.append((mat,np.full(len(mat),sign*g.physical[j])))
    vcs=([model.known(q) for q in np.linspace(model.lo,model.hi,13)]
         if known_rows is None else known_rows)
    bounded.append((pad(np.stack([-u for u,f in vcs]),0,None),np.array([f-goal for u,f in vcs])))
    base=np.vstack([x for x,y in bounded]);bb=np.concatenate([y for x,y in bounded])
    active=[set(range(0,g.rows,max(1,g.rows//210))) for g in stages]
    eye=sparse.eye(nc,format='csr');zero=sparse.csr_matrix((nc,nk))
    absrows=sparse.vstack([sparse.hstack([eye,zero,-eye]),sparse.hstack([-eye,zero,-eye])],format='csr')
    for it in range(100):
        mats=[base];bs=[bb]
        for s,(g,ii) in enumerate(zip(stages,active)):
            a,k,b=g.get(np.array(sorted(ii)))
            mats.append(pad(a,s,k));bs.append(b)
        a=np.vstack(mats);b=np.concatenate(bs)
        A=sparse.vstack([sparse.hstack([a,sparse.csr_matrix((len(a),nc))]),absrows],format='csr')
        z=linprog(np.r_[np.zeros(nc),np.full(nk,1.e-5),np.ones(nc)],A_ub=A,b_ub=np.r_[b,np.zeros(2*nc)],
                  bounds=[(-2.e4,2.e4)]*(nc-3)+[(0,2.e4)]*3+[(0,None)]*(nk+nc),method='highs',
                  options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
        if not z.success:return dict(error=z.message,iteration=it,rows=len(a))
        co=z.x[:nc];kb=z.x[nc:nv];worst=0.;changes=0
        for s,g in enumerate(stages):
            gap=g.losses(co,kb[offsets[s]:offsets[s+1]]);worst=max(worst,gap.max())
            # Add the largest violation in every block of adjacent angular/radial controls.
            size=300;n=(len(gap)+size-1)//size
            mx=np.pad(gap,(0,n*size-len(gap)),constant_values=-np.inf).reshape(n,size)
            ix=mx.argmax(axis=1)+size*np.arange(n)
            ix=ix[gap[ix]>8.e-11]
            before=len(active[s]);active[s].update(map(int,ix));changes+=len(active[s])-before
        if worst<=1.4e-10 or changes==0:break
    return dict(obj=model.obj,orientation=model.o,lo=model.lo,hi=model.hi,other=model.other,degree=model.degree,order=model.order,
                mixed=model.mixed,coeff=co.tolist(),proposal=min(u@co+f for u,f in vcs),L1=sum(abs(co)),boxes=[len(s.l) for s in stages],
                controls=sum(s.rows for s in stages),rows=len(a),exchange=it,worst=worst)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj');p.add_argument('side',type=int);p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--other',type=float);p.add_argument('--goal',type=float,required=True);p.add_argument('--degree',type=int,default=11)
    p.add_argument('--order',type=int,default=6);p.add_argument('--mixed',type=int,default=7);p.add_argument('--step',type=float,default=.35)
    p.add_argument('--sub',type=int,default=7);p.add_argument('--out',type=Path);a=p.parse_args();start=perf_counter()
    m=Polar(a.obj,a.side,a.lo,a.hi,a.other or a.lo,a.degree,a.order,a.mixed);z=fit(m,a.goal,a.step,a.sub)
    z['seconds']=perf_counter()-start
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'},flush=True)
