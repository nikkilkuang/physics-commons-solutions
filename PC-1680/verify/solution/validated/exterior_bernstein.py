"""Ranges for regular PS coefficients, with exact parameter Bernstein nets."""
from fractions import Fraction as F
from math import comb, factorial, lcm
import numpy as np
import sympy as sp

from enclose_ring_12 import LEFT, RIGHT, root_interval
from verify_ring_frame import bernstein, coords
from validated.adm_polynomials import rational_data


def down(a):
    return np.nextafter(a, -np.inf)


def up(a):
    return np.nextafter(a, np.inf)


class Interval:
    """Closed binary64 intervals. Each elementary operation is rounded outward."""
    __array_priority__=1000

    def __init__(self, a, b=None):
        self.lo=np.asarray(a,dtype=float)
        self.hi=self.lo if b is None else np.asarray(b,dtype=float)

    @staticmethod
    def value(a):
        return a if isinstance(a,Interval) else Interval(a)

    @staticmethod
    def exact(a):
        x=float(a)
        return Interval(down(x),up(x))

    def __add__(self,b):
        b=self.value(b)
        return Interval(down(self.lo+b.lo),up(self.hi+b.hi))

    __radd__=__add__

    def __neg__(self):
        return Interval(-self.hi,-self.lo)

    def __sub__(self,b):
        return self+-self.value(b)

    def __rsub__(self,b):
        return self.value(b)+-self

    def __mul__(self,b):
        b=self.value(b)
        a0,a1=self.lo*b.lo,self.lo*b.hi
        a2,a3=self.hi*b.lo,self.hi*b.hi
        return Interval(down(np.minimum(np.minimum(a0,a1),np.minimum(a2,a3))),
                        up(np.maximum(np.maximum(a0,a1),np.maximum(a2,a3))))

    __rmul__=__mul__

    def recip(self):
        bad=(self.lo<=0)&(self.hi>=0)
        return Interval(np.where(bad,-np.inf,down(1/self.hi)),np.where(bad,np.inf,up(1/self.lo)))

    def __truediv__(self,b):
        return self*self.value(b).recip()

    def __rtruediv__(self,b):
        return self.value(b)*self.recip()

    def sq(self):
        a,b=self.lo**2,self.hi**2
        return Interval(np.where((self.lo<=0)&(self.hi>=0),0,down(np.minimum(a,b))),up(np.maximum(a,b)))

    def root(self):
        # Used for quantities known nonnegative. Failure at a negative upper
        # endpoint propagates as nan and cannot certify a box.
        return Interval(np.maximum(0,down(np.sqrt(np.maximum(self.lo,0)))),up(np.sqrt(self.hi)))

    def absmax(self):
        return np.maximum(abs(self.lo),abs(self.hi))

    def __getitem__(self,idx):
        return Interval(self.lo[idx],self.hi[idx])


def choose(mask,a,b):
    return Interval(np.where(mask,a.lo,b.lo),np.where(mask,a.hi,b.hi))


class Jet:
    """Value, two first derivatives and three second derivatives at the base point."""
    def __init__(self,f,f0=0,f1=0,f00=0,f01=0,f11=0):
        self.v=tuple(Interval.value(z) for z in (f,f0,f1,f00,f01,f11))

    @staticmethod
    def lift(b):
        return b if isinstance(b,Jet) else Jet(b)

    def __add__(self,b):
        b=self.lift(b)
        return Jet(*(x+y for x,y in zip(self.v,b.v)))

    __radd__=__add__

    def __neg__(self):
        return Jet(*(-x for x in self.v))

    def __sub__(self,b):
        return self+-self.lift(b)

    def __rsub__(self,b):
        return self.lift(b)+-self

    def __mul__(self,b):
        if not isinstance(b,Jet):
            return Jet(*(a*b for a in self.v))
        f,fx,fy,fxx,fxy,fyy=self.v
        g,gx,gy,gxx,gxy,gyy=b.v
        return Jet(f*g,fx*g+f*gx,fy*g+f*gy,fxx*g+2*fx*gx+f*gxx,
                   fxy*g+fx*gy+fy*gx+f*gxy,fyy*g+2*fy*gy+f*gyy)

    __rmul__=__mul__

    def recip(self):
        f,fx,fy,fxx,fxy,fyy=self.v
        h=f.recip()
        hx,hy=-h*fx,-h*fy
        return Jet(h,h*hx,h*hy,h*(2*hx.sq()-h*fxx),h*(2*hx*hy-h*fxy),h*(2*hy.sq()-h*fyy))

    def __truediv__(self,b):
        return self*self.lift(b).recip()

    def __rtruediv__(self,b):
        return self.recip()*b

    def coord(self,x,j):
        # x and j depend on distinct affine coordinates.
        v,vx,vj,vxx,vxj,vjj=self.v
        _,dx,_,dxx,_,_=x.v
        _,_,dj,_,_,djj=j.v
        return Jet(v,vx*dx,vj*dj,vxx*dx.sq()+vx*dxx,vxj*dx*dj,vjj*dj.sq()+vj*djj)


