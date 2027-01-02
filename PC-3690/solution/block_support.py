"""Four positive tangent moment matrices on a reduced rank-five real-block chart."""
from functools import lru_cache
from itertools import combinations, product
from math import prod

import numpy as np
import sympy as sp
from flint import arb, arb_mat
from numba import njit

from ambient import bounds
from binary_support import am
from block_charts import make_chart
from box_charges import enumerate_box
from ewald import compound, PAIRS
from flat_support import CONST, DEN, MAXQ, TABLE
from lines import ball


@lru_cache(180000)
def exp_upper(x):
    return bounds(arb(x).exp())[1]


def log_vertices(lo,hi):
    vertices=np.array(list(product(*zip(lo[:4],hi[:4]))))
    last=np.zeros(len(vertices))
    for j in range(4):
        last-=vertices[:,j]
    # The domain endpoints are dyadic, with this exact-sum bound checked at each cell.
    unit=np.ldexp(1.,-42)
    assert max(np.max(abs(vertices)),np.max(abs(last)))<64 and np.all(vertices==(vertices/unit).round()*unit)
    logs=np.column_stack([vertices,last])
    scales=[]
    for p,du in product((1,2),(0,1)):
        m=logs if p==1 else logs[:,PAIRS[:,0]]+logs[:,PAIRS[:,1]]
        m=m*(1-2*du)
        unique,idx=np.unique(m.ravel(),return_inverse=True)
        scales.append(np.array([exp_upper(v) for v in unique])[idx].reshape(m.shape))
    return np.concatenate(scales,axis=1)


@njit(cache=True)
def inc_forms(n,b):
    # All input shears are dyadic with magnitude <= 1/2. Cofactors of these
    # fixed 5x5 matrices are estimated with an additive roundoff allowance.
    inv=np.eye(5)
    for i in range(3,-1,-1):
        for j in range(i+1,5):
            z=0.
            for k in range(i+1,j+1):
                z-=n[i,k]*inv[k,j]
            inv[i,j]=z
    d=inv.T.copy()
    pl=np.empty((10,10));dl=pl.copy()
    for i in range(10):
        a,c=b[i]
        for j in range(10):
            v,w=b[j]
            pl[i,j]=n[a,v]*n[c,w]-n[a,w]*n[c,v]
            dl[i,j]=d[a,v]*d[c,w]-d[a,w]*d[c,v]
    return d,pl,dl


@njit(cache=True)
def forms_at_vertices(pairs,lo,hi,wedges):
    n=len(lo);count=2**n
    # Store row outer products using only structurally accessible columns.
    rows=np.zeros((count,30,55))
    mat=np.eye(5)
    for v in range(count):
        for k in range(n):
            a,b=pairs[k];mat[a,b]=hi[k] if (v>>k)&1 else lo[k]
        dual,primal_pl,dual_pl=inc_forms(mat,wedges)
        for row in range(30):
            if row<5:part=mat[row]
            elif row<10:part=dual[row-5]
            elif row<20:part=primal_pl[row-10]
            else:part=dual_pl[row-20]
            k=0
            for i in range(len(part)):
                for j in range(i,len(part)):
                    rows[v,row,k]=part[i]*part[j]*(1 if i==j else 2)
                    k+=1
    return rows


@njit(cache=True)
def max_contraction(rows,weights,errors,logs):
    best=np.full(2,-1e250)
    for k in range(rows.shape[0]):
        v=np.zeros((2,30))
        for i in range(30):
            for j in range(15 if i<10 else 55):
                z=rows[k,i,j]
                if z!=0.:
                    for ob in range(2):v[ob,i]+=z*weights[ob,i,j]
            for ob in range(2):
                v[ob,i]=max(0.,v[ob,i]+errors[ob,i])
        for vertex in logs:
            for ob in range(2):
                total=0.
                for i in range(30):total+=v[ob,i]*vertex[i]
                if total>best[ob]:best[ob]=total
    # Positive 30-term products and sums; gradual underflow is covered as well.
    return best*(1+2.**-45)+2.**-800


