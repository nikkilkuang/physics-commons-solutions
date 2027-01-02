"""Projective convex-hull tests on an index-two frame simplex."""
import argparse
from itertools import combinations,product
import json
from time import perf_counter

import numpy as np
from scipy.optimize import linprog

from five_frame_cover import domain
from five_frame_trial import vertices
from flat_support import DATA,REF
from single_gram import OneMetric,normalize,packed,pack_gradient

ALPHA=4**.2
LOW=39/32
HIGH=1.414125


def frames():
    b=np.eye(5);b[:,4]=.5
    return b*4**.1


def references():
    R=normalize(np.concatenate([np.eye(5)[None],vertices()]))
    return R,np.linalg.inv(R),np.r_[np.full(41,.68),np.full(16,.25)]


def geometry(V):
    X=normalize(V);Y=np.linalg.inv(X)
    n=len(V);R,U,rs=references()
    # Rows are necessary lhs>=rhs for X=sum(lambda_i X_i), lambda_i>=0, sum<=1.
    hd=X.reshape(n,-1)@U.reshape(-1,25).T
    traces=np.r_[np.full(41,5*1.393/ALPHA),np.full(16,5.105)]
    rows=list(zip(hd.T,traces))
    rows+= [(ALPHA*X[:,0,0],LOW),(-ALPHA*X[:,0,0],-HIGH),
            (-np.trace(X,axis1=1,axis2=2),-5*(8**.2)/LOW)]
    return X,Y,rows


def inv_constraints(X,Y):
    n=len(X);R,U,d=references()
    flat=X.reshape(n,25);iy=Y.reshape(n,25)
    tr=flat@U.reshape(-1,25).T
    rv=iy@R.reshape(-1,25).T
    root=np.eye(5)
    vec=[]
    for i,j in combinations(range(5),2):
        for sign in (-1,1):vec.append(root[i]+sign*root[j])
    Z=np.array(vec)
    q=np.einsum('ki,nij,kj->nk',Z,Y,Z)/ALPHA
    return tr,rv,q,10+d


def tensor_at(X,Y,tr,rv,q,limits,B):
    inv=np.linalg.inv(B);d=np.linalg.det(B)
    # det(B)^(1/5) has a supporting hyperplane: sum lambda tr(B^-1 X_i)
    # >=5/det(B)^(1/5). Its max supplies a common upper factor for the inverse.
    rr=np.einsum('ij,nij->n',inv*d**.2,X)/5
    return (rr,1.), [(a,b) for a,b in zip((tr+max(rr)**2*rv).T,limits)]+[(a,LOW) for a in (max(rr)**2*q.T)]


def test(V,bank,rev,obj,loops=18,with_energy=True):
    X,Y,rows=geometry(V)
    tr,rv,q,limits=inv_constraints(X,Y)
    n=len(V);flat=packed(X)
    def cuts(B):
        inv=np.linalg.inv(B);d=np.linalg.det(B)
        r,local=tensor_at(X,Y,tr,rv,q,limits,B)
        rows.append(r);rows.extend(local)
        if with_energy:
            c,T=bank.tangent(B,rev,obj)
            rows.append((flat@pack_gradient(T),c-REF[obj]))
        # Complementary fourth roots of dual vector lengths are concave.
        for i,j in combinations(range(5),2):
            for sign in (-1,1):
                v=np.eye(5)[i]+sign*np.eye(5)[j]
                y=inv@v;val=v@y
                T=(d*val/ALPHA)**.25*(inv-np.outer(y,y)/val)/4
                rows.append((flat@pack_gradient(T),LOW**.25))
        # The opposite trace floors also have concave fourth roots.
        R,U,s=references()
        ys=np.einsum('ij,kij->k',inv,R)
        grads=(d*ys)**.25
        pp=grads[:,None,None]/4*(inv[None]-inv@R@inv/ys[:,None,None])
        tgt=np.r_[np.full(41,5*1.393/ALPHA),np.full(16,5.105)]**.25
        rows.extend(zip((flat@pack_gradient(pp).T).T,tgt))
    cuts(normalize(V.mean(axis=0)));hist=[]
    for it in range(loops):
        A=np.stack([r[0] for r in rows]);b=np.array([r[1] for r in rows])
        mag=np.maximum(np.max(np.abs(A),axis=1),.1)
        # Minimize the maximum scaled violation.
        C=np.r_[np.column_stack((-A/mag[:,None],-np.ones(len(A)))),[np.r_[np.ones(n),0.]]]
        res=linprog(np.r_[np.zeros(n),1.],A_ub=C,b_ub=np.r_[-b/mag,1.],bounds=[(0,1)]*n+[(None,None)],method='highs')
        assert res.success
        lam=res.x[:-1];B=np.einsum('k,kij->ij',lam,X)
        hist.append([float(res.fun),float(np.linalg.det(B)),float(lam.sum())])
        if res.fun>1.e-8:break
        if len(hist)>1 and abs(hist[-2][0]-hist[-1][0])<5.e-9:break
        cuts(B)
    return res.fun,lam,hist


def run(index,prism,rev,obj,cap,loops):
    base=domain(index,prism);start=perf_counter()
    bank=OneMetric(frames(),[base.mean(axis=0),np.eye(5)],8.,3.6)
    todo=[(base,0)];closed=0;maxd=0;tests=0;small=1.;last=None
    while todo and tests<cap:
        V,depth=todo.pop();tests+=1;maxd=max(depth,maxd)
        margin,w,history=test(V,bank,rev,obj,loops)
        if tests==1:print('root',index,prism,history,flush=True)
        if margin>1.e-8:closed+=1;small=min(small,margin);continue
        # Bisect an edge strongly represented in the relaxed inverse/determinant gap.
        T=normalize(V);g=np.linalg.inv(T);s=(T.reshape(-1,25)@g.reshape(-1,25).T)-5
        d=(s+s.T)*(.04+np.sqrt(w[:,None]*w[None,:]))
        i,j=np.unravel_index(d.argmax(),d.shape)
        if i==j:raise ValueError('no edge')
        mid=(V[i]+V[j])/2;L=V.copy();H=V.copy();L[i]=mid;H[j]=mid
        todo.extend([(L,depth+1),(H,depth+1)])
        last=[depth,margin,history]
    return dict(index=index,prism=prism,rev=rev,obj=obj,nodes=tests,closed=closed,pending=len(todo),
                maxdepth=maxd,margin=small,seconds=perf_counter()-start,last=last)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--simplex',type=int,default=0);p.add_argument('--prism',type=int,default=-1)
    p.add_argument('--rev',type=int,default=0);p.add_argument('--obj',type=int,default=1)
    p.add_argument('--cap',type=int,default=25);p.add_argument('--loops',type=int,default=16)
    a=p.parse_args()
    r=run(a.simplex,a.prism,a.rev,a.obj,a.cap,a.loops)
    print(r,flush=True)
    (DATA/f'frame_single_{a.simplex}_{a.prism}_{a.rev}_{a.obj}_{a.cap}.json').write_text(json.dumps(r)+'\n')
