"""Four compulsory primitive charge measures for a rank-five perfect chart and shortest flag."""
import argparse,json
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from scipy import sparse
from scipy.optimize import linprog
from flint import arb_mat

from ambient import am
from box_charges import enumerate_box
from cone_flags import skeleton
from cone_marks import Domain, canonical, chart
from ewald import PAIRS, compound
from flat_support import DATA
from graph_marks import radial_features
from polar_boxes import Stage
from polar_heat import Polar


def crisp(x):
    return round(float(x),6)


@lru_cache(None)
def charges(name,cutv,cutp):
    P=chart(name)[0]
    C=np.array(P.inv(),float)*float(P.det())**.2
    result={}
    for dual in (False,True):
        R=np.linalg.inv(C) if dual else C
        U,data=enumerate_box(arb_mat(R.tolist()),cutv+.1,cutp+.1)
        for k,(z,weights) in enumerate(data):
            find=np.gcd.reduce(abs(z),axis=1)==1
            assert (weights[find]==1).all()
            A=compound(U) if k else U
            cols=z[find]@A.T
            g=compound(R) if k else R
            lens=np.einsum('ni,ij,nj->n',cols,g,cols)
            result[dual,k]=[v for v,h in zip(cols,lens) if h<(cutp**2 if k else cutv)+1.e-7]
    return C,result


def plane(z):
    D=np.zeros((5,5))
    D[PAIRS[:,0],PAIRS[:,1]]=z
    return D-D.T


def reference_frame(z,p,C,complement):
    B=(z[:,None] if p==1 else plane(z))
    if p==2:
        i,j=PAIRS[np.flatnonzero(z)[0]]
        B=B[:,[i,j]]
    K=np.linalg.inv(C)
    M=K if complement else C
    length=float(z@(M if p==1 else compound(M))@z)
    block=B.T@M@B
    U=B@np.linalg.solve(block,B.T)
    if complement:
        U=K-K@U@K
        length*=np.linalg.det(C)
    d=5-p if complement else p
    return U*length**(1/d)/d,B


def wedge_bound(w,z,p,C):
    # The complementary trace upper bound on ||w wedge z||^(2/(4-p)).
    K=np.linalg.inv(C)
    U,B=reference_frame(z,p,C,True)
    full=np.column_stack([w,B])
    if np.linalg.matrix_rank(full)<p+1:return None
    w2=w@K@w;cross=w@K@B
    orth=w2-cross@np.linalg.solve(B.T@K@B,cross)
    norm=float(z@(K if p==1 else compound(K))@z)*orth*np.linalg.det(C)
    U=K-K@full@np.linalg.solve(full.T@K@full,full.T@K)
    d=4-p
    return U*norm**(1/d)/d


def describe(z,p,dual,C,w,v):
    K=np.linalg.inv(C);U,B=reference_frame(z,p,C,dual)
    G=K if dual else C
    norm=z@(G if p==1 else compound(G))@z
    if p==1:
        j=abs(int(z@(v if dual else w)))
        same=canonical(z)==canonical(w if dual else v)
        if dual and same:return None
        lowA=1 if not dual else int(np.gcd.reduce(abs(np.array([w[i]*z[j]-w[j]*z[i] for i,j in PAIRS]))))
        signals=[U]
        if dual:
            V=wedge_bound(w,z,p,C)
            assert V is not None
            signals.append(V)
        ori=crisp(z@(G@(w if dual else v)))
        key=(p,dual,crisp(norm),j,same,lowA,abs(ori))
        return key,signals,dict(j=j,same=same,gap=lowA)
    Q=plane(z)
    if dual:
        V=wedge_bound(w,z,p,C)
        in_plane=V is None
        annih=not np.any(Q@v)
        gap=0 if in_plane else int(np.gcd.reduce(abs(np.array(
            [w[i]*Q[j,k]-w[j]*Q[i,k]+w[k]*Q[i,j] for i in range(5) for j in range(i+1,5) for k in range(j+1,5)],int))))
        signals=[U] if in_plane else [U,V]
        key=(p,dual,crisp(norm),in_plane,annih,gap,crisp(0 if V is None else np.trace(V@C)))
        return key,signals,dict(contain=in_plane,annih=annih,gap=gap)
    t=Q@w
    j=int(np.gcd.reduce(abs(t.astype(int))))
    contain=np.linalg.matrix_rank(np.column_stack([v,B]))==2
    signals=[U,np.outer(t,t)] if j else [U]
    key=(p,dual,crisp(norm),j,contain,crisp(t@C@t))
    return key,signals,dict(j=j,contain=contain)