class Model:
    def __init__(self,label,index):
        self.label=label;self.index=index
        self.b,self.poly,self.blocks,pairs,self.box=make_chart(label,index)
        self.pairs=np.asarray(pairs,dtype=int).reshape(-1,2)
        self.scal=1/ball(self.b.det()**2).root(5)
        self.table=np.load(TABLE,mmap_mode='r')
        self.grams=[]
        for du in (0,1):
            a=self.b if not du else self.b.inv().T
            d=sp.ilcm(1,*[t.q for t in a])
            self.grams.append((np.array(a*d,dtype=int),(self.scal if not du else 1/self.scal)/int(d)**2))
        self.pm=np.array([a for a,t in self.poly],float)
        self.pb=np.array([t for a,t in self.poly])

    def metric(self,center,du):
        n=np.eye(5)
        for (i,j),x in zip(self.pairs,center[4:]):
            n[i,j]=x
        log=np.hstack([center[:4],-sum(center[:4])])
        b,sc=self.grams[du]
        u=n if not du else np.linalg.inv(n).T
        a=u@b
        m=(a.T*np.exp((1-2*du)*log))@a*float(sc.mid())
        return (m+m.T)*.5

    def packet(self,center,vcut,pcut):
        ans=[]
        for du in (0,1):
            b,scale=self.grams[du]
            # Any distinct charges suffice for a lower bound. This metric
            # merely selects them, and no cutoff completeness is required.
            h=self.metric(center,du)
            u,packet=enumerate_box(arb_mat(h.tolist()),vcut,pcut)
            t=np.array(b,dtype=object)@np.array(u,dtype=object)
            for p,(vec,wt) in enumerate(packet,1):
                tr=np.asarray(t if p==1 else compound(t),dtype=np.int64)
                assert len(tr)*int(abs(tr).max())*int(abs(vec).max())<2**20
                phys=vec@tr.T
                assert int(max(wt))*len(wt)<2**45
                ans.append((2*(p-1)+du,phys.astype(float),wt,scale**p))
        return [s[1:] for s in sorted(ans,key=lambda s:s[0])]

    def tangent(self,packet,center):
        mat=np.eye(5);mat[self.pairs[:,0],self.pairs[:,1]]=center[4:]
        dual,pl,dl=inc_forms(mat,PAIRS)
        log=np.hstack([center[:4],-sum(center[:4])])
        intercept=CONST.copy();rows=np.zeros((2,30,55));err=np.empty((2,30))
        for n,((charges,wt,sc),T) in enumerate(zip(packet,[mat,dual,pl,dl])):
            p,du=divmod(n,2);m=T.shape[0]
            ex=log if p==0 else log[PAIRS[:,0]]+log[PAIRS[:,1]]
            proj=charges@T.T
            q=(proj*proj)@np.exp((1-2*du)*ex)*float(sc.mid())
            ind=np.maximum(DEN if p==0 else DEN//2,np.minimum(2*MAXQ*DEN,q*DEN+.5).astype(int))
            ok=ind<=MAXQ*DEN;ind=np.minimum(ind,MAXQ*DEN)
            f=self.table[n,ind,:,0]*wt[:,None];f[~ok]=0.
            factor=np.ldexp(len(wt)+3.,-49)
            assert factor<1e-6
            intercept=np.nextafter(intercept+np.nextafter(f.sum(axis=0)*(1-factor),-np.inf),-np.inf)
            w=np.nextafter(np.nextafter(self.table[n,ind,:,1]*wt[:,None],np.inf)*bounds(sc)[1],np.inf)
            w[~ok]=0.
            offset=[0,5,10,20][n]
            for ob in (0,1):
                a=charges.T@(charges*w[:,ob,None])
                v=abs(charges);r=(v.T@(v*w[:,ob,None]))*factor+2.**-800
                # Copy the same triangular entries in both halves; Gershgorin
                # replaces the independent errors by a PSD diagonal majorant.
                tri=np.triu(a);M=tri+np.triu(a,1).T
                e=np.max(r.sum(axis=1))*(1+2.**-42)+2.**-800
                ii=np.diag_indices(m)
                M[ii]=np.nextafter(M[ii]+e,np.inf)
                tri=M[np.triu_indices(m)]
                rows[ob,offset:offset+m,:len(tri)]=tri
                # Each 5x5 unit upper inverse entry has <=8 monomials in shears,
                # magnitude <2 and forward error <2^-46. Its second minors
                # have magnitude <8 and absolute error <2^-41. After taking row
                # products and summing <=55 terms this bound includes dot error.
                err[ob,offset:offset+m]=abs(tri).sum()*2.**-34+2.**-795
        return intercept,rows,err

    @lru_cache(16)
    def row_vertices(self,a,b):
        return forms_at_vertices(self.pairs,np.asarray(a),np.asarray(b),PAIRS)

    @lru_cache(256)
    def diag_vertices(self,a,b):
        return log_vertices(np.asarray(a),np.asarray(b))

    def support_lower(self,support,lo,hi):
        c,rows,errors=support
        sv=self.row_vertices(tuple(lo[4:]),tuple(hi[4:]))
        lv=self.diag_vertices(tuple(lo[:4]),tuple(hi[:4]))
        return np.nextafter(c-max_contraction(sv,rows,errors,lv),-np.inf)


def qualified_widths(model,lo,hi):
    # Only the split heuristic uses approximate metric lengths.
    mid=(lo+hi)/2
    w=np.hstack([mid[:4],-sum(mid[:4])])
    m=np.array([np.sqrt(2.)]*4+[np.sqrt(2.)*np.exp((w[i]-w[j])/2) for i,j in model.pairs])
    return (hi-lo)*np.clip(m,.45,3.5)
