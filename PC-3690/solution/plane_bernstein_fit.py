"""Propose projected-plane witnesses on radial and angular Bernstein cells."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, ceil
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from plane_angle_check import ProjectedProof,substitution
from plane_minimum import binary_shapes,ternary_shapes,pure_packet
from polar_boxes import radial_conversion
from rank23_heat import BLOCK_TRACE_ROWS, PlaneHeat
from spectral_bound import sj
from verify_spectral import A


@lru_cache(22000)
def conversion(l,h,d):
    if l==h:
        return np.array([[l**k for k in range(d+1)]])
    return np.array([[sum(comb(k,n)*comb(i,n)/comb(d,n)*l**(k-n)*(h-l)**n for n in range(min(i,k)+1))
                      for k in range(d+1)] for i in range(d+1)])


@lru_cache(55)
def coefficients(angles,tag):
    sub=substitution(angles,tag)
    na=max((i for terms in sub.values() for (i,j),v in terms),default=0)
    nb=max((j for terms in sub.values() for (i,j),v in terms),default=0)
    arr=np.zeros((na+1,nb+1,len(angles)))
    for k,key in enumerate(angles):
        for (i,j),v in sub[key]:
            arr[i,j,k]=v
    return arr


def ang_rows(angles,tag,l,h,a,b,sub):
    data=coefficients(angles,tag)
    na,nb,k=data.shape
    def parts(lo,hi,n):
        edges=np.linspace(lo,hi,1+max(1,ceil(sub*(hi-lo))))
        return np.vstack([conversion(float(l),float(h),n-1) for l,h in zip(edges,edges[1:])])
    vv=parts(l,h,na);ww=parts(a,b,nb)
    A=(vv@data.reshape(na,-1)).reshape(len(vv),nb,k)
    return (ww@A).reshape(-1,k)


class Data:
    domain=ProjectedProof.domain
    def __init__(self,o,lo,hi,q,cut):
        self.o=o
        self.lo,self.hi,self.q=[A(F(str(z))) for z in (lo,hi,q)]
        self.cut=[A(F(str(i))) for i in cut]


class Stage:
    def __init__(self,m,dom,s,step,sub,T,margin):
        p=1+s//2
        self.keys=keys=sorted(set(m.tables[s][1])|m.physical[s].k.keys())
        nc=len(m.labels);na=len(m.angles);angles=tuple(m.angles)
        P,sk,raw=m.tables[s];D=len(P)-1
        K=np.zeros((len(keys),na,nc))
        for j,k in enumerate(sk):
            K[keys.index(k)]=raw[j]
        self.physical=np.array([float(m.physical[s].k.get(k,0)) for k in keys])
        floor=float((dom.q if p==1 else dom.lo).mid())
        start=p*np.pi*floor
        if p==1:
            breaks=[float(dom.cut[0])*np.pi]
        else:
            breaks=[float(dom.cut[1])*2*np.pi,np.sqrt(float(dom.q))*2*np.pi]
            if s%2!=dom.o:
                breaks.extend(j/float(h)*2*np.pi for h in [dom.lo,dom.hi] for j in range(1,14))
        edges=np.unique(np.r_[start,np.arange(start,36.,step),36.,np.arange(36.,T,2*step),T,
                              [z for z in breaks if start<z<T]])
        l,h=edges[:-1],edges[1:];self.l=l
        trans=radial_conversion(l,h,D)
        poly=(trans@P.reshape(len(P),-1)).reshape(len(l),D+1,na,nc)
        left=np.array([sj(k,l) for k in keys]).reshape(len(keys),len(l)).T
        right=np.array([sj(k,h) for k in keys]).reshape(len(keys),len(h)).T
        part=np.arange(D+1)/D
        ker=left[:,None]+part[None,:,None]*(right-left)[:,None]
        if keys:
            poly+=(ker@K.reshape(len(keys),-1)).reshape(len(l),D+1,na,nc)
        absolute=np.array([2.**a for a,b in angles])
        sc=np.maximum(1.,np.einsum('ijak,a->ijk',abs(poly),absolute).max(axis=2))
        self.R=poly/sc[:,:,None,None]
        a1=(1+left*np.array(keys))/l[:,None]
        a2=(1+a1*(np.array(keys)+1))/l[:,None]
        self.curv=((a2-2*a1+left)*(h-l)[:,None]**2/8)[:,None,:]/sc[:,:,None]
        self.f=(ker@self.physical-margin/(1+l[:,None]))/sc-1.e-10
        self.D=D+1;arr=[];ids=[]
        for i,(a,b) in enumerate(zip(l,h)):
            if a>=36.:
                tags=[('vector',0.,1.,0.,0.)] if p==1 else [('full_out',0.,1.,0.,1.)]
            else:
                tags=dom.domain(s,float(a),float(b))
            for tag,ra,rb,ha,hb in tags:
                block=ang_rows(angles,tag,ra,rb,ha,hb,sub)
                arr.append(block);ids.extend([i]*len(block))
        self.ids=np.array(ids,int);self.W=np.vstack(arr);self.count=len(self.ids)*self.D
        full=ang_rows(angles,'vector',0.,1.,0.,0.,3) if p==1 else ang_rows(angles,'full_out',0.,1.,0.,1.,3)
        self.krows=np.einsum('wa,jab->jwb',full,K)

    def take(self,ids):
        w,j=np.divmod(ids,self.D);i=self.ids[w]
        return np.einsum('ba,ban->bn',self.W[w],self.R[i,j]),self.curv[i,j],self.f[i,j]

    def losses(self,c,ks):
        a=self.R@c
        out=[]
        for st in range(0,len(self.ids),6000):
            v=self.ids[st:st+6000]
            out.append(np.einsum('ba,bja->bj',self.W[st:st+6000],a[v])+((self.curv@ks)-self.f)[v])
        return np.vstack(out).ravel()


def fit(z,n,step,sub,T,margin,goal):
    m=PlaneHeat(z['objective'],z['degree'],z['order'],z['mixed'],
                trace_order=z.get('trace_order',-1))
    m.base*=z['sign'];m.physical=[r.scale(z['sign']) for r in m.physical]
    o,lo,hi,q=z['orientation'],z['lo'],z['hi'],z['q']
    cuts=z['cutv'],z['cutp'];dom=Data(o,lo,hi,q,cuts)
    stages=[Stage(m,dom,s,step,sub,T,margin) for s in range(4)]
    groups=[[],[]]
    for A0 in np.unique(np.linspace(lo,hi,4)):
        for k,gen in enumerate((binary_shapes(A0,q,n+2),ternary_shapes(A0,q,n))):
            groups[k].extend(pure_packet(m,o,g,k==0,*cuts) for g in gen)
    if not all(groups):
        return dict(error='empty sample',counts=list(map(len,groups)))
    groups=list(map(np.array,groups))
    nc=len(m.labels);off=np.cumsum([nc]+[len(v.keys) for v in stages]);last_kernel=off[-1]
    lifted=[]
    if z.get('mixed_lifts',False):
        from local_plane_lifts import families, sample_rows
        lifted=sample_rows(m,families(z))
    nk=last_kernel+len(lifted)
    nv=nk+2
    def fill(mat):
        b=np.zeros((len(mat),nv));b[:,:nc]=mat
        return b
    base=[];bs=[]
    for i,(model,delta,value) in enumerate(lifted):
        b=fill(model);b[:,last_kernel+i]=delta
        base.append(b);bs.append(value)
    separate = z.get('block_trace', False)
    if separate:
        restriction = np.zeros((4, nv))
        restriction[:, m.hessian] = -np.array(BLOCK_TRACE_ROWS, dtype=float).T
        base.append(restriction)
        bs.append(np.full(4, -1.e-6))
    for s,stage in enumerate(stages):
        for j,g in enumerate(stage.krows):
            for sig in [-1,1]:
                b=fill(sig*g);b[:,off[s]+j]=-1.
                base.append(b);bs.append(np.full(len(b),sig*stage.physical[j]))
    right=np.r_[m.rhs,np.zeros(last_kernel-nc),np.ones(len(lifted)),1.,1.]
    if goal is not None:
        base.append(-right[None]);bs.append([float(m.base.mid())-goal])
    base=np.vstack(base);bs=np.concatenate(bs)
    active=[set(range(0,v.count,max(1,v.count//180))) for v in stages]
    marks=[set(range(0,len(g),max(1,len(g)//45))) for g in groups]
    bd=[(0 if j in m.hessian and not separate else -20000.,20000.) for j in range(nc)]+[(0,1.e6)]*(nk-nc)+[(None,None)]*2
    eye=sparse.eye(nc);zero=sparse.csr_matrix((nc,nv-nc))
    extra=sparse.vstack([sparse.hstack([eye,zero,-eye]),sparse.hstack([-eye,zero,-eye])])
    for it in range(90):
        mats=[base];rhs=[bs]
        for s,(stage,idx) in enumerate(zip(stages,active)):
            G,K,v=stage.take(np.array(sorted(idx),int));B=fill(G);B[:,off[s]:off[s+1]]=K
            mats.append(B);rhs.append(v)
        for i,(G,idx) in enumerate(zip(groups,marks)):
            gg=G[sorted(idx)];b=fill(-gg[:,:-1]);b[:,nk+i]=1;mats.append(b);rhs.append(gg[:,-1])
        M=sparse.csr_matrix(np.vstack(mats));b=np.concatenate(rhs)
        if goal is None:
            c=-right;limits=bd
        else:
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((M.shape[0],nc))]),extra])
            c=np.r_[np.zeros(nc),np.full(nk-nc,1.e-6),0.,0.,np.ones(nc)]
            b=np.r_[b,np.zeros(2*nc)];limits=bd+[(0,None)]*nc
        sol=linprog(c,A_ub=M,b_ub=b,bounds=limits,method='highs',
                    options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
        if not sol.success:
            return dict(error=sol.message,iteration=it)
        co=sol.x[:nc];changes=0;worst=0.
        for s,st in enumerate(stages):
            gap=st.losses(co,sol.x[off[s]:off[s+1]])
            size=max(180,ceil(len(gap)/500))
            f=np.pad(gap,(0,(-len(gap))%size),constant_values=-np.inf).reshape(-1,size)
            j=f.argmax(axis=1)+size*np.arange(len(f));j=j[gap[j]>2.e-9]
            old=len(active[s]);active[s].update(map(int,j));changes+=len(active[s])-old
            worst=max(worst,np.max(gap))
        for i,g in enumerate(groups):
            gap=sol.x[nk+i]-g[:,-1]-g[:,:-1]@co;iv=np.argsort(gap)[-14:]
            old=len(marks[i]);marks[i].update(map(int,iv[gap[iv]>2.e-9]));changes+=len(marks[i])-old
            worst=max(worst,np.max(gap))
        if changes==0:
            break
    result=dict(coeff=co.tolist(),parts=sol.x[nk:nv].tolist(),proposal=float(m.base.mid())+right@sol.x[:nv],
                worst=worst,iteration=it,controls=[s.count for s in stages],counts=[len(g) for g in groups])
    if lifted:result['lifts']=sol.x[last_kernel:nk].tolist()
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('objective');ap.add_argument('side',type=int);ap.add_argument('lo',type=float);ap.add_argument('hi',type=float)
    ap.add_argument('q',type=float);ap.add_argument('--sign',type=int,default=1)
    ap.add_argument('--degree',type=int,default=7);ap.add_argument('--order',type=int,default=3);ap.add_argument('--mixed',type=int,default=4)
    ap.add_argument('--grid',type=int,default=4);ap.add_argument('--step',type=float,default=.34);ap.add_argument('--sub',type=int,default=2)
    ap.add_argument('--T',type=int,default=72);ap.add_argument('--margin',type=float,default=.025)
    ap.add_argument('--goal',type=float);ap.add_argument('--out',type=Path)
    a=ap.parse_args();t=perf_counter()
    z=dict(objective=a.objective,orientation=a.side,lo=a.lo,hi=a.hi,q=a.q,sign=a.sign,degree=a.degree,
           order=a.order,mixed=a.mixed,cutv=4.,cutp=2.6)
    z.update(fit(z,a.grid,a.step,a.sub,a.T,a.margin,a.goal))
    z['seconds']=perf_counter()-t
    if a.out:
        a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'})
