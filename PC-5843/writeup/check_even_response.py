"""Exact Legendre inverse certificate for the unrestricted second-order STU response."""
from fractions import Fraction as F
from functools import lru_cache
from collections import defaultdict

import sympy as sp


class Interval:
    """Closed rational interval, with exact endpoint operations."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo, self.hi = F(lo), F(lo if hi is None else hi)
        assert self.lo <= self.hi

    @staticmethod
    def convert(other):
        return other if isinstance(other, Interval) else Interval(other)

    def __add__(self, other):
        other = self.convert(other)
        return Interval(self.lo+other.lo,self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi,-self.lo)

    def __sub__(self,other):
        return self+-self.convert(other)

    def __rsub__(self,other):
        return self.convert(other)+-self

    def __mul__(self,other):
        if isinstance(other, Column):
            return NotImplemented
        other = self.convert(other)
        bounds=[v*w for v in (self.lo,self.hi) for w in (other.lo,other.hi)]
        return Interval(min(bounds),max(bounds))

    __rmul__=__mul__

    def __truediv__(self,other):
        other=self.convert(other)
        if other.lo<=0<=other.hi:
            raise ZeroDivisionError
        return self*Interval(1/other.hi,1/other.lo)

    def __rtruediv__(self,other):
        return self.convert(other)/self

    def __pow__(self,n):
        if not n:
            return Interval(1)
        vals=[self.lo**n,self.hi**n]
        if n%2==0 and self.lo<=0<=self.hi:
            vals.append(F(0))
        return Interval(min(vals),max(vals))

    def magnitude(self):
        return max(abs(self.lo),abs(self.hi))

    def is_zero(self):
        return self.lo==self.hi==0


class Column:
    """Shifted Legendre coefficients multiplied by theta**order."""
    def __init__(self, basis, order, terms):
        self.basis,self.order=basis,order
        self.terms={i:Interval.convert(v) for i,v in terms.items()
                    if not Interval.convert(v).is_zero()}

    def __mul__(self,c):
        return Column(self.basis,self.order,{i:c*v for i,v in self.terms.items()})

    __rmul__=__mul__

    def at(self,order):
        assert order>=self.order
        if order==self.order:
            return self
        factor=self.basis.theta**(order-self.order)
        return Column(self.basis,order,{i:factor*v for i,v in self.terms.items()})

    def __add__(self,other):
        order=max(self.order,other.order)
        terms=self.at(order).terms.copy()
        for i,v in other.at(order).terms.items():
            terms[i]=terms.get(i,0)+v
        return Column(self.basis,order,terms)

    def __sub__(self,other):
        return self+other*(-1)

    def norm(self):
        return sum(v.magnitude() for v in self.terms.values())


class Basis:
    """Legendre coefficients on j+offset for theta=1/(j+1)."""
    def __init__(self,theta,A,B):
        self.theta,self.A,self.B=theta,A,B
        self.unit=Column(self,0,{0:1})
        self.cache={}

    def angular(self,u,mode):
        increase={"height":0,"gradient":1,"laplace":2}[mode]
        terms=defaultdict(lambda:Interval(0))
        t=self.theta
        for k,v in u.terms.items():
            key=(k,mode)
            if key not in self.cache:
                m=1+(k-1)*t
                mp=1+k*t
                den=2+(2*k-1)*t
                if mode=="height":
                    weights={k+1:mp/den,k-1:m/den}
                elif mode=="gradient":
                    h=m*mp/den
                    weights={k-1:h,k+1:-h}
                else:
                    weights={k:m*mp}
                self.cache[key]=weights
            for i,w in self.cache[key].items():
                terms[i]+=w*v
        return Column(self,u.order+increase,terms)

    def y(self,u):
        return self.angular(u,"height")

    def L(self,u):
        lap=self.angular(u,"laplace")
        return self.A*lap+self.B*self.y(lap)-self.B*self.angular(u,"gradient")

    def Z(self,u):
        grad=self.angular(u,"gradient")
        return self.A*grad+self.B*self.y(grad)

    def times(self,poly,u):
        result=Column(self,u.order,{})
        for c in reversed(poly):
            result=self.y(result)+c*u
        return result


@lru_cache(None)
def background(A,B):
    y=sp.Symbol('y')
    G=(1-y*y)*(A+B*y)
    Q=1-A-3*B*y
    def L(u):
        return -(G*u.diff(y)).diff(y)
    r=-2*Q
    w=-L(r)/2
    polys={}
    def put(name,expr):
        polys[name]=tuple(F(v) for v in reversed(sp.Poly(expr,y).all_coeffs()))
    for name,expr in [('r',r),('w',w),('q',Q),('rq',r*Q),('c0',(1-G.diff(y,2))/3)]:
        put(name,expr)
        put(name+'p',expr.diff(y))
        put('L'+name,L(expr))
    return polys


def operators(basis,n=2):
    p=background(basis.A,basis.B)
    L,Z=basis.L,basis.Z
    mul=lambda name,u:basis.times(p[name],u)
    def T(s,u):
        return (s*(s+1))*u-L(u)
    def gravity(u):
        v=(n+1)**2*u
        h=(n+1)*u-L(u)
        trace=v+h
        fv=F(-n*n,2)*trace
        fh=F(-1,2)*(n*trace-L(trace))
        r1=2*(fv+fh+mul('q',h))
        def contracted(s,name):
            return (s*s*mul(name,v)+s*mul(name,h)-mul('L'+name,h)
                    +2*(n+1)*s*mul(name+'p',Z(u)))
        w1=F(1,2)*(T(n-1,r1)-contracted(-1,'r'))+F(8,3)*mul('q',fv)
        bh=fh+mul('q',h-v)
        cross=F(-n,2)*Z(trace)+(n+1)*mul('q',Z(u))
        j1=-1*mul('r',fv)+mul('rp',cross)
        def derivative_flux(name,f):
            return mul(name+'p',Z(f))-mul(name,L(f))
        j2=(F(n,2)*derivative_flux('r',trace)-(n+1)*derivative_flux('rq',u)
            +mul('rp',Z(bh))-mul('Lr',bh)-derivative_flux('q',r1))
        value=(T(n-2,w1)-contracted(-2,'w')+2*mul('w',trace)-mul('Lw',trace)
               -(1-n)*j1+j2)
        return F(-1,24)*value
    def mixed(u):
        return (n**4-n*n)*u+2*n*n*L(u)-3*L(L(u))
    def maxwell(u):
        v=L(u)-n*n*u
        return L(v)-n*n*v-n*n*mul('c0',u)
    return gravity,mixed,maxwell


A,B=F(3,10),F(1,1000)
d0=F(-2,75)
# The narrow interval certified in (221) lies strictly inside this exact interval.
d_range=Interval(d0-F(1,500000),d0+F(1,500000))


def column_bound(theta,zero_anisotropy=False):
    """Both column sums of (A-A0) A0^-1; domain weights cancel in this product."""
    anisotropy=0 if zero_anisotropy else B
    d=Interval(d0) if zero_anisotropy else d_range
    b=Basis(theta,A,anisotropy)
    H,bfun,M=operators(b)
    u=b.unit
    L2=b.L(b.L(u))
    BB=bfun(u)
    cols=[[(H(u)-3*d*d*L2).at(8), (F(1,3)*d*BB).at(8)],
          [(-d*BB).at(4), (M(u)-16*d*u).at(4)]]
    z=A*(1-theta)
    t2,t4,t8=theta**2,theta**4,theta**8
    # z denotes theta² times the homogeneous angular eigenvalue.
    homH=(75*z**4-1290*z**3*t2+6707*z**2*t4-11640*z*t2*t4+5040*t8)/3600
    homB=12*t4+8*z*t2-3*z**2
    a0=homH-3*d0*d0*t4*z**2
    b0=-d0*homB
    c0=d0*t4*homB/3
    e0=(z-4*t2)**2-4*(F(8,15)+4*d0)*t4
    det=a0*e0-b0*c0
    inv=((e0/det,-c0/det),(-b0/det,a0/det))
    # Subtract the homogeneous matrix on each column before normalization.
    for col,weights in zip(cols,[(a0,c0),(b0,e0)]):
        for i,k in enumerate(weights):
            base=Column(b,col[i].order,{0:k})
            col[i]=Column(b,0,(col[i]-base).terms)
    bounds=[]
    for s0,s1 in inv:
        bounds.append(sum((s0*cols[0][i]+s1*cols[1][i]).norm() for i in (0,1)))
    return max(bounds)


def inverse_certificate():
    finite=[]
    for j in range(12):
        theta=Interval(F(1,j+1))
        assert column_bound(theta,True)==0
        bound=column_bound(theta)
        assert bound<F(6,25)
        finite.append(bound)
    print("Twelve finite-degree column bounds have maximum below 0.24:",
          float(max(finite)))
    endpoints=[F(0),F(1,26),F(3,52),F(1,13)]
    tail=[column_bound(Interval(lo,hi)) for lo,hi in zip(endpoints,endpoints[1:])]
    assert all(bound<F(29,50) for bound in tail)
    print("Tail interval bounds are strictly below 0.58:",[float(x) for x in tail])


def check_degree(j,n=2):
    y=sp.Symbol("y")
    G=(1-y*y)*(A+B*y)
    u=sp.legendre(j,y)
    dt,dpsi,dy,dphi=[sp.eye(4)[:,i] for i in range(4)]
    sigma=dpsi+y*dphi
    square=lambda v:v*v.T
    metric=square(dt)+square(sigma)+square(dy)/G+G*square(dphi)
    metric_inv=(square(dt)+square(dpsi)+G*square(dy)+square(dphi-y*dpsi)/G)
    wedge=lambda a,b:a*b.T-b*a.T
    J=wedge(dt,sigma)+wedge(dy,dphi)
    dc=(n+1)*u*sigma+G*u.diff(y)*dphi
    dJ=(n+1)*wedge(dt,dc)+wedge(dy,dc.diff(y))
    variation=(-dJ*metric_inv*J).applyfunc(sp.cancel)
    assert variation==variation.T
    inv_var=(-metric_inv*variation*metric_inv).applyfunc(sp.cancel)
    volume_var=sp.cancel(sp.trace(metric_inv*variation)/2)
    D=range(4)
    def diff(i,p,v):
        if i==0:
            return p*v
        if i==2:
            return v.diff(y)
        return sp.S.Zero
    def lowered(g,p):
        return [[[ (diff(i,p,g[l,k])+diff(k,p,g[i,l])-diff(l,p,g[i,k]))/2
                 for k in D] for i in D] for l in D]
    dg,dk=lowered(metric,1),lowered(variation,n+1)
    def gamma(i,k,l,first):
        value=sum(metric_inv[i,z]*(dk if first else dg)[z][k][l] for z in D)
        if first:
            value+=sum(inv_var[i,z]*dg[z][k][l] for z in D)
        return sp.cancel(value)
    gamma0={(i,k,l):gamma(i,k,l,False) for i in D for k in D for l in D}
    gamma1={(i,k,l):gamma(i,k,l,True) for i in D for k in D for l in D}
    def ricci(i,k,first):
        gam=gamma1 if first else gamma0
        power=n if first else 0
        value=sum(diff(l,power,gam[l,i,k])-diff(k,power,gam[l,i,l]) for l in D)
        for l in D:
            for z in D:
                value+=gam[l,l,z]*gamma0[z,i,k]-gam[l,k,z]*gamma0[z,i,l]
                if first:
                    value+=gamma0[l,l,z]*gam[z,i,k]-gamma0[l,k,z]*gam[z,i,l]
        return sp.cancel(value)
    r0=sp.Matrix(4,4,lambda i,k:ricci(i,k,False))
    r1=sp.Matrix(4,4,lambda i,k:ricci(i,k,True))
    ric0=(metric_inv*r0).applyfunc(sp.cancel)
    ric1=(metric_inv*r1+inv_var*r0).applyfunc(sp.cancel)
    R0,R1=map(sp.trace,(ric0,ric1))
    def divergence(matrix0,matrix1,degree,s0,s1,weight):
        def gradient(s,p):
            return sp.Matrix([diff(i,p,s) for i in D])
        flux0=(matrix0*gradient(s0,weight)).applyfunc(sp.cancel)
        flux1=((matrix1+volume_var*matrix0)*gradient(s0,weight)
               +matrix0*gradient(s1,weight+n)).applyfunc(sp.cancel)
        v0=sum(diff(i,2+degree+weight,flux0[i]) for i in D)
        v1=sum(diff(i,2+degree+weight+n,flux1[i]) for i in D)-volume_var*v0
        return sp.cancel(v0),sp.cancel(v1)
    d0,d1=divergence(metric_inv,inv_var,-1,R0,R1,-1)
    W0=sp.cancel(d0/2+sp.Rational(2,3)*sp.trace(ric0*ric0)-R0**2/3)
    W1=sp.cancel(d1/2+sp.Rational(4,3)*sp.trace(ric0*ric1)-2*R0*R1/3)
    w0,w1=divergence(metric_inv,inv_var,-1,W0,W1,-2)
    rhi0=(ric0*metric_inv).applyfunc(sp.cancel)
    rhi1=(ric1*metric_inv+ric0*inv_var).applyfunc(sp.cancel)
    d0,d1=divergence(rhi0,rhi1,-2,R0,R1,-1)
    assert sp.cancel(w0+d0)==0
    measured=sp.cancel(-(w1+d1)/24)
    basis=Basis(Interval(F(1,j+1)),A,B)
    column=operators(basis,n)[0](basis.unit)
    predicted=0
    for k,h in column.terms.items():
        assert h.lo==h.hi
        predicted+=h.lo*(j+1)**column.order*sp.legendre(j+k,y)
    assert sp.cancel(measured-predicted)==0,(measured,predicted)
    print("Full coordinate Ricci and divergence agree exactly on degree",j,
          "with output degree",sp.degree(measured,y),flush=True)


if __name__=="__main__":
    inverse_certificate()
    check_degree(3)
