"""Fourth variation on geodesics perpendicular to a rank-one integral reflection."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
from math import ceil,comb
from time import perf_counter

import numpy as np
from flint import arb,ctx
from scipy import sparse
from scipy.optimize import linprog

from check_axis_functional import Radial,combination
from flat_support import DATA
from hessian_displacement import physical,values
from verify_spectral import A


MON=((0,0),(1,0),(2,1),(2,0),(3,1),(4,2))
D4=[[],[(1,Q(1,4))],[(2,Q(1)),(3,Q(3,4))],[(4,Q(3,2))],[(5,Q(1,4))]]
D2=[[],[(1,Q(1,2))],[(2,Q(1,2))]]
D0=[[(0,Q(1))]]
OPS=[D0,D2,D4]
FOLDER=DATA/'reflection_quartic'


def coefficients(degree,index,power,a,b):
    # Degree elevation of the affine power in multiset endpoint form.
    return sum((Q(comb(index,i)*comb(degree-index,power-i),comb(degree,power))*b**i*a**(power-i)
               for i in range(max(0,power-degree+index),min(power,index)+1)),Q(0))


@lru_cache(None)
def controls(n,m):
    output=set()
    for i,j in product(range(n),range(m)):
        for u,v in product(range(5),range(3)):
            output.add(tuple(coefficients(4,u,k,Q(i,n),Q(i+1,n))*coefficients(2,v,l,Q(j,m),Q(j+1,m)) for k,l in MON))
    return sorted(output)


def radial_powers(a,p,k):
    rs=[a]
    for i in range(k):rs.append(rs[-1].dilation(p).scale(A(Q(1,p))).plus(rs[-1].scale(-i)))
    return rs


def applied(f,p,order):
    opr=OPS[order//2];z=[Radial() for _ in MON]
    for ri,terms in zip(radial_powers(f,p,order),opr,strict=True):
        for i,c in terms:z[i]=z[i].plus(ri.scale(A(c)))
    return z


def system(obj,deg,second,fourth,limit=None):
    C,phys=physical(obj)
    labels=[(k,j,t) for k,d in ((0,deg),(2,second),(4,fourth)) for j in range(d+1) for t in (0,1)]
    if limit is not None:labels.append((-1,0,0))
    rhs=[]
    for k,j,t in labels:
        if k==-1:v=C-A(limit)
        elif k==0 and j%2:v=arb(5)/6-arb.pi()/6*(1+arb(2*j)/3) if t else arb(-1)
        else:v=arb(0)
        rhs.append(v)
    slots=[]
    for s,f in enumerate(phys):
        p=1+s//2
        out=[applied(f.scale(-1),p,4)]
        for k,j,t in labels:
            row=[Q(0)]*j+[Q(1)]
            heat=combination(s,[Q(0)] if t else row,row if t else [Q(0)],(0,0))
            # These even derivatives are unchanged by reversing the tangent.
            out.append(applied(f.scale(-1) if k==-1 else heat,p,max(0,k)))
        slots.append(out)
    return labels,rhs,slots


def fit(obj,deg,second,fourth,q,area,limit,goal,n,m,step,margin_size=0.25):
    labels,rhs,slots=system(obj,deg,second,fourth,limit)
    cost=np.array([float(x.mid()) for x in rhs]);nc=len(cost)
    control=np.array(controls(n,m),float)
    tables=[];cuts=[]
    for s,out in enumerate(slots):
        p=1+s//2;x0=p*np.pi*float(q if p==1 else area)
        x=np.linspace(x0,68,ceil((68-x0)/step)+1)
        # Matrix coordinates (radius, angular ordinate, feature).
        Y=values([f for row in out for f in row],x).reshape(len(x),nc+1,len(MON))
        M=control@Y.transpose(0,2,1)
        G=M[:,:,1:].reshape(-1,nc);r=M[:,:,0].ravel()
        scale=np.maximum(1.,np.max(np.abs(G),axis=1))
        margin=margin_size*np.repeat(1/(1+(x/x0)**2),len(control))
        tables.append(G/scale[:,None]);cuts.append((r-margin)/scale-1.e-11)
    G=np.vstack(tables);B=np.concatenate(cuts);nrow=len(B)
    active=set(np.linspace(0,nrow-1,min(1100,nrow),dtype=int));absolute=sparse.eye(nc)
    bd=[(-3.e6,3.e6)]*nc
    if limit is not None:bd[-1]=(0,3.e6)
    for it in range(100):
        ids=sorted(active);u=G[ids];v=B[ids]
        if goal is None:target=-cost;lim=bd
        else:
            u=np.vstack([u,-cost]);v=np.r_[v,goal]
            u=sparse.vstack([sparse.hstack([sparse.csr_matrix(u),sparse.csr_matrix(u.shape)]),sparse.hstack([absolute,-absolute]),
                             sparse.hstack([-absolute,-absolute])],format='csr')
            v=np.r_[v,np.zeros(2*nc)];target=np.r_[np.zeros(nc),np.ones(nc)];lim=bd+[(0,None)]*nc
        ans=linprog(target,A_ub=u,b_ub=v,bounds=lim,method='highs',options=dict(primal_feasibility_tolerance=5.e-9,dual_feasibility_tolerance=5.e-9))
        if not ans.success:return dict(error=str(ans.message),round=it)
        co=ans.x[:nc];loss=G@co-B
        if loss.max()<1.e-8:break
        width=80;z=np.pad(loss,(0,(-nrow)%width),constant_values=-100).reshape(-1,width)
        ix=z.argmax(axis=1)+np.arange(len(z))*width
        more=ix[loss[ix]>1.e-8]
        nn=len(active);active.update(map(int,more))
        if nn==len(active):break
    return dict(coeff=co.tolist(),objective=obj,degree=deg,second=second,fourth=fourth,q=str(q),area=str(area),
                ceiling=None if limit is None else str(limit),goal=goal,sigma=n,ratio=m,step=step,rows=nrow,
                round=it,active=len(active),upper=float(-cost@co),violation=float(loss.max()),margin=margin_size)


if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('obj',choices=['Wilson','E3'])
    pa.add_argument('--degree',type=int,default=8);pa.add_argument('--second',type=int,default=4);pa.add_argument('--fourth',type=int,default=4)
    pa.add_argument('--q',type=Q,default=Q(1));pa.add_argument('--area',type=Q,default=Q(1));pa.add_argument('--ceiling',type=Q)
    pa.add_argument('--goal',type=float);pa.add_argument('--sigma',type=int,default=2);pa.add_argument('--ratio',type=int,default=2)
    pa.add_argument('--margin',type=float,default=.25);pa.add_argument('--step',type=float,default=.32);pa.add_argument('--tag')
    a=pa.parse_args();ctx.prec=170;t=perf_counter();z=fit(a.obj,a.degree,a.second,a.fourth,a.q,a.area,a.ceiling,a.goal,a.sigma,a.ratio,a.step,a.margin)
    print({k:v for k,v in z.items() if k!='coeff'},'seconds',perf_counter()-t,flush=True)
    if a.tag and 'coeff' in z:
        FOLDER.mkdir(exist_ok=True);(FOLDER/(a.tag+'.json')).write_text(json.dumps(z)+'\n')
