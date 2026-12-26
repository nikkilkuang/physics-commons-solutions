"""Original five-dimensional equations on the modulated toric metric.

The overall AdS time scale is set to one at each evaluation point; only its
two logarithmic radial derivatives occur in the local invariant equations.
"""
import numpy as np
from numpy.polynomial import Chebyshev as Cheb
from scipy.linalg import solve
from radial_angular import normal


class Jet:
    """Values and symmetric second-order jets in (z,theta)."""
    __array_priority__=1000
    def __init__(self,v,z=0.,h=0.,zz=0.,zh=0.,hh=0.):
        self.v=v
        self.z=z
        self.h=h
        self.zz=zz
        self.zh=zh
        self.hh=hh

    @staticmethod
    def cast(other):
        return other if isinstance(other,Jet) else Jet(other)

    def __add__(self,other):
        o=self.cast(other)
        return Jet(self.v+o.v,self.z+o.z,self.h+o.h,
                   self.zz+o.zz,self.zh+o.zh,self.hh+o.hh)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.v,-self.z,-self.h,-self.zz,-self.zh,-self.hh)
    def __sub__(self,other): return self+(-self.cast(other))
    def __rsub__(self,other): return self.cast(other)+(-self)
    def __mul__(self,other):
        o=self.cast(other)
        return Jet(self.v*o.v,self.z*o.v+self.v*o.z,self.h*o.v+self.v*o.h,
                   self.zz*o.v+2*self.z*o.z+self.v*o.zz,
                   self.zh*o.v+self.z*o.h+self.h*o.z+self.v*o.zh,
                   self.hh*o.v+2*self.h*o.h+self.v*o.hh)
    __rmul__=__mul__
    def compose(self,val,d1,d2):
        return Jet(val,d1*self.z,d1*self.h,d1*self.zz+d2*self.z**2,
                   d1*self.zh+d2*self.z*self.h,d1*self.hh+d2*self.h**2)
    def __pow__(self,ex):
        if ex==1: return self
        return self.compose(self.v**ex,ex*self.v**(ex-1),ex*(ex-1)*self.v**(ex-2))
    def __truediv__(self,other): return self*(self.cast(other)**-1)
    def __rtruediv__(self,other): return self.cast(other)*(self**-1)


def jl(f): return f.compose(np.log(f.v),1/f.v,-1/f.v**2)
def je(f): return f.compose(np.exp(f.v),np.exp(f.v),np.exp(f.v))
def js(f): return f.compose(np.sin(f.v),np.cos(f.v),-np.sin(f.v))
def jc(f): return f.compose(np.cos(f.v),-np.sin(f.v),-np.cos(f.v))


def derivatives(grid,points,lo,hi):
    polys=[Cheb.basis(j,domain=[lo,hi]) for j in range(len(grid))]
    A=np.array([p(grid) for p in polys])
    return [solve(A,np.array([p.deriv(j)(points) for p in polys])).T for j in range(3)]