def families(name,idx,prim,model,capv,capp,center=None):
    P,rays,w,u,acts,subs=skeleton(name,idx);v=u[subs[prim][0]];o=model.o
    D=Domain(name,idx,6.,model.lo,model.hi,model.other,v,model.qhi)
    if not D.active:return D,[]
    C,packet=charges(name,capv,capp)
    if center=='mean':
        probes=[]
        for h in [None,*np.eye(D.n),*-np.eye(D.n)]:
            x=D.feasible(h)
            if x is not None:probes.append(x)
        C=np.einsum('g,gij->ij',np.mean(probes,axis=0),D.axes)
    allf={}
    for (du,rank),vv in packet.items():
        for z in vv:
            desc=describe(z,rank+1,du,C,w,v)
            if desc is None:continue
            key,mat,info=desc
            if key not in allf:
                allf[key]=dict(key=key,p=rank+1,dual=du,slot=2*rank+(o if du else 1-o),count=0,
                               matrices=np.zeros_like(mat),individual=[],charges=[],**info)
            f=allf[key];f['count']+=1;f['matrices']+=mat
            f['individual'].append(np.einsum('ri,kij,rj->kr',rays,mat,rays));f['charges'].append(z)
    for f in allf.values():
        f['mean']=np.einsum('kab,gba->kg',f['matrices']/f['count'],D.axes)
        total=np.mean(f['individual'],axis=0)
        for j,ids in enumerate(D.groups):
            assert np.max(abs(total[:,ids]-f['mean'][:,j,None]))<1e-7
        f['upper']=np.max(np.array(f['individual']),axis=(0,2))*5/model.lo
        if not f['dual'] and f['p']==1 and f['same']:f['upper'][0]=model.qhi
    return D,list(allf.values())


def samples(m,f,rad,ang):
    p=f['p'];dual=f['dual'];k=5-p if dual else p
    o=m.o;s=f['slot']
    q=m.other;qh=m.qhi
    t0=m.floors[s%2] if p==1 else m.areas[s%2]
    if not dual and p==1:t0=max(t0,f['j']**2/m.hi)
    top=max(t0,f['upper'][0]**(k/p))
    head=min(top,5.5 if p==2 else 8.)
    ts=np.unique(np.r_[np.linspace(t0,head,rad),np.geomspace(head,top,17) if top>head else []])
    T=[];E=[];X=[]
    for r in np.unique(np.linspace(m.lo,m.hi,3)):
        for t in ts:
            l=0.;h=1.
            if p==1:
                if not dual:l=h=f['j']**2/(r*t)
                else:
                    h=min(h,1-f['gap']**2*m.areas[m.o]**2/(r*t))
                    for j in range(1,4):h=min(h,(t+(j*j-1)*r)**2/(4*j*j*r*t))
                    c0=m.flag_pair/np.sqrt(r*qh);c1=m.flag_pair/np.sqrt(r*q)
                    b0=f['j']/np.sqrt(qh*t);b1=min(1.,f['j']/np.sqrt(q*t))
                    if b0>1.+1e-10:continue
                    e=np.sqrt(max(0,1-c0*c0)*max(0,1-b0*b0))
                    l=max(0.,c0*b0-e)**2;h=min(h,(c1*b1+e)**2)
            elif dual:
                if f['contain']:l=h=1.
                else:
                    h=min(h,1-(f['gap']*m.areas[1-o])**2/(r*t*t))
                    if f['annih']:h=min(h,1-m.flag_pair**2/(r*qh))
            else:
                if f['j']==0:l=h=0.
                else:
                    l=f['j']**2*q/(r*t*t)
                    h=min(h,f['upper'][1]/(r*t*t))
                if f['contain']:l=max(l,m.flag_pair**2/(r*qh))
            if l>h+1e-8 or h<-1e-8 or l>1.+1e-8:continue
            l=min(1.,max(0,l));h=max(l,min(1.,h));ee=np.array([l]) if h-l<1.e-10 else np.linspace(l,h,ang)
            phi=[np.ones(len(ee)),np.full(len(ee),t**(p/k))]
            if len(f['mean'])>1:
                if dual:
                    phi.append(np.maximum(0,r*t**p*(1-ee))**(1/(4-p)))
                else:phi.append(r*t*t*ee)
            T.extend([t]*len(ee));E.extend(ee);X.extend(np.stack(phi,axis=1))
    if not T:return None
    F=radial_features(m,s,np.array(T),np.array(E),[1,4,9] if p==1 else [1,2,3],[1,1,1] if p==1 else [1,3,4])
    return np.asarray(X),F


