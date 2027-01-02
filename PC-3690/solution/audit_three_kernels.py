"""Independent incomplete-gamma Hermite bounds for the dimension-three gradient audit."""
from functools import lru_cache
from math import frexp,ldexp
import numpy as np
from flint import arb
from numba import njit
from ambient import bounds
from certify import X4,X5
from flat_support import DATA

FIRST=-12
LAST=10
BINS=192
PATH=DATA/'three_hermite_kernels.npy'


def positive(kind,q):
    pi=arb.pi();m=[arb(1),arb(3)/2,arb(-1),arb(4)][kind]
    x=pi*q if kind<2 else 2*pi*q.sqrt()
    def j(k):return x.gamma_upper(m+k)/x**(m+k)
    if kind<2:return pi*j(1),pi**2*j(2)
    a=j(0)+x*j(1)
    return a/(q*q.sqrt()),(3*a+x*x*j(2))/(2*q*q*q.sqrt())


def entries(q):
    vals=[positive(k,q) for k in range(4)]
    den=X4*X5
    coeff=[[1,-.25,0,0],[-.25,1,0,0],[0,0,1,0],[0,0,0,1]]
    return [tuple(sum(arb(v)*vals[i][j] for i,v in enumerate(row))/den for j in (0,1))+
            tuple(sum(abs(arb(v))*vals[i][j] for i,v in enumerate(row))/den for j in (0,1)) for row in coeff]


def make_table():
    # Grid endpoints are exact rationals, including the non-power-of-two BINS.
    out=np.empty(((LAST-FIRST+1)*BINS,4,6),float)
    for k in range(FIRST,LAST+1):
        step=arb(2)**k/BINS
        values=[entries((BINS+i)*step) for i in range(BINS+1)]
        halves=[entries((BINS+i)*step/2) for i in range(BINS)]
        for i in range(BINS):
            q=(BINS+i)*step
            for s in range(4):
                u,du,absu,absdu=values[i][s];v,dv,*_=values[i+1][s]
                a=-du*step;b=-dv*step
                coef=[u,a,3*(v-u)-2*a-b,2*(u-v)+a+b]
                mid=[float(x.mid()) for x in coef]
                rnd=sum(abs(x-arb(y)) for x,y in zip(coef,mid))
                # For the scalar K_1 at any real point in the cell, a disk
                # of radius q/2 gives |K_1^(4)|<=24*(2/q)^4*K_1,abs(q/2).
                rem=halves[i][s][2]*(step/q)**4
                # The Hermite remainder has divisor 4!*16; the factors
                # 24 and 2^4 of Cauchy's estimate cancel it exactly.
                err=rnd+rem+(1+sum(abs(x) for x in coef))*arb(2)**-44
                out[(k-FIRST)*BINS+i,s]=[*mid,bounds(err)[1],bounds(absdu)[1]]
    assert np.isfinite(out).all()
    np.save(PATH,out)


@njit(cache=True)
def row_at(q):
    mant,k=frexp(q);k-=1
    if k<FIRST or k>LAST:raise ValueError('secondary kernel table')
    # floor of (q/2^k-1)*BINS is exact except at a rounded integer.
    a=(mant*2-1)*BINS
    i=min(BINS-1,max(0,int(a)))
    return (k-FIRST)*BINS+i,a-i


@njit(cache=True)
def audit_sum(table,s,wt,q,delta):
    count=q.shape[1]//4
    out=np.zeros((count,3));err=np.zeros_like(out);mass=np.zeros_like(out)
    for i in range(len(wt)):
        for j in range(count):
            z=q[i,4*j];cell,u=row_at(z)
            # A rounded choice at a grid edge can be used from the adjacent
            # side after clamping; the coordinate error is bounded below.
            u=max(0.,min(1.,u))
            a,b,c,d,t,slope=table[cell,s]
            val=((d*u+c)*u+b)*u+a
            qe=delta[4*j]+abs(z)*2.**-44+2.**-800
            lo=np.nextafter(z-qe,-np.inf)
            # Use one full preceding cell for a rounding tie at the left edge.
            start=max(0,row_at(lo)[0]-1)
            assert lo>2.**FIRST
            se=t+(max(abs(b),abs(c),abs(d))*8+1)*2.**-43+table[start,s,5]*qe
            for k in range(3):
                v=q[i,4*j+1+k];dv=delta[4*j+1+k]
                t0=-wt[i]*val*v
                out[j,k]+=t0;mass[j,k]+=abs(t0)
                err[j,k]+=wt[i]*(abs(val)*dv+se*(abs(v)+dv))
    eps=(len(wt)+64)*2.**-48
    return out,(err+eps*mass)*(1+eps)+2.**-800


def gamma_samples(g,pack,axes):
    """Use column-by-node BLAS dots and independently bounded cubic kernels."""
    from itertools import product
    from binary_derivatives import frac
    from binary_fast import midrad
    shape=tuple(map(len,axes));n=np.prod(shape)
    table=np.load(PATH,mmap_mode='r')
    out=np.zeros((n,3));err=np.zeros_like(out);mass=np.zeros_like(out)
    for s,(low,high,wt,pos,floor) in enumerate(pack[0]):
        a,ar=midrad(low,high)
        vals=np.empty((len(pos),n,4,2))
        for h,(sector,pow0) in enumerate(pos):
            u,v=(frac(x)*(1-2*(s%2)) for x in g.lin[s][sector]);power=int(pow0)
            ab=[((u*x+v*y).exp()) for x,y in product(*axes[:2])]
            px=[x**power for x in axes[2]]
            dx=[power*x**(power-1) if power else arb(0) for x in axes[2]]
            for j,(e,k) in enumerate(product(ab,range(shape[2]))):
                z=e*px[k]
                vals[h,j]=[bounds(t) for t in (z,z*u,z*v,e*dx[k])]
        amax=abs(a).max(axis=0);emax=ar.max(axis=0)
        for i in range(0,n,12):
            b=vals[:,i:i+12].reshape(len(pos),-1,2)
            v,vr=midrad(b[:,:,0],b[:,:,1])
            q=a@v
            assert a.shape[1]<50
            e=(amax@(vr+abs(v)*2.**-43)+emax@(abs(v)+vr))*(1+2.**-42)+2.**-800
            z,r=audit_sum(table,s,wt,q,e)
            out[i:i+len(z)]+=z;err[i:i+len(z)]+=r;mass[i:i+len(z)]+=abs(z)
    return out.reshape(*shape,3),((err+2.**-44*mass)*(1+2.**-43)+2.**-800).reshape(*shape,3)


if __name__=='__main__':make_table()
