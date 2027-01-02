"""Certified bounds and Bernstein subdivision for a finite binary gradient interpolant."""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from math import comb

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from binary_interpolation import samples, node_axis
from binary_derivatives import frac
from kernel_table import phi, down, up


@njit(cache=True)
def kernel_mass(table,kinds,weights,w,floors,b):
    total=0.
    for i in range(len(w)):
        arg=down(floors[i]*b)
        z=0.
        for j,k in enumerate(kinds):
            if k<0:break
            v=phi(table,k,1,arg,True)
            z=up(z+up(max(abs(weights[j,0]),abs(weights[j,1]))*v))
        total=up(total+up(w[i]*up(floors[i]*z)))
    return total


def derivative_sizes(g,pack,lo,hi,axis,R,refined=False):
    # Q is the squared norm at any one real point of the interpolation box.
    # bQ <= Re(Q_z), and |dQ_z/dy_k| <= c_k Q on the single-coordinate disk.
    R=arb(R)
    chart=g.chart
    kappa=((arb(hi[0])-arb(lo[1]))/2).exp()
    logmax=arb(2 if chart.s==1 else 1)
    if axis<2:assert logmax*R<arb.pi()/2
    parts=16;out=[arb(0) for _ in range(3)]
    for s,(_,_,counts,_,floor) in enumerate(pack[0]):
        p=1+int(s>=2)
        if axis<2:
            b=(-logmax*R).exp()*(logmax*R).cos()
            if refined:
                b=min(((-logmax*R*(i+1)/parts).exp()
                       *(logmax*R*(1-(arb(i)/parts)**2).sqrt()).cos()).lower()
                      for i in range(parts))
            norm=(logmax*R).exp()
        else:
            # First move the real part of the shear, then the imaginary part.
            # Keep real and imaginary magnitudes on the same Cauchy disk.
            lowers=[]
            for i in range(parts):
                t=kappa*R*(i+1)/parts
                theta=kappa*R*(1-(arb(i)/parts)**2).sqrt()
                imag=1-theta**2
                if p==2:imag=imag**2-theta**2
                if not 1-theta**2>0 or not imag>0:return None
                lowers.append(imag/((1+t*t/4).sqrt()+t/2)**(2*p))
            b=min(v.lower() for v in lowers)
            norm=(1+kappa*R)**(2*p)
        assert b>0
        mass=arb(kernel_mass(g.table,g.kinds[s],g.weights[s],counts,floor,bounds(b)[0]))
        for k in range(3):
            c=logmax if k<2 else 2*p*kappa
            out[k]+=mass*norm*c
    return out


@lru_cache(64)
def conversion_exact(n):
    """Real nodes to Bernstein ordinates in degree n-1, with Arb matrix entries."""
    from flint import arb_mat
    # Use the explicit DCT and integer Chebyshev recurrence, followed by
    # degree elevation of the monomial x^j, with x now in [0,1].
    T=[[1]];x=[-1,2]
    if n>1:T.append(x)
    for k in range(2,n):
        prev=T[-1];old=T[-2];v=[0]*(k+1)
        for i,p in enumerate(prev):v[i]-=2*p;v[i+1]+=4*p
        for i,p in enumerate(old):v[i]-=p
        T.append(v)
    cb=arb_mat([[frac(sum((Fraction(a*comb(i,j),comb(n-1,j))
                           for j,a in enumerate(pol) if j<=i),Fraction(0)))
                 for pol in T] for i in range(n)])
    dc=arb_mat([[arb(2 if k else 1)/n*(arb.pi()*k*(2*j+1)/(2*n)).cos()
                 for j in range(n)] for k in range(n)])
    return cb*dc


@lru_cache(64)
def conversion(n):
    v=conversion_exact(n)
    b=np.array([[bounds(v[i,j]) for j in range(n)] for i in range(n)])
    mid=b.mean(axis=2)
    err=np.nextafter(np.maximum(mid-b[:,:,0],b[:,:,1]-mid),np.inf)
    return mid,err