def fit(name,idx,prim,obj,o,lo,hi,q,qhi,heat=9,order=4,mix=5,capv=3.2,capp=2.15,
        step=.36,rad=42,angles=6,goal=None,center=None,loops=48):
    m=Polar(obj,o,lo,hi,q,heat,order,mix);m.qhi=qhi
    D,fs=families(name,idx,prim,m,capv,capp,center)
    if not D.active:return dict(empty_domain=True)
    m.flag_pair=abs(int(D.w@D.prim))
    ss=[samples(m,f,rad,angles) for f in fs]
    if any(z is None for z in ss):return dict(empty_charge=[f['key'] for f,z in zip(fs,ss) if z is None])
    stages=[Stage(m,s,step,5,92,[]) for s in range(4)]
    nc=len(m.labels);off=np.cumsum([nc]+[len(g.keys) for g in stages]);nker=off[-1]
    free=np.cumsum([nker]+[len(f['mean'])+1 for f in fs]);nd=free[-1]
    G=np.array(D.G);rhs=np.array(D.b);n=nd+len(G)
    lowmul=np.zeros((D.n,n))
    for i,f in enumerate(fs):lowmul[:,free[i]+1:free[i+1]]=-f['count']*f['mean'].T
    lowmul[:,nd:]=G.T
    def frame(A):
        v=np.zeros((len(A),n));v[:,:nc]=A;return v
    base=[lowmul];b=[np.zeros(D.n)]
    for i,g in enumerate(stages):
        base.append(frame(g.tail));b.append(np.full(len(g.tail),-3.e-11))
        for j,t in enumerate(g.kerrows):
            for sign in (-1,1):
                row=frame(sign*t);row[:,off[i]+j]=-1;base.append(row);b.append(np.full(len(t),sign*g.physical[j]))
    cons=[]
    for r in np.unique(np.linspace(lo,hi,7)):
        rc,c=m.known(r);a=frame(-rc[None,:])[0];a[nd:]=-rhs
        a[free[:-1]]=-np.array([f['count'] for f in fs])
        cons.append((a,c))
    if goal:
        for a,c in cons:base.append(a[None,:]);b.append(np.array([c-goal]))
    A0=sparse.csr_matrix(np.vstack(base));b0=np.hstack(b)
    act=[set(range(0,g.rows,max(1,g.rows//100))) for g in stages]
    marks=[set(range(0,len(a),max(1,len(a)//11))) for a,b in ss]
    lim=[(-12000.,12000.)]*(nc-3)+[(0,12000.)]*3+[(0,None)]*(nker-nc)
    for f in fs:
        # For upper trace bounds the slope must be nonpositive. The contraction of a
        # primal plane is an exact linear norm and permits either sign.
        lim.extend([(-12.,12.),(-12.,12. if f['p']==1 and not f['dual'] else 0.)])
        if len(f['mean'])==2:lim.append((-12.,0. if f['dual'] else 12.))
    lim.extend([(0,8000.)]*len(G))
    assert len(lim)==n
    for it in range(loops):
        mats=[A0];bb=[b0]
        for i,(g,ix) in enumerate(zip(stages,act)):
            z,k,h=g.get(np.array(sorted(ix)));v=frame(z);v[:,off[i]:off[i+1]]=k
            mats.append(sparse.csr_matrix(v));bb.append(h)
        for i,((phi,V),ix) in enumerate(zip(ss,marks)):
            ids=np.array(sorted(ix));vv=V[ids];v=frame(vv[:,:-1]);v[:,free[i]:free[i+1]]=phi[ids]
            mats.append(sparse.csr_matrix(v));bb.append(vv[:,-1]-3e-7)
        M=sparse.vstack(mats,format='csr');b=np.hstack(bb)
        if goal:
            I=sparse.eye(nc);Z=sparse.csr_matrix((nc,n-nc))
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((len(b),nc))]),sparse.hstack([I,Z,-I]),sparse.hstack([-I,Z,-I])])
            b=np.r_[b,np.zeros(2*nc)];cost=np.r_[np.zeros(nc),np.full(nker-nc,1e-5),np.zeros(n-nker),np.ones(nc)]
            bounds=lim+[(0,None)]*nc
        else:
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((len(b),1))]),*[sparse.csr_matrix(np.r_[row,1][None,:]) for row,c in cons]])
            b=np.r_[b,[c for row,c in cons]];cost=np.r_[np.zeros(n),-1.];bounds=lim+[(None,None)]
        sol=linprog(cost,A_ub=M,b_ub=b,bounds=bounds,method='highs',
                    options=dict(primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8))
        if not sol.success:return dict(error=sol.message,it=it,marks=len(fs),gates=len(G))
        co=sol.x[:nc];added=0;worst=0.
        for i,g in enumerate(stages):
            gap=g.losses(co,sol.x[off[i]:off[i+1]]);m0=np.pad(gap,(0,(-len(gap))%256),constant_values=-np.inf).reshape(-1,256)
            ids=m0.argmax(axis=1)+256*np.arange(len(m0));a=len(act[i]);act[i].update(map(int,ids[gap[ids]>2e-9]));added+=len(act[i])-a
            worst=max(worst,max(gap))
        for i,((phi,V),ix) in enumerate(zip(ss,marks)):
            gap=V[:,:-1]@co+phi@sol.x[free[i]:free[i+1]]-V[:,-1]+3e-7
            ids=np.argsort(gap)[-8:];a=len(ix);ix.update(map(int,ids[gap[ids]>2e-9]));added+=len(ix)-a
            worst=max(worst,max(gap))
        if not added:break
    return dict(proposal=min(c-row@sol.x[:n] for row,c in cons),it=it,marks=len(fs),charges=[sum(f['count'] for f in fs if f['slot']==s) for s in range(4)],
                gates=len(G),worst=worst,coeff=co.tolist(),keys=[f['key'] for f in fs],
                slopes=[sol.x[free[i]+1:free[i+1]].tolist() for i in range(len(fs))])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name');p.add_argument('idx',type=int);p.add_argument('prim',type=int)
    p.add_argument('--obj',default='Wilson');p.add_argument('--side',type=int,default=1);p.add_argument('--lo',type=float,default=1.31)
    p.add_argument('--hi',type=float);p.add_argument('--q',type=float);p.add_argument('--qhi',type=float)
    for k,v in [('heat',9),('order',4),('mix',5),('rad',42),('angles',6),('loops',48)]:
        p.add_argument('--'+k,type=int,default=v)
    p.add_argument('--capv',type=float,default=3.2);p.add_argument('--capp',type=float,default=2.15)
    p.add_argument('--step',type=float,default=.36);p.add_argument('--goal',type=float);p.add_argument('--center',choices=['mean'])
    p.add_argument('--out',type=Path)
    a=p.parse_args();t=perf_counter();kw={k:v for k,v in vars(a).items() if k!='out'};kw['o']=kw.pop('side')
    kw['hi']=kw['hi'] or kw['lo'];kw['q']=kw['q'] or kw['lo'];kw['qhi']=kw['qhi'] or kw['q']
    z={**kw,**fit(**kw),'seconds':perf_counter()-t}
    names={'keys','slopes','coeff'}
    print({k:v for k,v in z.items() if k not in names},flush=True)
    if a.out:a.out.write_text(json.dumps(z,default=lambda q:float(q))+'\n')
