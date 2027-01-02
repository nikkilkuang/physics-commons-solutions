"""Directed angular-derivative comparisons on the cubic 2+3 shear chart."""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,product
from math import factorial,gcd,isqrt,prod
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import arb,arb_mat,ctx

from ambient import bounds
from certify import PI,xi
from check_shear import plane_basis
from cubic_shear import basis,CYCLES
from parabolic23 import divisors
from shear_certificate import common_blocks,constant
from validated_value import evaluate_ball

UNIT=1<<32
Z5=arb(5).zeta()
Z4=arb(4).zeta()
Z2=arb(2).zeta()
R=10
CORE=Q(19,4)


def af(x):
    x=Q(x)
    return arb(x.numerator)/x.denominator


def shape_key(w):
    a,b=w[:3],w[3:]
    cr=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    area=gcd(*cr);c=gcd(*w)
    if area:
        return (2,sum(v*v for v in w),sum(v*v for v in cr),c,area//c)
    r=a if any(a) else b
    d=gcd(*r)
    prim=tuple(v//d for v in r)
    j=next(i for i,v in enumerate(prim) if v)
    bq=sum((v[j]//(c*prim[j]))**2 for v in (a,b))
    return (1,c,bq,*sorted(map(abs,prim)))


def within(s,d,lim):
    m=lim.numerator;g=lim.denominator
    t=m*m-g*g*s
    return (t>=0)&(t*t>=4*g**4*d)


@lru_cache(None)
def census():
    # Close all matrices up to nuclear norm R. The tail sum only needs
    # representatives with one sorted unsigned row and its orbit multiplicity.
    rows=np.array(list(product(range(-R,R+1),repeat=3)),np.int64)
    squares=(rows**2).sum(axis=1)
    near=defaultdict(int);core=[];counts=[0,0]
    for row in combinations_with_replacement(range(R+1),3):
        r=np.array(row,np.int64)
        s=sum(int(v)**2 for v in r)+squares
        d=(np.cross(r,rows)**2).sum(axis=1)
        inside=within(s,d,R)&(s>0)
        small=within(s,d,CORE)
        orbit=(2**sum(v!=0 for v in row)*6)//prod(factorial(v) for v in Counter(row).values())
        for rr in rows[inside & ~small]:
            w=row+tuple(map(int,rr))
            near[shape_key(w)]+=orbit*sum(map(abs,w))**2
        counts[1]+=orbit*int((inside&~small).sum())
    k=int(CORE)
    rr=rows[np.max(abs(rows),axis=1)<=k]
    qs=(rr**2).sum(axis=1)
    for a in rr:
        lead=next((t for t in a if t),0)
        if lead<0:continue
        s=qs+int(a@a);d=(np.cross(a,rr)**2).sum(axis=1)
        for b in rr[within(s,d,CORE)&(s>0)]:
            if lead==0 and next(t for t in b if t)<0:continue
            w=tuple(map(int,(*a,*b)));core.append((w,shape_key(w)))
    counts[0]=len(core)
    assert counts[1]%2==0
    return core,near,[counts[0],counts[1]//2]


@lru_cache(None)
def section(a,twos=4):
    # Determinant of the squared-norm matrix of a^perp equals a.a.
    v=plane_basis(a)
    p,q=map(lambda r:sum(x*x for x in r),v)
    b=sum(x*y for x,y in zip(*v))
    ds=p*q-b*b
    assert ds==sum(x*x for x in a)
    d=arb(ds).sqrt()
    # For both determinant-one metrics the same Euclidean tail bound applies.
    # Their smallest eigenvalues exceed d/(p+q).
    low=d/(p+q)
    cutoff=15
    while not PI*low*cutoff**2>32:cutoff+=1
    ex=arb(twos)/2
    total=1/(2*ex-2)-1/(2*ex)
    for h,k in [(ex,(p,b,q)),(1-ex,(q,-b,p))]:
        shells=Counter(k[0]*i*i+2*k[1]*i*j+k[2]*j*j
                       for i in range(cutoff+1) for j in range(-cutoff,cutoff+1) if i or j>0)
        for sq,mul in shells.items():
            x=PI*sq/d
            total+=mul*x.gamma_upper(h)/x**h
        z=PI*low*(cutoff+1)**2
        # J_2 and J_-1 are <= exp(-x) for x>2. There are 4k representatives on a square ring.
        ratio=arb(cutoff+2)/(cutoff+1)*(-PI*low*(2*cutoff+3)).exp()
        assert ratio<1
        tail=4*(cutoff+1)*(-z).exp()/(1-ratio)
        total+=arb(0).union(tail)
    return total/(xi(2*ex)*d**ex)


def singular(key):
    _,s,d,c,f=key
    p=arb(d).sqrt()
    sm=(s+2*p).sqrt()
    # The difference squared can equal zero exactly.
    diff=arb(0) if s*s==4*d else (s-2*p).sqrt()
    large=(sm+diff)/2
    return large,p/large


@lru_cache(None)
def gauss_nodes():
    # Four-point Gauss-Legendre integration normalized on [-1,1].
    a=(arb(6)/5).sqrt()
    pairs=[]
    for sign in (-1,1):
        t=((3+sign*2*a)/7).sqrt()
        w=(18-sign*arb(30).sqrt())/36
        pairs.extend([(-t,w),(t,w)])
    return pairs


def bessel_upper(z):
    return (PI/(2*z)).sqrt()*(-z).exp()*(1+3/(8*z))


def chi_upper(x,y):
    s=x+y
    return ((x*y*PI/(2*s)).sqrt()*(-s).exp()*(1+3/(8*x))*(1+3/(8*y))).upper()


@lru_cache(16384)
def quadrature_args(n):
    step=arb(3)/n
    return [( (step*(j+(1+t)/2)).cosh(),w*step/2 )
            for j in range(n) for t,w in gauss_nodes()]


def chi(x,y,n):
    # On a disk of radius 1/2 about any real midpoint in [0,3],
    # Re(cosh z)>7/8 and |cosh z|<17. Thus the degree-7 Taylor remainder
    # bounds the 4-point Gauss error independently of all numerical nodes.
    val=arb(0)
    for u,w in quadrature_args(n):
        val+=w*u*(x*u).bessel_k(1)*(y*u).bessel_k(1)
    q=arb(3)/n
    M=17*bessel_upper(7*x/8)*bessel_upper(7*y/8)
    err=6*M*q**8/(1-q)
    s=x+y;h=arb(3)
    # Convex tangent to cosh at 3 supplies the tail integral after t=sinh v.
    tail=(x*y).sqrt()*(1+3/(8*x))*(1+3/(8*y))*(-s*h.cosh()).exp()/(s*h.sinh())
    return 2*x*y/PI*(val+arb(0,err))+arb(0).union(tail)


def rank2_weight(key):
    _,_,_,c,d=key
    return 8*PI**3/(3*Z5*Z4)*sum(af(Q(gcd(i,d//j),(i*j)**2))
                                      for i in divisors(c) for j in divisors(d))


def lowhigh_ball(lower,upper):
    return lower.lower().union(upper.upper())


def chi_moments(x,y):
    s=x+y;k=s.bessel_k(0);r=k/s.bessel_k(1)
    def alpha(z):return max(arb(0),(3/(8*z)-15/(128*z*z)).lower())
    low=(1+r*alpha(x))*(1+r*alpha(y))
    high=(1+3/(8*x))*(1+3/(8*y))
    return (x*y).sqrt()*k*lowhigh_ball(low,high)


class Bounds:
    def __init__(self,rho_lo,rho_hi,r,dual=False,fast=False):
        self.dual=dual;self.fast=fast
        self.lo=rho_lo.lower();self.hi=rho_hi.upper();self.e=r.exp()

    @lru_cache(None)
    def coeff(self,key,core):
        lo,hi,e=self.lo,self.hi,self.e
        if self.dual:
            return self.dual_coeff(key,core)
        if key[0]==1:
            _,c,b,*a=key
            a=tuple(a);h=sum(t*t for t in a);N=c*arb(b*h).sqrt()
            z=lowhigh_ball(lo*N/e,hi*N*e)
            onep=8*PI**2/(3*Z5)*sum(af(Q(c,i**3)) for i in divisors(c))
            p=onep*(-z).exp()*(1+1/z)
            def power(k,ex):
                return lowhigh_ball((lo/(2*PI))**k/e**ex,(hi/(2*PI))**k*e**ex)
            one=p*arb(b).sqrt()/h*power(1,arb(5)/2)
            # Positive lower bound unnecessary in the shell outside the core.
            la=section(a) if core else arb(0).union(arb(22))
            three=(p*arb(h).sqrt()/b*la*power(2,arb(9)/2)+
                   8*PI**3*Z2/(3*Z5*Z4)*(-z).exp()*sum(af(Q(1,i)) for i in divisors(c)))
        else:
            a,b=singular(key)
            if core:
                # Pointwise monotonicity uses x K_1(x cosh v), for each argument.
                l=self.core_chi(key[1:3],False)
                h=self.core_chi(key[1:3],True)
                value=lowhigh_ball(l,h)
            else:
                value=arb(0).union(chi_upper(lo*a/e,lo*b/e))
            one=arb(0);three=rank2_weight(key)*value
        return three,Z5*(one+PI*three/15)

    @lru_cache(None)
    def core_chi(self,sp,upper):
        a,b=singular((2,*sp,1,1))
        rho=self.lo/self.e if upper else self.hi*self.e
        return chi_moments(rho*a,rho*b) if self.fast else chi(rho*a,rho*b,24)

    def dual_coeff(self,key,core):
        lo,hi,e=self.lo,self.hi,self.e
        scale=lowhigh_ball(lo/(2*PI),hi/(2*PI))
        def band(k):
            return lowhigh_ball(e**(-k),e**k)
        if key[0]==1:
            _,c,b,*a=key
            a=tuple(a);h=sum(t*t for t in a);N=c*arb(b*h).sqrt()
            zl=lo*N/e;zh=hi*N*e
            if core:
                K1=lowhigh_ball(zh.bessel_k(1),zl.bessel_k(1))
                K2=lowhigh_ball(zh.bessel_k(2),zl.bessel_k(2))
                sK=lowhigh_ball(zh*zh.bessel_k(1),zl*zl.bessel_k(1))
            else:
                k0=(PI/(2*zl)).sqrt()*(-zl).exp();k1=bessel_upper(zl)
                K1=arb(0).union(k1);K2=arb(0).union(k0+2*k1/zl)
                sK=arb(0).union(zl*k1)
            ds=divisors(c)
            base=16*PI**2/(3*Z5)
            one=(base*scale*band(2)*(arb(h)/b).sqrt()*K1*sum(af(Q(c,i*i)) for i in ds))
            la=section(a,3) if core else arb(0).union(arb(10))
            three=(base*scale**4*band(5)*K2/(b*h)*sum(af(Q(c*c,i**4)) for i in ds)+
                   4*PI**2/(3*Z5*Z4)*band(arb(5)/2)*la*arb(3).zeta()*
                   sum(af(Q(1,i*i)) for i in ds)*sK)
        else:
            _,s,d,c,f=key
            ps=arb(d).sqrt();N=(s+2*ps).sqrt()
            w=sum(af(Q(gcd(i,f//j),(i*j)**3)) for i in divisors(c) for j in divisors(f))
            if core:
                h=self.dual_kernel(s,d,True);l=self.dual_kernel(s,d,False)
            else:
                rt=lo/e;z=rt*N
                h=z*bessel_upper(z)+rt**2*ps*(PI/(2*z)).sqrt()*(-z).exp()
                l=0
            val=lowhigh_ball(arb(l),h)
            normal=arb(d)/(c*f)**2
            three=4*PI**2/(3*Z5*Z4)*w*band(arb(5)/2)*val/(normal*normal.sqrt())
            one=arb(0)
        return three,Z5*(one+PI*three/15)

    @lru_cache(None)
    def dual_kernel(self,s,d,upper):
        rt=self.lo/self.e if upper else self.hi*self.e
        p=arb(d).sqrt();z=rt*(s+2*p).sqrt()
        return z*z.bessel_k(1)+rt**2*p*z.bessel_k(0)


@lru_cache(None)
def comparison_mass(dual=False):
    rho=arb(2)
    b=(2*PI/rho)**(arb(6)/5);c=b**(arb(2)/3)
    B=arb_mat([[b,0],[0,b]]);C=arb_mat([[c if i==j else 0 for j in range(3)] for i in range(3)])
    H=common_blocks(B,C)
    F=evaluate_ball(H.inv() if dual else H,13,5.5)[0]
    # The k=3 constant terms at this reference cube are positive by (E),(F).
    ct=[0,0,0] if dual else constant(B,C,arb(0))
    return tuple((F[j]-ct[j]).upper() for j in (1,2))


def far(bd):
    # Compare the matrix coefficients against the single common cubic rho'=2.
    # Replacing rho by lo/e decreases every Bessel argument. The prefactors
    # are bounded by (hi/2)^2 e^(9r/2) when hi>=2 and lo/e>=2.
    d=bd.lo/bd.e-2
    assert d*R>2 and bd.hi>2
    k=(bd.hi/2)**(4 if bd.dual else 2)*bd.e**(5 if bd.dual else arb(9)/2)*R**2*(-d*R).exp()
    return [k*m for m in comparison_mass(bd.dual)]


def contract_int(t,mats):
    for i,m in enumerate(mats):
        bound=int(np.max(abs(t)))*int(np.sum(abs(m),axis=1).max())
        if bound>=2**61:t=t.astype(object);m=m.astype(object)
        t=np.moveaxis(np.tensordot(m,t,axes=(1,i)),0,i)
    return t


def exact_flow(core,weights):
    w=np.array([v for v,k in core],np.int64)
    co=np.array([weights[k] for v,k in core],np.int64)*(1-2*(w.sum(axis=1)%2))
    n=int(np.max(abs(w)))+1
    scale,(T,U)=basis(n)
    raw=[np.zeros((n+1,)*6,np.int64) for _ in range(4)]
    assert len(w)*int(abs(co).max())*12*n<2**62
    for i in range(6):
        mask=w[:,i]!=0;v=w[mask];c=co[mask]
        for sign in (-1,1):
            s=v.copy();s[:,i]+=sign
            ids=tuple(abs(s).T);coef=sign*v[:,i]*c
            np.add.at(raw[0],ids,coef)
            for cyc,t in zip(CYCLES,raw[1:]):
                np.add.at(t,ids,coef*np.sign(s[:,cyc]).prod(axis=1))
    A=contract_int(raw[0],[T]*6)
    G=[int(abs(contract_int(g,[U if i in ids else T for i in range(6)])).max())
       for g,ids in zip(raw[1:],CYCLES)]
    # All remaining operations are on exact arbitrary-precision integers.
    den=2*UNIT*scale**6
    ix=np.indices(A.shape);S=[4*j*(n-j) for j in ix];sden=n*(n-1)
    lhs=A.astype(object)*(6*sden**2);rhs=6*sden*sum(S).astype(object)*den
    for g,ids in zip(G,CYCLES):
        lhs-=g*sum(S[i]*S[j] for i,j in combinations(ids,2)).astype(object)
    inner=rhs>0
    assert np.all(lhs[~inner]==0)
    # Lower bound rounded downward to a dyadic rational.
    k=int(np.min((lhs[inner]*(1<<26))//rhs[inner]))
    return Q(k,1<<26),dict(degree=n,controls=int(A.size),corners=int((~inner).sum()),cycle_caps=G,
                             common_denominator=den,finite_lower=[k,1<<26])


def run(rlo,rhi,r,dual=False,fast=False):
    core,near,ct=census()
    bd=Bounds(rlo,rhi,r,dual,fast)
    totals=Counter()
    for w,key in core:totals[key]+=sum(map(abs,w))**2
    weights=[{},{}];errs=[arb(0),arb(0)];nearerr=[arb(0),arb(0)]
    for key,m in totals.items():
        for i,v in enumerate(bd.coeff(key,True)):
            z=round(float(v.mid()*UNIT))
            weights[i][key]=z
            errs[i]+=abs(v-arb(z)/UNIT)*m/6
    for key,m in near.items():
        for i,v in enumerate(bd.coeff(key,False)):
            nearerr[i]+=v.upper()*m/12 # both common signs
    tail=far(bd);rec=[]
    for i in range(2):
        k,z=exact_flow(core,weights[i])
        loss=errs[i].upper()+nearerr[i].upper()+tail[i]
        z.update(core_error=bounds(errs[i])[1],outer_error=bounds(nearerr[i])[1],tail_error=bounds(tail[i])[1],
                 derivative_lower=bounds(af(k)-loss)[0])
        rec.append(z)
    return dict(dual=dual,fast=fast,counts=ct,core_keys=len(totals),annular_keys=len(near),reference_mass=[bounds(v)[1] for v in comparison_mass(dual)],
                results=rec)


def rho(beta):
    return 2*PI/af(beta)**(arb(5)/6)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--beta',nargs=2,type=Q);p.add_argument('--radius',type=Q,default=Q(0))
    p.add_argument('--out',type=Path);p.add_argument('--dual',action='store_true');p.add_argument('--fast',action='store_true')
    a=p.parse_args();ctx.prec=160
    l,h=(rho(a.beta[1]),rho(a.beta[0])) if a.beta else (PI*arb(2).sqrt(),)*2
    assert (not a.beta or a.beta[0]<=a.beta[1]) and a.radius>=0
    t=perf_counter();z=run(l,h,af(a.radius),a.dual,a.fast)
    z.update(beta=list(map(str,a.beta)) if a.beta else '2^(3/5)',radius=str(a.radius),seconds=perf_counter()-t)
    if a.out:a.out.write_text(json.dumps(z,indent=2)+'\n')
    print(z,flush=True)
