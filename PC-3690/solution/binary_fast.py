"""Batched interval derivatives and transverse Hessian traces on the reduced binary charts."""
from itertools import combinations_with_replacement, product
from functools import lru_cache

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from binary_derivatives import BinaryJets, PAIRS
from kernel_table import down,up,phi,mul


def midrad(lo,hi):
    mid=(lo+hi)*.5
    rad=np.nextafter(np.maximum(mid-lo,hi-mid),np.inf)
    return mid,rad


def products(a,abs_a,err_a,pack):
    m,r=midrad(pack[...,0],pack[...,1])
    assert a.shape[1]<=50
    # Each inner product has at most 50 binary64 operations of either sign.
    # The two nonnegative products also cover roundoff in the midpoint product.
    eps=2.**-40
    C=a@m
    E=(abs_a@(r+eps*np.abs(m)) + err_a@(np.abs(m)+r))*(1+eps)+2.**-800
    return np.nextafter(C-E,-np.inf),np.nextafter(C+E,np.inf)


@njit(cache=True)
def lower_scales(kinds,weights,table,qlo,qhi,order):
    n=len(qlo);f=np.zeros((n,4))
    for i in range(n):
        for j,k in enumerate(kinds):
            if k<0:break
            for v in range(order):
                l,h=mul(weights[j,0],weights[j,1],phi(table,k,v+1,qhi[i],False),phi(table,k,v+1,qlo[i],True))
                f[i,2*v]=down(f[i,2*v]+l);f[i,2*v+1]=up(f[i,2*v+1]+h)
    return f


def pair_prod(a,b,c,d):
    q1=a*c;q2=a*d;q3=b*c;q4=b*d
    return (np.nextafter(np.minimum(np.minimum(q1,q2),np.minimum(q3,q4)),-np.inf),
            np.nextafter(np.maximum(np.maximum(q1,q2),np.maximum(q3,q4)),np.inf))


def total_interval(lo,hi,w):
    # An absolute dot-product error bound covers summation in either order.
    eps=(len(w)+6)*2.**-50
    assert eps<1.e-6 and w.max()<2**50
    z=(w@np.maximum(abs(lo),abs(hi)))*eps+2.**-800
    return np.column_stack([np.nextafter(w@lo-z,-np.inf),np.nextafter(w@hi+z,np.inf)])


