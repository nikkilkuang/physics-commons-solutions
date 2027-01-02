"""Heat certificates for a uniform second directional derivative at a low ambient minimum."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb,ceil
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb
from scipy import sparse
from scipy.optimize import linprog

from check_axis_functional import Radial,combination
from certify import X2,X4,X5,PI,CFP,XI2DER
from flat_support import DATA
from spectral_bound import sj
from verify_spectral import A

@lru_cache(4)
def sectors(p):
    n=5;I=sp.eye(n);P=sp.diag(*([1]*p+[0]*(n-p)))
    q=I-P
    def off(i,j,sg=1):
        z=sp.zeros(n);z[i,j]=1;z[j,i]=sg
        return z
    axes=[('axis',P-sp.Rational(p,5)*I),('cross',off(0,p))]
    if p>1:axes.append(('inside',off(0,1)))
    axes.append(('outside',off(p,p+1)))
    sym=[(off(i,j),sp.Rational(1,2)) for i in range(n) for j in range(i)]
    for i in range(1,n):
        v=sp.diag(*([1]*i+[-i]+[0]*(n-i-1)))
        sym.append((v,sp.Rational(1,i*(i+1))))
    skew=[off(i,j,-1) for i in range(n) for j in range(i)]
    result=[]
    for name,S in axes:
        norm=(S*S).trace()
        rot=[(K*S-S*K,sp.Integer(1)) for K in skew]
        mix=[(S*T+T*S-sp.Rational(2,5)*(T*S).trace()*I,w) for T,w in sym]
        v=[]
        for fam in [[(S,1)],rot,mix]:
            v.append(tuple(F(x/norm) for x in
                     (sum(w*(P*T).trace()**2 for T,w in fam),
                      sum(w*(P*T*q*T).trace() for T,w in fam))))
        v.append(F((P*S*S).trace()/norm-sp.Rational(p,n)))
        result.append((name,v))
    return result


def physical(obj):
    cv,cp=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X5*X4)) if obj=='Wilson' else (arb(0),1/(X5*X4))
    C=cv*(-arb(1)/5-CFP)+cp*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
    return C,[combination(s,[F(0)],[F(0)],(cv,cp)) for s in range(4)]


def engine(f,p,pair):
    g=f.dilation(p).scale(A(F(1,p)))
    a,b=pair
    return g.dilation(p).scale(A(a/p)).plus(g.scale(A(b)))


def data(obj,degree,derivative,ref,regular=False):
    C,fs=physical(obj)
    labels=[('lag',j,t) for j in range(degree+1) for t in (0,1)]
    labels += [(op,j,t) for op in ('normal','rotation','symmetric','stress')
               for j in range(derivative+1) for t in (0,1)]
    if not regular:
        labels += [('stationary',0,0),('rotPSD',0,0),('symPSD',0,0)]
    labels.append(('energy',0,0))
    b=[];positive=[]
    for i,(op,j,t) in enumerate(labels):
        v=arb(0)
        if op=='lag' and j%2:
            v=arb(-1) if t==0 else arb(5)/6-PI/6*(1+arb(2*j)/3)
        if op in ('rotPSD','symPSD','energy'):
            positive.append(i)
        if op=='energy':
            v=C-A(ref)
        b.append(v)
    rows=[]
    for s,f in enumerate(fs):
        p=1+s//2;sign=1-2*(s%2)
        for tag,m in sectors(p):
            gs=[]
            for op,j,t in labels:
                row=[F(0)]*j+[F(1)]
                k=combination(s,[F(0)] if t else row,row if t else [F(0)],(0,0))
                if op=='lag':g=k
                elif op in ('normal','rotation','symmetric'):
                    g=engine(k,p,m[('normal','rotation','symmetric').index(op)])
                elif op in ('stress','stationary'):
                    g=(f if op=='stationary' else k).dilation(p).scale(A(m[3]*sign/p))
                elif op in ('rotPSD','symPSD'):
                    g=engine(f,p,m[1+int(op=='symPSD')])
                else:g=f.scale(-1)
                gs.append(g)
            target=engine(f,p,m[0]).scale(-1)
            rows.append((s,tag,target,gs))
    return b,labels,positive,rows


def values(rows,x):
    k=sorted(set(j for r in rows for j in r.k))
    n=max([1]+[len(r.p) for r in rows])
    P=np.array([[float(r.p[i].mid()) for r in rows] for i in range(n)])
    y=np.vander(x,n,increasing=True)@P
    if k:
        b=np.array([[float(arb(r.k.get(j,0)).mid()) for r in rows] for j in k])
        y+=np.column_stack([sj(j,x) for j in k])@b
    return y


def fit(obj,degree,derivative,q,area,ref,goal=None,T=72,delta=.01,step=.17,regular=False):
    b,labels,positive,rows=data(obj,degree,derivative,ref,regular)
    cost=np.array([float(z.mid()) for z in b])
    columns=len(b);M=[];B=[]
    for s,tag,f,gs in rows:
        p=1+s//2
        first=p*np.pi*float(q if p==1 else area)
        x=np.linspace(first,T,ceil((T-first)/step)+1)
        y=values([f,*gs],x)
        weight=(x/first)**2+1
        scale=np.maximum(1.,np.max(abs(y[:,1:]),axis=1))
        M.append(y[:,1:]/scale[:,None]);B.append((y[:,0]-delta/weight)/scale-3.e-12)
    mat=np.vstack(M);rhs=np.concatenate(B);N=len(rhs)
    limits=[(0 if i in positive else -1.e5,1.e5) for i in range(columns)]
    active=set(range(0,N,max(1,N//850)))
    norms=sparse.eye(columns)
    for it in range(80):
        keep=sorted(active);G=mat[keep];r=rhs[keep]
        if goal is None:
            c=-cost;bd=limits
        else:
            G=np.vstack([G,-cost]);r=np.r_[r,goal]
            G=sparse.vstack([sparse.hstack([G,sparse.csr_matrix(G.shape)]),sparse.hstack([norms,-norms]),
                             sparse.hstack([-norms,-norms])],format='csr')
            r=np.r_[r,np.zeros(2*columns)];c=np.r_[np.zeros(columns),np.ones(columns)];bd=limits+[(0,None)]*columns
        res=linprog(c,A_ub=G,b_ub=r,bounds=bd,method='highs',
                    options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        if not res.success:
            return dict(error=res.message,iteration=it)
        co=res.x[:columns];loss=mat@co-rhs
        if loss.max()<3.e-9:break
        l=np.pad(loss,(0,(-N)%40),constant_values=-np.inf).reshape(-1,40)
        idx=l.argmax(axis=1)+40*np.arange(len(l));idx=idx[loss[idx]>1.e-10]
        nn=len(active);active.update(map(int,idx))
        if len(active)==nn:break
    return dict(coeff=co.tolist(),proposal=-cost@co,iteration=it,residual=np.max(loss),samples=N)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj',choices=['E3','Wilson'])
    p.add_argument('--q',type=F,default=F(39,32));p.add_argument('--area',type=F,default=F(151,128))
    p.add_argument('--degree',type=int,default=9);p.add_argument('--derivative',type=int,default=4)
    p.add_argument('--ref',type=F);p.add_argument('--goal',type=float);p.add_argument('--out',type=Path)
    p.add_argument('--step',type=float,default=.17);p.add_argument('--margin',type=float,default=.01)
    p.add_argument('--regular',action='store_true',help='drop hypotheses on the gradient and Hessian at the evaluation point')
    a=p.parse_args();at=perf_counter();ref=a.ref or F('26.231529092' if a.obj=='Wilson' else '68.831070127')
    z=fit(a.obj,a.degree,a.derivative,a.q,a.area,ref,a.goal,delta=a.margin,step=a.step,regular=a.regular)
    z.update(objective=a.obj,degree=a.degree,derivative=a.derivative,q=str(a.q),area=str(a.area),ref=str(ref),regular=a.regular,seconds=perf_counter()-at)
    if a.out:a.out.write_text(json.dumps(z)+'\n')
    print({k:v for k,v in z.items() if k!='coeff'},flush=True)