def shape_box(n=32768):
    t=(LEFT-F(57,100*n),RIGHT-F(54,100*n))
    return ((root_interval(t[0])[0],root_interval(t[1])[1]),t)


def elevate(net,axis,target):
    a=np.moveaxis(net,axis,0)
    scale=1
    while len(a)<=target:
        n=len(a)
        b=np.zeros((n+1,*a.shape[1:]),dtype=object)
        for k in range(n):
            b[k]+=(n-k)*a[k]
            b[k+1]+=(k+1)*a[k]
        a=b
        scale*=n
    return np.moveaxis(a,0,axis),scale


class Bank:
    def __init__(self,box=None,*,fields=None):
        self.fields=rational_data() if fields is None else fields
        self.ids={}
        self.bounds=shape_box() if box is None else box
        domain=self.bounds+((F(-1),F(1)),(F(0),F(1)))
        polys={}
        for key,r in self.fields.items():
            ids=[]
            for p in (r.p,r.q):
                keyp=tuple((tuple(map(int,e)),int(c)) for e,c in p.terms())
                if keyp not in polys:
                    polys[keyp]=len(polys)
                ids.append(polys[keyp])
            self.ids[key]=ids
        degrees=tuple(max(max(e[k] for e,c in p) for p in polys) for k in (2,3))
        nets=[]
        for native in polys:
            p=sp.Poly.from_dict(dict(native),coords)
            deg=tuple(map(int,p.degree_list()))
            raw=bernstein(p,domain)
            scale=1
            for (lo,hi),d in zip(domain,deg):
                scale*=lcm(lo.denominator,hi.denominator)**d*lcm(*(comb(d,k) for k in range(d+1)))
            group=[]
            for dx,dj in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                if dx>deg[2] or dj>deg[3]:
                    group.append(np.zeros((2,degrees[0]+1,degrees[1]+1)))
                    continue
                v=np.diff(np.diff(raw,n=dx,axis=2),n=dj,axis=3)
                q=scale*2**dx
                coeff=factorial(deg[2])//factorial(deg[2]-dx)*factorial(deg[3])//factorial(deg[3]-dj)
                # Restriction and positive degree elevation commute with taking
                # any one fixed pair of physical parameters in its enclosure.
                hull=np.stack((v.min(axis=(0,1)),v.max(axis=(0,1))))*coeff
                hull,ex=elevate(hull,1,degrees[0]);hull,ej=elevate(hull,2,degrees[1])
                den=q*ex*ej
                fl=np.array([float(F(int(z),den)) for z in hull.flat]).reshape(hull.shape)
                group.append(np.stack((down(fl[0]),up(fl[1]))))
            nets.append(np.stack(group))
        self.net=np.stack(nets)

    def fields_at(self,net,keys=None):
        # First axis runs through the boxes. Endpoints are the last-but-two axis.
        low=net[:,:,:,0].min(axis=(-2,-1))
        high=net[:,:,:,1].max(axis=(-2,-1))
        vals=[Jet(*(Interval(low[:,i,k],high[:,i,k]) for k in range(6))) for i in range(low.shape[1])]
        return {key:vals[p]/vals[q] for key,(p,q) in self.ids.items() if keys is None or key in keys}


def half(net,axis):
    # Cumulative outward averages at dyadic midpoints.
    n=np.moveaxis(net,-2+axis,-1)
    left,right=np.empty_like(n),np.empty_like(n)
    target_axis=3 if axis==1 else 3
    for k in range(n.shape[-1]):
        left[...,k],right[...,-1-k]=n[...,0],n[...,-1]
        if n.shape[-1]>1:
            row=(n[...,:-1]+n[...,1:])*.5
            row[:,:,:,0]=down(row[:,:,:,0]); row[:,:,:,1]=up(row[:,:,:,1])
            n=row
    return np.moveaxis(left,-1,-2+axis), np.moveaxis(right,-1,-2+axis)


if __name__=="__main__":
    bank=Bank()
    print("polynomial and derivative Bernstein bank",bank.net.shape)