class FastJets(BinaryJets):
    def select(self,master,lo,hi,vc,rc):
        rows,err=super().select(master,lo,hi,vc,rc)
        transformed=[]
        for s,(l,h,w,pos,q) in enumerate(rows):
            a,d=midrad(l,h)
            assert np.isfinite(a).all() and np.isfinite(d).all()
            transformed.append((a,np.abs(a),d,w.astype(float),pos,q))
        return transformed,err

    def values(self,pack,lo,hi,order,transverse=False):
        data,err=pack
        val=np.zeros((3 if order==1 else 9,2))
        ranks=self.chart.ranks
        blocks=list(combinations_with_replacement(range(3),2))
        selected=[(j,k) for j,k in blocks if j!=k or ranks[j]>1]
        tr=np.zeros(len(selected))
        for s,(a,aa,ae,w,pos,qfloor) in enumerate(data):
            p=1+(s>=2)
            sc=self.factors(s,pos,lo,hi,order)
            n=sc.shape[1]
            nseg=3 if p==1 else 6
            if transverse:
                ext=np.zeros((len(pos),nseg,2))
                ext[np.arange(len(pos)),pos[:,0]]=sc[:,0]
                sc=np.concatenate([sc,ext],axis=1)
            qlo,qhi=products(a,aa,ae,sc)
            qlo[:,0]=np.maximum(qlo[:,0],qfloor)
            assert (qlo[:,0]<=qhi[:,0]).all()
            f=lower_scales(self.kinds[s],self.weights[s],self.table,qlo[:,0],qhi[:,0],2 if transverse else order)
            l,h=pair_prod(-f[:,1,None],-f[:,0,None],qlo[:,1:n],qhi[:,1:n])
            if order==2:
                ix=np.asarray(PAIRS)+1;v,z=ix.T
                jl,jh=pair_prod(qlo[:,v],qhi[:,v],qlo[:,z],qhi[:,z])
                jl[:,v==z]=np.maximum(0.,jl[:,v==z])
                sl,sh=pair_prod(f[:,2,None],f[:,3,None],jl,jh)
                l[:,3:]=np.nextafter(l[:,3:]+sl,-np.inf);h[:,3:]=np.nextafter(h[:,3:]+sh,np.inf)
            vv=total_interval(l,h,w)
            val[:,0]=np.nextafter(val[:,0]+vv[:,0],-np.inf);val[:,1]=np.nextafter(val[:,1]+vv[:,1],np.inf)
            if transverse:
                sl=np.maximum(0.,qlo[:,n:]);sh=np.maximum(0.,qhi[:,n:])
                if p==1:jl,jh=sl,sh
                else:
                    proj=np.array([[int(j==t)+int(k==t) for t in range(3)] for j,k in blocks])
                    jl=np.maximum(0.,np.nextafter((sl@proj)*(1-2.**-48),-np.inf))
                    jh=np.nextafter((sh@proj)*(1+2.**-48)+2.**-800,np.inf)
                all_lo=[];all_hi=[]
                for j,k in selected:
                    pl=sl[:,blocks.index((j,k))] if p==2 else 0.
                    ph=sh[:,blocks.index((j,k))] if p==2 else 0.
                    if j!=k:
                        t0=2*(jl[:,j]*jl[:,k]-qhi[:,0]*ph)
                        t1=2*(jh[:,j]*jh[:,k]-qlo[:,0]*pl)
                        u0=(ranks[j]*jl[:,k]+ranks[k]*jl[:,j])/2-ph
                        u1=(ranks[j]*jh[:,k]+ranks[k]*jh[:,j])/2-pl
                    else:
                        m=ranks[j]
                        t0=(1-1/m)*jl[:,j]**2-2*qhi[:,0]*ph
                        t1=(1-1/m)*jh[:,j]**2-2*qlo[:,0]*pl
                        u0=((m+1)/2-1/m)*jl[:,j]-(1+2/m)*ph
                        u1=((m+1)/2-1/m)*jh[:,j]-(1+2/m)*pl
                    # Each nonnegative projected trace is <=2Q, each sector <=Q.
                    # This absolute magnitude bound covers cancellation in every displayed product.
                    mag=1+np.maximum(qhi[:,0],np.max(jh,axis=1))**2
                    e=mag*2.**-42+2.**-800
                    t0=np.maximum(0.,np.nextafter(t0-e,-np.inf));u0=np.maximum(0.,np.nextafter(u0-e,-np.inf))
                    t1=np.nextafter(t1+e,np.inf);u1=np.nextafter(u1+e,np.inf)
                    assert np.all(t1>=t0) and np.all(u1>=u0)
                    v0,v1=pair_prod(f[:,2],f[:,3],t0,t1);w0,w1=pair_prod(-f[:,1],-f[:,0],u0,u1)
                    all_lo.append(np.nextafter(v0+w0,-np.inf));all_hi.append(np.nextafter(v1+w1,np.inf))
                U=total_interval(np.stack(all_lo,axis=1),np.stack(all_hi,axis=1),w)[:,1]
                tr=np.nextafter(tr+U,np.inf)
        for i in range(len(val)):
            val[i,0]=down(val[i,0]-err[int(i>=3)]);val[i,1]=up(val[i,1]+err[int(i>=3)])
        dims=np.array([ranks[i]*ranks[j] if i!=j else ranks[j]*(ranks[j]+1)//2-1 for i,j in selected])
        return val,selected,np.nextafter(tr+np.nextafter(err[1]*dims,np.inf),np.inf)

    def eval(self,pack,lo,hi,order):
        return self.values(pack,lo,hi,order)[0]


def short_pool(c):
    from ewald import lattice_vectors
    from optimize import integer_reduce
    out=[]
    for du in (0,1):
        candidates=set()
        for xy in product(*(np.linspace(l,h,3) for l,h in zip(*c.box))):
            H=c.metric(*xy,du)
            h=np.array([[float(H[i,j].mid()) for j in range(5)] for i in range(5)])
            reduced,u=integer_reduce(h)
            vv=lattice_vectors(np.linalg.cholesky(reduced).T,np.sqrt(2.5))
            for v in vv:
                z=u@v
                if np.any(z):
                    if z[np.flatnonzero(z)[0]]<0:z=-z
                    candidates.add(tuple(map(int,z)))
        if not candidates:out.append(None);continue
        raw=np.array(sorted(candidates),dtype=object)
        scale,mats=c.base[du];cols=[]
        import sympy as sp
        from lines import ball
        for j in range(3):
            for k in range(3):
                mm=np.asarray(mats[j][k],object)
                v=((raw@mm)*raw).sum(axis=1)
                cols.append([bounds(ball(sp.Rational(q))*scale) for q in v])
        data=np.asarray(cols).transpose(1,0,2)
        m,r=midrad(data[:,:,0],data[:,:,1]);out.append((m,np.abs(m),r,raw.astype(int)))
    return out


@lru_cache(32768)
def short_scales(r,s,du,xy):
    a,b,x=map(arb,xy)
    scales=np.empty((9,2))
    for j,w in enumerate((-r*(a+b)/s,a,b)):
        e=((1-2*du)*w).exp()
        xx=arb(1)
        for k in range(3):
            scales[3*j+k]=bounds(e*xx)
            xx*=x
    return scales


def short_box(c,pools,lo,hi,threshold=69/64):
    for du,packet in enumerate(pools):
        if packet is None:continue
        m,ab,delta,raw=packet
        S=np.stack([short_scales(c.r,c.s,du,xy) for xy in product(*zip(lo,hi))],axis=1)
        upper=products(m,ab,delta,S)[1].max(axis=1)
        idx=upper.argmin()
        if upper[idx]<=threshold:return [du,raw[idx].tolist(),float(upper[idx])]
    return None
