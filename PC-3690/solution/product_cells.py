"""High-product global-minimizer exclusion pilots in the two physical polytopes."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
import sympy as sp

from certify import lattices
from flat_support import DATA,REF
from relative_lp import Dcenters,table_support,CONST

PA=list(combinations(range(5),2));I0=np.array([a for a,b in PA]);I1=np.array([b for a,b in PA])
signs=np.array([s+(1,) for s in product((-1,1),repeat=4)])
Dfac=np.array([-s[I0]*s[I1] for s in signs],int)
FAC=np.vstack([Dfac,np.eye(10,dtype=int),-np.eye(10,dtype=int)])
LO=1.414125


@lru_cache(128)
def sign_orbits():
    pat=np.ones(10,dtype=int)
    index={v:i for i,v in enumerate(PA)}
    actions=np.array([[index[tuple(sorted((p[a],p[b])))] for a,b in PA] for p in permutations(range(5))])
    allsign=set(product((-1,1),repeat=10));out=[]
    while allsign:
        v=np.array(min(allsign));out.append(tuple(map(int,v)))
        for w in v[actions]:
            for s in signs:allsign.discard(tuple(w*s[I0]*s[I1]))
    return out


@lru_cache(280000)
def rank_facet(keys):
    # Only proposals use floating rank; certificate reconstruction uses rational rank.
    return len(keys)>=9 and np.linalg.matrix_rank(FAC[list(keys)])>=9


def cut(V,b,j,x,side):
    # FAC u <= b. side=1 retains u_j<=x, side=-1 retains u_j>=x.
    a=side*(V[:,j]-x);inside=a<=1e-11;keep=V[inside]
    if inside.all():return V,b
    if not inside.any():return np.empty((0,10)),b
    on=abs(V@FAC.T-b)<1.e-10
    new=[]
    for i in np.flatnonzero(a< -1.e-11):
        candidates=np.flatnonzero((a>1.e-11)&((on&on[i]).sum(axis=1)>=9))
        for k in candidates:
            if not rank_facet(tuple(np.flatnonzero(on[i]&on[k]))):continue
            t=a[i]/(a[i]-a[k]);v=V[i]+t*(V[k]-V[i]);v[j]=x
            new.append(v)
    if new:keep=np.vstack([keep,new])
    # Intersections of full edges are distinct, up to ties at old vertices.
    b=b.copy();b[16+(0 if side==1 else 10)+j]=min(b[16+(0 if side==1 else 10)+j],side*x)
    return keep,b


def sign_poly(pattern):
    V=np.array([x[I0,I1] for x,r,name in Dcenters()[1:]])
    # A benign loose initial coordinate bound avoids changing the list of full edges.
    b=np.r_[np.full(16,.5),np.ones(20)]
    if pattern is not None:
        for j,s in enumerate(pattern):V,b=cut(V,b,j,0.,-s)
    return V,b


def triangle_vars():
    basis=[np.full(6,2/3),np.r_[.25,np.full(5,.75)]]
    for k in range(2,6):basis.append(np.r_[np.full(k,.5),np.full(6-k,(4-k/2)/(6-k))])
    return np.array(basis)


class Region:
    def __init__(self,label,pmin,qcap=LO):
        self.label=label;self.p=pmin;self.ql=pmin/qcap;self.qh=qcap
        l=lattices()
        if label=='D':
            self.K=np.eye(5);self.B=np.array(l['D5'],float)
            self.dmax=5*(2-pmin)/pmin;self.dep=5
            self.centre=Dcenters()
        else:
            self.K=np.array(l['A5'],float);self.B=np.array(l['A5plus2'],float)/3
            self.dmax=10*(2-pmin)/pmin;self.dep=10
            self.trip=np.array([[(.5 if i in s else -.5) for i in range(6)] for s in combinations(range(6),3) if 0 in s])
            self.baseK=self.K.T@self.K
            self.lin=self.trip@self.K
            v=triangle_vars()
            self.centre=[(self.K.T@(w[:,None]*self.K),.5 if j<2 else 9/16,t) for j,w,t in
                         [(0,v[0],'Adual'),(1,v[1],'A'),(5,v[5],'D')]]
        self.dm=self.K.T@self.B
        self.pm=np.linalg.inv(self.dm).T
        # Integral charges are used here as witnesses of the two systole floors.
        co=np.array([v for v in product(range(-3,4),repeat=5) if any(v) and next(x for x in v if x)!=-1 and next(x for x in v if x)>0])
        av=co@self.pm.T;sv=co@self.dm.T
        ref=self.K.T@self.K
        self.av=av[np.einsum('ai,ij,aj->a',av,ref,av)<3.7]
        self.sv=sv[np.einsum('ai,ij,aj->a',sv,np.linalg.inv(ref),sv)<5.1]
        self.supp=[]

    def physical(self,ms,ds):
        if self.label=='D':
            M=np.tile(np.eye(5),(len(ms),1,1));M[:,I0,I1]=ms;M[:,I1,I0]=ms
            D=np.array([np.diag(d) for d in ds])
            s=ds.sum(axis=1)
            V=(1+s[:,None,None,None])*M[None]+(D-s[:,None,None]*np.eye(5))[:,None]
        else:
            M=np.array([self.K.T@(a[:,None]*self.K) for a in ms]);s=ds.sum(axis=1)
            C=np.array([(self.lin.T*d)@self.lin/2 for d in ds])-s[:,None,None]*.75*self.baseK
            V=(1+s[:,None,None,None])*M[None]+C[:,None]
        V=V.reshape(-1,5,5);assert np.linalg.eigvalsh(V).min()>.005
        return V,np.linalg.inv(V)

    def support(self,A,S,objective):
        c=CONST.copy();U=np.zeros_like(A);W=np.zeros_like(S)
        for du,(z,F,fac) in enumerate([(A,self.pm,self.qh),(S,self.dm,1/self.ql)]):
            h=(F.T@z@F)*fac
            for p in (1,2):
                v,m=table_support(h,du+2*(p-1),p);c+=v
                (W if du else U)[:]+=fac*(F@m[objective]@F.T)
        return U,W,c[objective]

    def rows(self,Vs,Ks,which,extras):
        tags=[];raw=[]
        def put(name,vec):
            v=np.atleast_2d(vec)
            raw.extend(v);tags.extend((name,k) for k in range(len(v)))
        av,sv=self.av,self.sv
        put('vector',np.einsum('ai,vij,aj->av',av,Vs,av)-1)
        put('opposite',np.einsum('ai,vij,aj->av',sv,Ks,sv)-self.p)
        # det of this metric on the chosen coordinate basis is exactly 4/q^5.
        put('det_upper',np.log(4/self.ql**5)-np.linalg.slogdet(Vs)[1])
        for c,R,t in self.centre:
            a=np.trace(Vs@np.linalg.inv(c),axis1=1,axis2=2);b=np.trace(Ks@c,axis1=1,axis2=2)
            for sc in [.94,1.,1.071]:
                put('outside_'+t,a/sc+b*sc-10-R*R)
        if self.label=='D':
            mu=4**.2
            v=np.trace(Vs,axis1=1,axis2=2)*self.qh/mu+np.trace(Ks,axis1=1,axis2=2)*mu/self.ql-10.68
            put('Dchart_shape',v)
        for tag,U,W,c in extras:
            put(tag,np.trace(Vs@U,axis1=1,axis2=2)+np.trace(Ks@W,axis1=1,axis2=2)-c)
        return np.asarray(raw),tags

    def bound(self,ms,ds,which,cuts=7,base=()):
        V,S=self.physical(ms,ds)
        extras=list(base)
        for it in range(cuts+1):
            raw,tags=self.rows(V,S,which,extras)
            # Each row must be nonnegative in the weighted mean at a competitor.
            maxes=raw.max(axis=1)
            if np.min(maxes)<-5.e-8:return True,('single',tags[np.argmin(maxes)],float(maxes.min())),extras
            sel=np.flatnonzero(raw.min(axis=1)<1.e-6)
            mat=raw[sel];scale=np.maximum(abs(mat).max(axis=1),.001)
            z=linprog(np.r_[np.zeros(len(V)),-1.],A_ub=np.column_stack([-mat/scale[:,None],np.ones(len(sel))]),
                      b_ub=np.zeros(len(sel)),A_eq=np.r_[np.ones(len(V)),0.][None],b_eq=[1.],bounds=[(0,None)]*len(V)+[(None,100.)],method='highs')
            if not z.success:return False,('solver',z.message),extras
            if z.x[-1]<-1.e-8:
                y=-z.ineqlin.marginals/scale
                used=np.flatnonzero(y>1.e-9);loss=(y[used]@mat[used]).max()
                if loss<0:return True,('mixed',float(loss),len(used)),extras
            w=z.x[:-1];A=np.einsum('a,aij->ij',w,V);K=np.einsum('a,aij->ij',w,S)
            if it==cuts:return False,('gap',z.x[-1],np.linalg.det(A),np.linalg.det(K)),extras
            added=0
            for du,h,dt in [(0,A,4/self.qh**5),(1,K,self.ql**5/4)]:
                if np.linalg.det(h)<dt*(1-1.e-7):
                    Q=np.linalg.inv(h);c=5*(dt*np.linalg.det(Q))**.2
                    extras.append(('det_lower',Q if not du else Q*0,Q if du else Q*0,c));added+=1
            if which>=0:
                U,W,c=self.support(A,K,which)
                if c-np.trace(U@A)-np.trace(W@K)>REF[which]+1.e-6:
                    extras.append(('energy',U,W,c-REF[which]));added+=1
            if not added:return False,('feasible',z.x[-1],np.linalg.det(A),np.linalg.det(K)),extras


def bisect_simplex(M):
    dist=((M[:,None]-M[None,:])**2).sum(axis=2);i,j=np.unravel_index(dist.argmax(),dist.shape)
    m=(M[i]+M[j])/2;l=M.copy();r=M.copy();l[i]=m;r[j]=m
    return l,r


def walk(label,sign,p,depth,obj,cuts,out):
    region=Region(label,p)
    ds=np.vstack([np.zeros(region.dep),np.eye(region.dep)])*region.dmax
    if label=='D':ms,b=sign_poly(None if sign<0 else sign_orbits()[sign])
    else:ms,b=triangle_vars(),None
    counts=Counter();total=0;leaves=[];first=perf_counter()
    def visit(mv,dv,rhs,code,extra):
        nonlocal total
        total+=1
        ok,details,new=region.bound(mv,dv,obj,cuts,extra)
        if ok or len(code)>=depth:
            typ=details[0] if ok else 'open';counts[typ]+=1;leaves.append((code,typ,details));return
        if region.label=='D':
            rng=mv.max(axis=0)-mv.min(axis=0);j=int(rng.argmax());width=rng[j]
        else:width=np.max(np.linalg.norm(mv[:,None]-mv[None,:],axis=2))*.7
        delta=np.max(np.linalg.norm(dv[:,None]-dv[None,:],axis=2))
        if width>=delta*.72:
            if region.label=='D':
                x=(mv[:,j].max()+mv[:,j].min())/2
                children=[(*cut(mv,rhs,j,x,k),dv) for k in (1,-1)]
            else:children=[(z,rhs,dv) for z in bisect_simplex(mv)]
        else:children=[(mv,rhs,z) for z in bisect_simplex(dv)]
        for i,(v,h,d) in enumerate(children):visit(v,d,h,code+str(i),new[-24:])
    visit(ms,ds,b,'',[])
    result=dict(label=label,sign=sign,p=p,objective=obj,cuts=cuts,max_depth=depth,nodes=total,counts=dict(counts),records=leaves,seconds=perf_counter()-first)
    if out:out.write_text(json.dumps(result,separators=(',',':'))+'\n')
    return label,sign,len(ms),total,dict(counts),round(result['seconds'],2)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('chart',choices=['D','Aext']);ap.add_argument('--sign',type=int,nargs='*')
    ap.add_argument('--p',type=float,default=1.96);ap.add_argument('--depth',type=int,default=4);ap.add_argument('--obj',type=int,default=-1)
    ap.add_argument('--cuts',type=int,default=5);ap.add_argument('--out',type=Path);a=ap.parse_args()
    for s in a.sign or (range(len(sign_orbits())) if a.chart=='D' else [-1]):
        out=a.out/f'{a.chart}_{s}_{a.p}_{a.obj}_{a.depth}.json' if a.out else None
        if a.out:a.out.mkdir(exist_ok=True)
        print(walk(a.chart,s,a.p,a.depth,a.obj,a.cuts,out),flush=True)