def bernstein(value):
    # Apply the three linear maps to the *exact binary64* nodal values.
    # The function-level interpolation error due to node errors is kept separate.
    B=value.copy();E=np.zeros_like(value)
    for dim,n in enumerate(value.shape[:3]):
        mid,err=conversion(n);a=abs(mid)
        b=np.moveaxis(B,dim,0).copy();e=np.moveaxis(E,dim,0).copy();shape=b.shape
        b=b.reshape(n,-1);e=e.reshape(n,-1)
        assert n<=64 and np.isfinite(b).all()
        v=mid@b
        ep=(a@(e+abs(b)*2.**-43)+err@(abs(b)+e))*(1+2.**-42)+2.**-800
        B=np.moveaxis(v.reshape(shape),0,dim);E=np.moveaxis(ep.reshape(shape),0,dim)
    assert np.isfinite(B).all() and np.isfinite(E).all()
    return B,E.max(axis=(0,1,2))


def bernstein_arb(value):
    from flint import arb_mat
    B=np.asarray(value,dtype=object)
    for dim,n in enumerate(value.shape[:3]):
        b=np.moveaxis(B,dim,0);shape=b.shape
        a=conversion_exact(n)*arb_mat(b.reshape(n,-1).tolist())
        B=np.moveaxis(np.array(a.tolist(),dtype=object).reshape(shape),0,dim)
    arr=np.array([bounds(z) for z in B.flat]).reshape(*value.shape,2)
    mid=arr.mean(axis=-1)
    err=np.nextafter(np.maximum(mid-arr[...,0],arr[...,1]-mid),np.inf)
    return mid,err.max(axis=(0,1,2))


def subdivide(B,axis):
    v=np.moveaxis(B,axis,0).copy()
    a=np.empty_like(v);b=np.empty_like(v);n=len(v)
    a[0]=v[0];b[-1]=v[-1]
    for i in range(1,n):
        v=(v[1:]+v[:-1])*.5
        a[i]=v[0];b[n-1-i]=v[-1]
    # At most 63 averaging steps, enclosed as a uniform additive error.
    e=np.max(np.abs(B),axis=(0,1,2))*2.**-45+2.**-800
    return np.moveaxis(a,0,axis),np.moveaxis(b,0,axis),e


def model(g,pack,lo,hi,ns,refined=False):
    axes=[node_axis(l,h,n) for l,h,n in zip(lo,hi,ns)]
    v,e=samples(g,pack,axes)
    kappa=((arb(hi[0])-arb(lo[1]))/2).exp()
    leb=[arb(2*n-1).sqrt() for n in ns]
    deltas=[]
    radii=[];cache={}
    for j,n in enumerate(ns):
        width=(arb(hi[j])-arb(lo[j]))/2
        records=[]
        choices=([.1875,.25,.3125,.375,.4375,.5,.5625,.625] if j<2
                 else [arb(t)/kappa for t in (.1875,.25,.3125,.375,.4375,.5,.5625)])
        for R in choices:
            if j<2 and g.chart.s==1 and R>=.625:continue
            key=(j==2,str(R))
            if key not in cache:
                cache[key]=derivative_sizes(g,pack,lo,hi,j,R,refined)
            z=cache[key]
            if z is None:continue
            delta=[(2*m*(width/(2*R))**n).upper() for m in z]
            records.append((R,delta))
        assert records
        r,d=min(records,key=lambda v:max(v[1]))
        deltas.append(d);radii.append(float(arb(r).mid()))
    remainder=[]
    for k in range(3):
        opts=[deltas[a][k]+leb[a]*deltas[b][k]+leb[a]*leb[b]*deltas[c][k]
              for a,b,c in permutations(range(3))]
        remainder.append(min(v.upper() for v in opts))
    node_err=e.max(axis=(0,1,2))
    B,numeric=(bernstein_arb(v) if refined else bernstein(v))
    full=np.array([bounds(arb(pack[1][0])+remainder[k]+leb[0]*leb[1]*leb[2]*arb(node_err[k])+arb(numeric[k]))[1] for k in range(3)])
    return B,full,dict(radii=radii,interpolation=[bounds(v)[1] for v in remainder],
                       node_error=node_err.tolist(),tail=pack[1][0],conversion=numeric.tolist())
