"""Check a quartic spectral functional on the full sorted rank-five determinant-one spectrum."""
import argparse,json
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb
from math import prod
from pathlib import Path
from time import perf_counter
import numpy as np
from flint import arb,fmpq_mat,ctx
from numba import njit
from verify_spectral import A

DEN=2**40
DEG=8


def laurent(tags,goal):
    zero=(0,)*4
    from collections import Counter
    powers=[]
    for sg in (1,-1):
        for k in range(1,5):
            P=Counter()
            for j in range(k+1):
                c=comb(k,j)*(-1)**(k-j)
                for i in range(5):
                    m=tuple((int(a==i)-int(i==4))*sg*j for a in range(4))
                    P[m]+=c
            powers.append(P)
    total=Counter({zero:-goal})
    for ks,val in tags:
        P={zero:F(str(val))}
        for k in ks:
            tmp=Counter()
            for a,t in P.items():
                for b,u in powers[k].items():
                    tmp[tuple(x+y for x,y in zip(a,b))]+=t*u
            P=tmp
        total.update(P)
    arr=np.empty((9,9,9,9),object);arr.fill(F(0))
    for k,v in total.items():
        assert all(-4<=a<=4 for a in k)
        arr[tuple(a+4 for a in k)]=v
    return arr


def bernstein(P,lo,hi):
    for i,(l,h) in enumerate(zip(lo,hi)):
        M=[[sum(F(comb(j,k)*comb(a,k),comb(DEG,k))*l**(j-k)*(h-l)**k for k in range(min(a,j)+1))
             for j in range(DEG+1)] for a in range(DEG+1)]
        R=np.moveaxis(P,i,0);shape=R.shape
        mat=fmpq_mat([[str(z) for z in row] for row in M])
        B=fmpq_mat([[str(z) for z in row] for row in R.reshape(9,-1)])
        Q=(mat*B).tolist()
        if i==3:
            V=np.array([[(int(v.p)*DEN)//int(v.q) for v in row] for row in Q],dtype=object)
            # The sign of the spectral inequality is invariant under a common
            # power-of-two rescaling. Integer floor division remains a lower bound.
            shift=max(0,max(abs(int(v)).bit_length() for v in V.ravel())-57)
            if shift:V=V//(1<<shift)
            assert max(abs(int(v)) for v in V.ravel())<2**58
            return np.moveaxis(np.asarray(V,dtype=np.int64).reshape(shape),0,i).copy(),shift
        P=np.moveaxis(np.asarray([[F(str(z)) for z in row] for row in Q],dtype=object).reshape(shape),0,i)
    raise AssertionError


@njit(cache=True)
def bisect(V,axis):
    # Swap the split axis to the last dimension. Every coefficient is an
    # integer lower bound; flooring a binary average preserves its sign test.
    W=np.ascontiguousarray(np.swapaxes(V,axis,3)).reshape(-1,9)
    L=np.empty_like(W);R=np.empty_like(W)
    for i in range(len(W)):
        row=W[i].copy()
        for k in range(9):
            L[i,k]=row[0];R[i,8-k]=row[8-k]
            for j in range(8-k):row[j]=(row[j]+row[j+1])//2
    return (np.ascontiguousarray(np.swapaxes(L.reshape(9,9,9,9),axis,3)),
            np.ascontiguousarray(np.swapaxes(R.reshape(9,9,9,9),axis,3)))


@njit(cache=True)
def shape_range(l,h):
    lo_prod=1.;hi_prod=1.
    for i in range(4):
        lo_prod=np.nextafter(lo_prod*l[i],-np.inf);hi_prod=np.nextafter(hi_prod*h[i],np.inf)
    lastlo=np.nextafter(1./hi_prod,-np.inf);lasthi=np.nextafter(1./lo_prod,np.inf)
    lb=np.empty(5);ub=np.empty(5);lb[:4]=l;ub[:4]=h;lb[4]=lastlo;ub[4]=lasthi
    for i in range(1,5):lb[i]=max(lb[i-1],lb[i])
    for i in range(3,-1,-1):ub[i]=min(ub[i],ub[i+1])
    low=0.;high=0.
    for a,b in zip(lb,ub):
        if a>b:return 1.e30,-1.e30
        near=min(b,max(1.,a))
        dn=max(0.,np.nextafter(abs(near-1),-np.inf))
        far=np.nextafter(max(abs(a-1),abs(b-1)),np.inf)
        low=np.nextafter(low+np.nextafter(np.nextafter(dn*dn,-np.inf)/b,-np.inf),-np.inf)
        high=np.nextafter(high+np.nextafter(np.nextafter(far*far,np.inf)/a,np.inf),np.inf)
    # At fixed determinant the shape decreases in each of the first four
    # ordered log eigenvalues. Their ordered lower corner maximizes it.
    bnd=0.;pl=1.;ph=1.
    for k in range(4):
        u=lb[k]
        f=np.nextafter(abs(u-1),np.inf)
        bnd=np.nextafter(bnd+np.nextafter(np.nextafter(f*f,np.inf)/u,np.inf),np.inf)
        pl=np.nextafter(pl*u,-np.inf);ph=np.nextafter(ph*u,np.inf)
    xl=np.nextafter(1/ph,-np.inf);xh=np.nextafter(1/pl,np.inf)
    f=np.nextafter(max(abs(xl-1),abs(xh-1)),np.inf)
    high=min(high,np.nextafter(bnd+np.nextafter(np.nextafter(f*f,np.inf)/xl,np.inf),np.inf))
    # With just the upper bounds, convexity in the four logs gives the
    # minimizer min(h_i,t) with t product_i min(h_i,t)=1.
    tl=.125;th=max(8.,np.nextafter(1./lo_prod,np.inf))
    for step in range(22):
        t=(tl+th)*.5;aa=t;bb=t
        for k in range(4):
            z=min(ub[k],t);aa=np.nextafter(aa*z,-np.inf);bb=np.nextafter(bb*z,np.inf)
        if bb<1:tl=t
        elif aa>1:th=t
        else:
            al=t*(1-2.**-32);ah=t*(1+2.**-32)
            bl=al;bh=ah
            for k in range(4):
                bl=np.nextafter(bl*min(ub[k],al),np.inf);bh=np.nextafter(bh*min(ub[k],ah),-np.inf)
            if bl<1<bh:tl=al;th=ah
            break
    f0=0.
    for k in range(5):
        a=tl if k==4 else min(ub[k],tl);b=th if k==4 else min(ub[k],th)
        near=min(b,max(1.,a));dn=max(0.,np.nextafter(abs(near-1),-np.inf))
        f0=np.nextafter(f0+np.nextafter(np.nextafter(dn*dn,-np.inf)/b,-np.inf),-np.inf)
    return max(low,f0),high


@njit(cache=True)
def exterior_cone(a,b,ineq):
    for row in ineq:
        acc=1.
        for i in range(4):
            e=row[i]
            z=b[i] if e>=0 else np.nextafter(1./a[i],np.inf)
            n=abs(e)
            while n:
                if n&1:acc=np.nextafter(acc*z,np.inf)
                n=n//2
                if n:z=np.nextafter(z*z,np.inf)
        if acc<1.:return True
    return False


@njit(cache=True)
def cover(V,l,h,Q,R,cap,ineq):
    stack=[(V,l,h,0)];count=0;pos=0;out=0;bad=0;depth=0
    while len(stack):
        v,a,b,n=stack.pop();count+=1;depth=max(depth,n)
        l0,r0=shape_range(a,b)
        if r0<Q or l0>R or exterior_cone(a,b,ineq):out+=1;continue
        if np.min(v)>=0:pos+=1;continue
        if count>=cap or n>=65:bad+=1;continue
        j=int(np.argmax((b-a)/(b+a)));mid=(a[j]+b[j])/2
        left,right=bisect(v,j)
        d=b.copy();d[j]=mid;e=a.copy();e[j]=mid
        stack.append((right,e,b,n+1));stack.append((left,a,d,n+1))
    return count,pos,out,bad,depth


def run(z,goal,cap=1000000,barrier=F(0)):
    ctx.prec=168;at=perf_counter();lo,hi=map(lambda x:F(str(x)),z['shape'])
    assert barrier>=0
    tags=list(z['spectral'])+[((),barrier*lo*hi),((0,),-barrier*(lo+hi)),((4,),-barrier*(lo+hi)),
                              ((0,0),barrier),((0,4),2*barrier),((4,4),barrier)]
    P=laurent(tags,goal)
    # Ordered x_i with sum zero satisfy x_i>=-sqrt((5-i)/(5i))*r,
    # and x_i<=sqrt((i-1)/(5(6-i)))*r. The log radius squared is at most shape.
    lows=[];highs=[];ineq=np.zeros((0,4),dtype=np.int64)
    narrower=None
    if z.get('physical_sector'):
        import sympy as sp
        from angular_spectrum import vertices
        from matrix_sector import angular
        V=sp.Matrix(vertices(z['sector']))
        B=V[:,:4].inv().T
        ineq=np.array([[int(q*sp.ilcm(*[t.q for t in B.row(i)])) for q in B.row(i)] for i in range(4)],dtype=np.int64)
        assert abs(ineq).max()<2**20
        cp=(4*A(hi)/5).sqrt()
        radius=(A(lo)*cp**2/(2*(cp.cosh()-1))).sqrt().lower().union(A(hi).sqrt().upper())
        narrower=[(angular(z['sector'],tuple(int(i==j) for j in range(5)))*radius).exp() for i in range(4)]
    for i in range(1,5):
        l=(-(A(hi)*(5-i)/(5*i)).sqrt()).exp()
        h=((A(hi)*(i-1)/(5*(6-i))).sqrt()).exp()
        if narrower is not None:
            l=max(l.lower(),narrower[i-1].lower());h=min(h.upper(),narrower[i-1].upper())
        lows.append(F(int((l*1024).lower().floor().unique_fmpz()),1024))
        highs.append(F(int((h*1024).upper().ceil().unique_fmpz()),1024))
    assert min(lows)>0 and max(highs)<=4
    v,shift=bernstein(P,lows,highs)
    # All subsequent midpoints must be exact dyadics through the stated depth;
    # choose the split axis by relative width in the given compact root box.
    # The visit cap forbids a proof if a midpoint cannot be exact (checked below
    # using a maximum depth read back from the full tree).
    counts=cover(v,np.array(lows,float),np.array(highs,float),np.nextafter(float(lo),-np.inf),
                 np.nextafter(float(hi),np.inf),cap,ineq)
    # Conservative bound uses total depth; 39 dyadic halvings on any one axis
    # preserve exact endpoints in the production interval [1/4,4].
    if counts[-1]>39:
        raise ArithmeticError(('check midpoint depth',counts))
    return dict(lower=str(goal),barrier=str(barrier),initial_shift=shift,root=[list(map(str,lows)),list(map(str,highs))],
                nodes=counts[0],positive=counts[1],outside=counts[2],open=counts[3],depth=counts[4],
                seconds=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('lower',type=F)
    p.add_argument('--barrier',type=F,default=F(0));p.add_argument('--cap',type=int,default=1000000);p.add_argument('--out',type=Path)
    a=p.parse_args();v=run(json.loads(a.file.read_text()),a.lower,a.cap,a.barrier)
    if a.out:a.out.write_text(json.dumps(v)+'\n')
    print(v,flush=True)
