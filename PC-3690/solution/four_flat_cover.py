"""Ambient local-minimum comparisons in simultaneous five-axis scaling flats."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations,product
import json
from time import perf_counter

from flint import arb,arb_mat,ctx
from numba import njit
import numpy as np
import sympy as sy

from ambient import am,bounds
from box_charges import enumerate_box
from certify import PI,X4,X5
from critical_three_cover import read,write
from ewald import compound
from flat_support import saturated_basis
from four_flat_symmetry import OUT,symmetry
from lines import ball
from tail_bounds import split_upper

DEN=2**27
SYST=arb(9)/8
VERTICES=np.asarray(list(product((0,1),repeat=4)),np.int64)
AXES=[list(combinations(range(5),1)),list(combinations(range(5),2))]


def floor_int(x):
    return int(x.lower().floor().unique_fmpz())


def ceil_int(x):
    return int(x.upper().ceil().unique_fmpz())


@lru_cache(65536)
def exponent(k):
    return bounds((arb(int(k))/DEN).exp())


@njit(cache=True)
def contract(lower,upper,A,rhs):
    l=lower.copy();h=upper.copy()
    for _ in range(8):
        changed=False
        for ii in range(len(rhs)):
            row=A[ii]
            highest=0
            for j,v in enumerate(row):highest+=int(v)*(h[j] if v>0 else l[j])
            delta=highest-rhs[ii]
            if delta<0:return l,h,ii
            for j,t in enumerate(row):
                if t>0 and h[j]-delta>l[j]:l[j]=h[j]-delta;changed=True
                if t<0 and l[j]+delta<h[j]:h[j]=l[j]+delta;changed=True
        if not changed:break
    return l,h,-1


@lru_cache(65536)
def scales(du,p,l,h):
    sign=1-2*du
    lows=l if not du else h;highs=h if not du else l
    a=np.array([exponent(sign*sum(lows[j] for j in group))[0] for group in AXES[p]])
    b=np.array([exponent(sign*sum(highs[j] for j in group))[1] for group in AXES[p]])
    return a,b


class Chart:
    def __init__(self,i):
        self.i=i;self.f,self.pure,group=symmetry(i);f=self.f
        assert f.dim==4 and f.ranks==[1]*5
        a=[np.ones(5,int),-np.ones(5,int)];rhs=[0,0];self.mirrors=[]
        for z in group:
            p=z['perm'];change=[j for j,k in enumerate(p) if j!=k]
            if not change:continue
            assert all(self.pure[j]==self.pure[p[j]] for j in range(5))
            # A lexicographically least representative satisfies this comparison.
            j=change[0];v=np.eye(5,dtype=int)[p[j]]-np.eye(5,dtype=int)[j]
            if not any(np.array_equal(v,b) for b in a):a.append(v);rhs.append(0)
            if len(change)==2:self.mirrors.append(tuple(change))
        self.box=np.array([[-4]*5,[4]*5],dtype=np.int64)*DEN
        self.slot=[];self.scale=[]
        for du,(m,s,vec,pl) in enumerate(f.raw):
            G=sum(m,sy.zeros(5));sgn=1-2*du
            for k in range(1,5):
                for inds in combinations(range(5),k):
                    other=G-sum((m[j] for j in inds),sy.zeros(5))
                    Q=saturated_basis(other,k)
                    c=ball((Q.T*G*Q).det())*s**k
                    t=(SYST if k in (1,4) else arb(1))/c
                    g=np.zeros(5,dtype=int);g[list(inds)]=sgn
                    a.append(g);rhs.append(floor_int(DEN*t.log()))
                    if k==1:
                        j=inds[0]
                        if du:self.box[1,j]=-rhs[-1]
                        else:self.box[0,j]=rhs[-1]
            lifts=[(vec,s),(np.asarray(pl,dtype=object)[[j for j,(u,v) in enumerate(combinations_with_replacement5()) if u!=v]],s*s)]
            self.slot.append(lifts);self.scale.append(s)
        self.A=np.asarray(a,np.int64);self.rhs=np.asarray(rhs,np.int64)
        assert abs(self.A).max()==1 and np.max(abs(self.box))<4*DEN
        self.centers=np.array([z['parameter'] for z in f.dmetrics]).reshape(-1,5,2)
        self.short=self.charges(np.zeros(5,np.int64),np.zeros(5,np.int64),3,1.9)
        self.geometry_nodes=0

    def charges(self,l,h,vc,rc):
        out=[None]*4
        for du,(ms,s,_,_) in enumerate(self.f.raw):
            es=[exponent(int(v))[0] for v in (l if not du else -h)]
            H=sum((am(m)*s*arb(x) for m,x in zip(ms,es)),arb_mat(5,5))
            U,cs=enumerate_box(H,vc,rc)
            for p,(z,mult) in enumerate(cs):
                mats,scale=self.slot[du][p]
                T=np.asarray(U,dtype=object) if not p else compound(np.asarray(U,dtype=object))
                cols=[]
                for m in mats:
                    M=T.T@np.asarray(m,dtype=object)@T
                    assert len(M)**2*int(abs(M).max())*int(abs(z).max())**2<2**59
                    cols.append(((z@np.asarray(M,np.int64))*z).sum(axis=1))
                labels,index=np.unique(np.column_stack(cols),axis=0,return_inverse=True)
                assert labels.min()>=0 and labels.max()<2**46
                assert len(z)*int(mult.max())<2**50
                w=np.zeros(len(labels),np.int64);np.add.at(w,index,mult)
                # The Plücker weight is sigma_1 of the content; vectors have unit weight.
                out[2*p+du]=(labels,w,bounds(scale))
        return out

    def geometry(self,l,h):
        l,h,which=contract(l,h,self.A,self.rhs)
        if which>=0:return l,h,['linear',which]
        left,right=tuple(map(int,l)),tuple(map(int,h))
        for slot,(Z,w,scale) in enumerate(self.short):
            sc=scales(slot%2,slot//2,left,right)[1]
            # All rows and exponentials are nonnegative, at most ten summands.
            val=(Z@sc)*scale[1]
            j=val.argmin();up=val[j]*(1+2.**-44)+2.**-800
            if up<=(1 if slot>=2 else 9/8):return l,h,['short',slot,Z[j].tolist(),float(up)]
        for i,P in enumerate(self.centers):
            delta=np.maximum(abs(l/DEN-P[:,1]),abs(h/DEN-P[:,0]))
            v=float(delta@delta)*(1+2.**-44)+2.**-800
            if v<(51/256)**2:return l,h,['D',i,v]
        return l,h,None


def combinations_with_replacement5():
    return [(i,j) for i in range(5) for j in range(i,5)]


@lru_cache(4)
def chart(i):
    ctx.prec=136
    return Chart(i)


def split(l,h):
    j=int(np.argmax(h-l));m=(l[j]+h[j])//2
    assert l[j]<m<h[j]
    a=h.copy();b=l.copy();a[j]=b[j]=m
    return (l,a),(b,h)


def manifest(i,width):
    c=chart(i);start=perf_counter();rows=[];stack=[('',*c.box.copy())]
    while stack:
        p,l,h=stack.pop();l,h,why=c.geometry(l,h)
        if why is not None:rows.append([p,*why]);continue
        if (h-l).max()<=width*DEN:rows.append([p,'patch',l.tolist(),h.tolist()]);continue
        (ll,lh),(rl,rh)=split(l,h)
        stack.extend(((p+'1',rl,rh),(p+'0',ll,lh)))
    z=dict(i=i,id=c.f.id,mesh=DEN,width=width,root=c.box.tolist(),rows=rows,seconds=perf_counter()-start)
    write(OUT/f'manifest_{i}.json.gz',z)
    return i,len(rows),dict(Counter(a[1] for a in rows)),round(z['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare'])
    p.add_argument('indices',nargs='*',type=int);p.add_argument('--width',type=float,default=.25)
    p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    with ProcessPoolExecutor(a.jobs) as pool:
        for row in pool.map(manifest,a.indices or list(range(8)),[a.width]*8):print(row,flush=True)
