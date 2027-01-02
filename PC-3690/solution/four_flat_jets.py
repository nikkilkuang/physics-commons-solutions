"""Directional interval jets in the five orthogonal physical axes of a fixed flat."""
from functools import lru_cache
from itertools import combinations
import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from certify import PI,X4,X5
from four_flat_cover import AXES,DEN,scales
from kernel_table import FILE,down,up,mul,phi
from tail_bounds import split_upper

PAIRS=np.array(list(combinations(range(5),2)),np.int64)
KINDS=np.array([[1,2],[1,2],[4,-1],[5,-1]],np.int64)


@lru_cache(1)
def kernel():
    weights=np.zeros((4,2,2))
    for j,cs in enumerate(((4,-1),(-1,4),(4,0),(4,0))):
        for k,x in enumerate(cs):
            if x:weights[j,k]=bounds(arb(x)/(4*X4*X5))
    return np.load(FILE,mmap_mode='r'),weights


def subset(source,l,h,vc,rc):
    data=[];sums=[arb(0),arb(0)]
    for s,(Z,w,c) in enumerate(source):
        ls,_=scales(s%2,s//2,tuple(map(int,l)),tuple(map(int,h)))
        sc=np.nextafter(ls*c[0],-np.inf)
        # Ten nonnegative exact-integer products with outward scalar scales.
        val=(Z@sc)*(1-2.**-44)-2.**-800
        ok=val<=(vc if s<2 else rc**2)
        wl=w[ok].copy();data.append((Z[ok].copy(),wl,c))
        assert np.all(val[ok]>0)
        bins=np.frexp(val[ok])[1]-1
        sums[s//2]+=sum(int(wl[bins==k].sum())*arb(2)**(-3*int(k)) for k in np.unique(bins))
    v,p=split_upper(*sums,vc,rc)
    g=(arb(5)/4*6*v+6*p)/(X4*X5)
    j=(arb(5)/4*10*(PI*(vc+1)+1)*v+250*p)/(X4*X5)
    # e_i-e_j is a physical direction of norm sqrt(2); using four unit
    # Hessian errors also covers every unit transverse shear in this file.
    return data,np.array([bounds(2*g)[1],bounds(4*j)[1],bounds(4*j)[1]])


@njit(cache=True)
def sym_slot(table,kind,coe,labels,w,low,high,plane,side):
    result=np.zeros((3,10,2));sgn=1-2*side
    for n in range(len(w)):
        lo=np.empty(labels.shape[1]);hi=np.empty(labels.shape[1])
        x=np.zeros(5);y=np.zeros(5);ql=0.;qh=0.
        for k in range(len(lo)):
            lo[k]=max(0.,down(labels[n,k]*low[k]));hi[k]=up(labels[n,k]*high[k])
            ql=down(ql+lo[k]);qh=up(qh+hi[k])
            if plane:
                i,j=PAIRS[k]
                x[i]=down(x[i]+lo[k]);x[j]=down(x[j]+lo[k])
                y[i]=up(y[i]+hi[k]);y[j]=up(y[j]+hi[k])
            else:x[k]=lo[k];y[k]=hi[k]
        f1l=0.;f1h=0.;f2l=0.;f2h=0.
        for j,k in enumerate(kind):
            if k<0:continue
            a,b=mul(coe[j,0],coe[j,1],phi(table,k,1,qh,False),phi(table,k,1,ql,True))
            f1l=down(f1l-b);f1h=up(f1h-a)
            a,b=mul(coe[j,0],coe[j,1],phi(table,k,2,qh,False),phi(table,k,2,ql,True))
            f2l=down(f2l+a);f2h=up(f2h+b)
        for k in range(10):
            i,j=PAIRS[k]
            c0,c1=(lo[k],hi[k]) if plane else (0.,0.)
            a0=max(0.,down(x[i]-c1));a1=max(0.,up(y[i]-c0))
            b0=max(0.,down(x[j]-c1));b1=max(0.,up(y[j]-c0))
            # The common plane component cancels in Q_i-Q_j.
            dl=down(a0-b1);dh=up(a1-b0)
            fl,fh=mul(f1l,f1h,dl if sgn==1 else -dh,dh if sgn==1 else -dl)
            gl=down(w[n]*fl);gh=up(w[n]*fh)
            result[0,k,0]=down(result[0,k,0]+gl);result[0,k,1]=up(result[0,k,1]+gh)
            sl=max(0.,min(down(dl*dl),down(dh*dh))) if dl*dh>0 else 0.
            sh=up(max(dl*dl,dh*dh))
            a,b=mul(f2l,f2h,sl,sh)
            tl=max(0.,down(a0+b0));th=up(a1+b1)
            c,d=mul(f1l,f1h,tl,th)
            result[1,k,0]=down(result[1,k,0]+down(w[n]*down(a+c)))
            result[1,k,1]=up(result[1,k,1]+up(w[n]*up(b+d)))
            other_low=max(0.,down(down(down(ql-a1)-b1)-c1))
            other_high=max(0.,up(up(up(qh-a0)-b0)-c0))
            ll=max(0.,down(2*down(down(a0*b0)-up(c1*other_high))))
            hh=max(0.,up(2*up(up(a1*b1)-down(c0*other_low))))
            a,b=mul(f2l,f2h,ll,hh)
            c,d=mul(f1l,f1h,down(tl*.5),up(th*.5))
            result[2,k,0]=down(result[2,k,0]+down(w[n]*down(a+c)))
            result[2,k,1]=up(result[2,k,1]+up(w[n]*up(b+d)))
    return result


def jet(packet,l,h):
    d,err=packet;table,wts=kernel()
    out=np.zeros((3,10,2));l=tuple(map(int,l));h=tuple(map(int,h))
    for s,(Z,w,c) in enumerate(d):
        lo,hi=scales(s%2,s//2,l,h)
        lo=np.nextafter(lo*c[0],-np.inf);hi=np.nextafter(hi*c[1],np.inf)
        a=sym_slot(table,KINDS[s],wts[s],Z,w,lo,hi,s>=2,s%2)
        out[:,:,0]=np.nextafter(out[:,:,0]+a[:,:,0],-np.inf)
        out[:,:,1]=np.nextafter(out[:,:,1]+a[:,:,1],np.inf)
    out[:,:,0]=np.nextafter(out[:,:,0]-err[:,None],-np.inf)
    out[:,:,1]=np.nextafter(out[:,:,1]+err[:,None],np.inf)
    return out


def toward_mirror(l,h,i,j):
    a=l.copy();b=h.copy();m=(l[i]+l[j])//2;M=-((-h[i]-h[j])//2)
    a[i]=min(a[i],m);a[j]=min(a[j],m)
    b[i]=max(b[i],M);b[j]=max(b[j],M)
    return a,b


def feasible_point(l,h):
    m=(l+h)//2
    for j in np.argsort(h-l)[::-1]:
        d=m.sum()
        m[j]=min(h[j],max(l[j],m[j]-d))
    assert m.sum()==0
    return m


def mean_value(w,jac,l,h,m):
    # Coordinate origins and displacements have exact dyadic denominator DEN.
    def interval(z):return arb(z[0]).union(arb(z[1]))
    hs={tuple(p):interval(v) for p,v in zip(PAIRS,jac[1])}
    ind=[k for k,(i,j) in enumerate(PAIRS) if j==4]
    grad=[interval(w[0,k]) for k in ind]
    dz=[arb(int(a-b)).union(arb(int(c-b)))/DEN for a,c,b in zip(l,h,m)]
    H=[[None]*4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            H[i][j]=hs[(i,4)] if i==j else (hs[(i,4)]+hs[(j,4)]-hs[tuple(sorted((i,j)))])/2
        grad[i]+=sum(H[i][j]*dz[j] for j in range(4))
    for k,(i,j) in enumerate(PAIRS):
        z=(grad[i]-grad[j]) if j<4 else grad[i]
        if z>0 or z<0:return ['mean',k,list(bounds(z))]
    A=np.array([[float(H[i][j].mid()) for j in range(4)] for i in range(4)])
    eig,V=np.linalg.eigh(A)
    if eig[0]<0:
        b=[arb(x) for x in V[:,0]]
        val=sum(b[i]*H[i][j]*b[j] for i in range(4) for j in range(4))
        if val<0:return ['indefinite',list(map(float,V[:,0])),bounds(val)[1]]
    return None
