"""A single ambient geodesic second derivative over an entire binary chart rectangle."""
from itertools import combinations_with_replacement
from functools import lru_cache

import numpy as np
import sympy as sp
from flint import arb,arb_mat
from numba import njit

from ambient import bounds, chol, wedge
from binary_derivatives import interval
from binary_support import am
from box_charges import enumerate_box
from certify import PI,X4,X5
from kernel_table import FILE,phi,down,up,mul
from optimize import FRAME,normal_eval
from tail_bounds import split_upper


def physical(chart,lo,hi,du):
    a,b,x=[interval(l,h) for l,h in zip(lo,hi)];s,r=chart.s,chart.r
    starts=[-r*(a+b)/s]*s+[a]*r+[b]*r
    K=chol(am(chart.Kall));n=am(sp.eye(5))
    if du:
        K=K.inv().transpose();basis=am(chart.lattice.inv().T)
        for k in range(r):n[s+r+k,s+k]=-x
    else:
        basis=am(chart.lattice)
        for k in range(r):n[s+k,s+r+k]=x
    V=K*n*basis
    for i,z in enumerate(starts):
        w=(chart.scale.sqrt()*(z/2).exp())**(1-2*du)
        for j in range(5):V[i,j]*=w
    return V


def propose(c,lo,hi,frame=physical):
    mid=(lo+hi)/2;v=frame(c,mid,mid,0)
    v=np.array([[float(x.mid()) for x in row] for row in v.tolist()]);n=len(FRAME)
    zero=np.zeros(n);h=1.e-4
    def gradient(t):return normal_eval(t,v,'E3',4.75,11.)[1]
    E=np.eye(n)*h;A=np.column_stack([(gradient(e)-gradient(-e))/(2*h) for e in E]);A=(A+A.T)/2
    lambdas,vecs=np.linalg.eigh(A)
    S=np.rint((vecs[:,0]@FRAME.reshape(n,25)).reshape(5,5)*(1<<16)).astype(int)
    S[-1,-1]=-np.trace(S[:-1,:-1]);assert np.array_equal(S,S.T) and np.trace(S)==0
    return S,float(lambdas[0]),float(np.linalg.norm(gradient(zero)))


def quadratic(m,z):
    lo=np.zeros(len(z));hi=lo.copy()
    assert z.shape[1]*int(abs(z).max())**2<2**50
    for i,j in combinations_with_replacement(range(z.shape[1]),2):
        a,b=bounds(m[i,j]+(m[j,i] if i!=j else 0));w=z[:,i]*z[:,j]
        lo=np.nextafter(lo+np.nextafter(np.where(w>=0,a,b)*w,-np.inf),-np.inf)
        hi=np.nextafter(hi+np.nextafter(np.where(w>=0,b,a)*w,np.inf),np.inf)
    return lo,hi


@njit(cache=True)
def finite(table,q,h,j,wt,kinds,weights):
    lower=0.;upper=0.
    for i in range(len(wt)):
        h0,h1=h[0][i],h[1][i];j0,j1=max(0.,j[0][i]),j[1][i]
        assert j0<=j1
        m0=0. if h0<=0<=h1 else max(0.,down(min(h0*h0,h1*h1)))
        m1=up(max(h0*h0,h1*h1));a,b=q[0][i],q[1][i];assert a>0
        for k,(l,r) in zip(kinds,weights):
            # Each elementary kernel is completely monotone in squared norm.
            f1l=phi(table,k,1,b,False);f1r=phi(table,k,1,a,True)
            f2l=phi(table,k,2,b,False);f2r=phi(table,k,2,a,True)
            left=down(down(f2l*m0)-up(f1r*j1));right=up(up(f2r*m1)-down(f1l*j0))
            ll,rr=mul(l,r,left,right)
            lower=down(lower+down(wt[i]*ll));upper=up(upper+up(wt[i]*rr))
    return lower,upper


def check(c,lo,hi,direction,den=1<<16,vc=14,rc=6,frame=physical,lower_pair=None):
    assert np.trace(direction)==0 and np.array_equal(direction,direction.T)
    S=am(sp.Matrix(direction))/den;norm2=sum((x*x for x in S.entries()),arb(0))
    b2=1/(X4*X5);table=np.load(FILE,mmap_mode='r');value=arb(0);buckets=[arb(0),arb(0)];counts=[]
    low=c.lower_pair(lo,hi) if lower_pair is None else lower_pair
    for du in (0,1):
        V=frame(c,lo,hi,du)
        u,sets=enumerate_box(low[du],vc,rc)
        root=V*am(sp.Matrix(u));D=S if not du else -S;identity=am(sp.eye(5))
        for p,(z,w) in enumerate(sets,1):
            W=root if p==1 else wedge(root)
            act=D if p==1 else (wedge(identity+D)-wedge(identity-D))/2
            w1=act*W;m=W.transpose()*W;a=W.transpose()*w1;b=w1.transpose()*w1
            q=quadratic(m,z);h=quadratic(a,z);j=quadratic(b,z)
            if q[0].min() <= 0:
                # The reduced lower Gram bounds the metric on the whole rectangle.
                # Its exterior square bounds squared plane areas in the same labels.
                change=am(sp.Matrix(u))
                floor=change.transpose()*low[du]*change
                if p==2:
                    floor=wedge(floor)
                q=(np.maximum(q[0],quadratic(floor,z)[0]),q[1])
                assert np.all(q[0]<=q[1])
            assert q[0].min()>0 and max(w)*len(w)<2**48
            types=[(1,-b2/4 if du else b2),(2,b2 if du else -b2/4)] if p==1 else [(5 if du else 4,b2)]
            out=finite(table,q,h,j,w,np.array([k for k,t in types]),np.array([bounds(t) for k,t in types]))
            value+=arb(out[0]).union(arb(out[1]))
            powers=np.frexp(q[0])[1]-1
            buckets[p-1]+=sum(arb(int(w[powers==k].sum()))*arb(2)**(-3*int(k)) for k in np.unique(powers))
            counts.append(int(w.sum()))
    v,p=split_upper(*buckets,vc,rc);tail=norm2*b2*(arb(5)/4*2*(PI*(vc+1)+1)*v+50*p)
    return dict(direction=direction.tolist(),den=den,vector=vc,area=rc,charges=counts,finite=list(map(float,bounds(value))),tail=bounds(tail)[1],
                interval=list(map(float,bounds(value+arb(0,tail)))))