class FieldTable:
    def __init__(self,S=1.,a=-10/171,n=33,m=15,extent=np.log(2)):
        self.S,self.a,self.extent=S,a,extent
        self.tgrid=extent*(1-np.cos(np.pi*np.arange(m)/(m-1)))/2
        self.xgrid=(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
        self.values=np.empty((5,m,n))
        self.kap=np.empty(m)
        self.v=np.empty(m)
        for j,t in enumerate(self.tgrid):
            _,V,self.kap[j],self.v[j],_=normal(t,S,a,n)
            self.values[:,j,:]=V

    def jets(self,t,x,eps):
        T=derivatives(self.tgrid,t,0.,self.extent)
        D=derivatives(self.xgrid,x,0.,1.)
        tj=t[:,None]
        xj=x[None,:]
        st=np.sqrt(xj*(1-xj))
        dx=2*st
        dxx=2*(1-2*xj)
        v=eps*(T[0]@self.v)[:,None]
        vt=eps*(T[1]@self.v)[:,None]
        kappa=2+eps*(T[0]@self.kap)[:,None]
        kt=eps*(T[1]@self.kap)[:,None]
        def one(arr):
            def p(i,j):return eps*(T[i]@arr@D[j].T)
            return Jet(p(0,0),v*p(1,0),dx*p(0,1),
                       v*vt*p(1,0)+v**2*p(2,0),v*dx*p(1,1),
                       dxx*p(0,1)+dx**2*p(0,2))
        return [one(a) for a in self.values],Jet(tj,v,0.,v*vt),Jet(xj,0.,dx,0.,0.,dxx),Jet(0.,kappa,0.,v*kt)


def components(fj,t,x,clock):
    n,d,U,A,b=fj
    st=(x*(1-x))**.5
    r=je(A-t)
    sb=js(st*b)
    cb=jc(st*b)
    den=(1-x)+r*r*x-2*r*st*sb
    V=r*st*cb/den
    C=(r*r*x-r*st*sb)/den
    # Warp logs in the five-dimensional metric; radial and polar base is isothermal.
    base=d+jl(den)-jl(r)-jl(cb)
    warp0=clock+n-np.log(2)+base-d
    warp1=(jl(x)+jl(r)+jl(cb)-jl(den)+3*t+U)/2
    warp2=(jl(1-x)+jl(r)+jl(cb)-jl(den)-3*t-U)/2
    return base,[warp0,warp1,warp2],C*(np.sqrt(3)/2),V


def constitutive(b,a):
    """Root continuous from f=b; also df/db of the quartic constitutive law."""
    f=b.copy()
    for j in range(8):
        f-=(f+4*a*f**3-b)/(1+12*a*f**2)
    assert np.min(1+12*a*f**2)>0 and np.max(abs(f+4*a*f**3-b))<2e-12
    return f,1/(1+12*a*f*f)


def physical_residual(fj,t,x,clock,s,a):
    c,w,chi,V=components(fj,t,x,clock)
    # Orthogonal orthonormal residuals R_ij-T_ij, returned as mixed eigenvalues
    # on the diagonal and orthonormal R_ztheta off the diagonal.
    W=sum(w,Jet(0.))
    inv=np.exp(-2*c.v)
    bnorm=np.sqrt(inv*(chi.z**2+chi.h**2))/V.v
    f,df=constitutive(bnorm,a)
    T0=-4*f**2/3-4*a*f**4-4*s
    Ta=2*f**2/3+4*a*f**4-4*s
    coeff=-2*(1+4*a*f**2)*f**2/(chi.h**2+chi.z**2)
    result=[]
    for v,tr in zip(w,(T0,Ta,Ta)):
        result.append(-inv*(v.zz+v.hh+v.z*W.z+v.h*W.h)-tr)
    lapc=c.zz+c.hh
    result.append(-inv*(lapc+W.zz-c.z*W.z+c.h*W.h+sum(v.z**2 for v in w))
                  -Ta-coeff*chi.h**2)
    result.append(-inv*(lapc+W.hh+c.z*W.z-c.h*W.h+sum(v.h**2 for v in w))
                  -Ta-coeff*chi.z**2)
    result.append(-inv*(W.zh-c.h*W.z-c.z*W.h+sum(v.z*v.h for v in w))
                  +coeff*chi.h*chi.z)
    # Electric closure dF=0; closed magnetic D enforces fixed charge exactly.
    bz=bnorm*(-c.z-V.z/V.v+(chi.z*chi.zz+chi.h*chi.zh)/(chi.z**2+chi.h**2))
    bh=bnorm*(-c.h-V.h/V.v+(chi.z*chi.zh+chi.h*chi.hh)/(chi.z**2+chi.h**2))
    dln=df/f-1/bnorm
    maxwell=inv*(chi.zz+chi.hh+(W.z-2*V.z/V.v+dln*bz)*chi.z
                 +(W.h-2*V.h/V.v+dln*bh)*chi.h)
    result.append(maxwell)
    return np.asarray(result)


if __name__=='__main__':
    t=np.linspace(0,np.log(2),13)
    x=(1-np.cos(np.pi*(np.arange(29)+.5)/29))/2
    model=FieldTable(n=41,m=19)
    for eps in (0.,.004,.002,.001,.0005,.00025):
        rr=physical_residual(*model.jets(t,x,eps),eps*model.S,eps*model.a)
        print('eps',eps,'component maxima',np.max(abs(rr),axis=(1,2)))
