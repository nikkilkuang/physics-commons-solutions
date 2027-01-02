"""Independent shear derivative audit by differentiating the averaged energy polynomial."""
import argparse,json
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,product
from math import comb,gcd,isqrt,lcm
from pathlib import Path
from time import perf_counter
import numpy as np
import sympy as sp
from numba import njit
from flint import arb,ctx

from ambient import bounds
from certify import PI
from flat_support import DATA

PS=arb.pi()
Z=arb(5).zeta();Z4=arb(4).zeta()
CYC=[(i,j,3+i,3+j) for i,j in combinations(range(3),2)]


def a(x):
    z=Q(x);return arb(z.numerator)/z.denominator


def ball(l,h):
    return l.lower().union(h.upper())


def powers(b,r):
    return ball((b**(-r)).lower(),(b**r).upper())


def rs(x):
    return 2*PS/a(x)**(arb(5)/6)


def canon(row):
    i=next(z for z in row if z)
    return tuple(z if i>0 else -z for z in row)


@njit(cache=True)
def tails(rows,order=32):
    # Store one histogram for all oriented signed matrices. Exact bin edges
    # use the Frobenius norm and the sum of the squared 2x2 minors.
    out=np.zeros((2,12*order+1,7),dtype=np.int64)
    total=0
    sq=np.sum(rows*rows,axis=1);w1=np.sum(np.abs(rows),axis=1)
    for i in range(len(rows)):
        A=rows[i];ns=sq[i]
        for j in range(len(rows)):
            B=rows[j];s=ns+sq[j]
            if s>144 or not s:continue
            t=ns*sq[j]-(A[0]*B[0]+A[1]*B[1]+A[2]*B[2])**2
            if 361-16*s>=0 and (361-16*s)**2>=1024*t:continue
            if (144-s)**2<4*t:continue
            v=int(order*np.sqrt(s+2*np.sqrt(t)))
            # Correct the bin, including exact inner/outer endpoints.
            while v and (v*v-order**2*s>0 and (v*v-order**2*s)**2>4*order**4*t):v-=1
            # The exact test for N >= (v+1)/order has two alternatives.
            while True:
                z=(v+1)**2-order**2*s
                if z<=0 or z*z<=4*order**4*t:v+=1
                else:break
            k=0
            for n in A:k=np.gcd(k,abs(n))
            for n in B:k=np.gcd(k,abs(n))
            # Only rank two uses content to sharpen the arithmetic bound.
            h=(w1[i]+w1[j])**2
            out[int(t>0),v,k if t>0 else 0]+=h
            total+=1
    return out,total


@lru_cache(None)
def histogram():
    rows=np.array([v for v in product(range(-12,13),repeat=3) if sum(z*z for z in v)<=144],np.int64)
    return tails(rows)


def tail_bounds(rlo,rhi,r,dual):
    hist,count=histogram();e=r.exp();p=(rlo/e).lower();h=rhi.upper()
    v1=arb(0);v3=arb(0)
    for k in range(hist.shape[1]):
        if not np.any(hist[:,k]):continue
        lo=arb(k)/32;hi=arb(k+1)/32
        zl=p*lo;zh=p*hi;ex=(-zl).exp()
        k0=(PS/(2*zl)).sqrt()*ex;k1=k0*(1+3/(8*zl))
        fp=h/(2*PS);base=8*PS**2/(3*Z)
        t=int(hist[0,k,0])/arb(12)
        # |a|,c|b| and c|a| are all bounded by N. The binary section
        # has primitive unoriented inverse fourth-power mass < 8, inverse cube < 10.
        if dual:
            v1+=t*2*base*fp*e**2*arb(2).zeta()*hi*k1
            v3+=t*(2*base*fp**4*e**5*hi**2*Z4*(k0+2*k1/zl)+
                   4*PS**2/(3*Z*Z4)*e**(arb(5)/2)*10*arb(3).zeta()*arb(2).zeta()*zh*k1)
        else:
            v1+=t*base*fp*e**(arb(5)/2)*hi*arb(3).zeta()*ex*(1+1/zl)
            v3+=t*(base*fp**2*e**(arb(9)/2)*hi*arb(3).zeta()*8*ex*(1+1/zl)+
                   8*PS**3*arb(2).zeta()/(3*Z*Z4)*hi*ex)
        for c in range(1,7):
            weight=int(hist[1,k,c])/arb(12)
            if not weight:continue
            if dual:
                div=arb(3).zeta()*sum(a(Q(1,i*i)) for i in range(1,c+1) if c%i==0)
                v3+=weight*4*PS**2/(3*Z*Z4)*e**(arb(5)/2)*div*(zh*k1+zh**2*k0/4)
            else:
                div=arb(2).zeta()*sum(a(Q(1,i)) for i in range(1,c+1) if c%i==0)
                chi=(PS*zh/8).sqrt()*ex*(1+3*hi/(8*p)+9/(64*p**2))
                v3+=weight*8*PS**3/(3*Z*Z4)*div*chi
    # Beyond 12 all cosine coefficients of either objective are < 3000(1+N)^3 exp(-4N).
    assert p>4 and h*e<6 and e**5<a(Q(11,10))
    far=3000*14**3*13**2*27**6*(-arb(48)).exp()
    return [v3+far,Z*(v1+PS*v3/15)+far]


@lru_cache(None)
def raw_modes():
    out=[];group=Counter()
    for w in product(range(-4,5),repeat=6):
        if next((v for v in w if v),0)<=0:continue
        a1=w[:3];b1=w[3:];g=tuple(a1[(j+1)%3]*b1[(j+2)%3]-a1[(j+2)%3]*b1[(j+1)%3] for j in range(3))
        s=sum(i*i for i in w);p=sum(i*i for i in g)
        if (361-16*s)<0 or (361-16*s)**2<1024*p:continue
        c=gcd(*w)
        if p:
            d=gcd(*g)//c
            key=(2,s,p,c,d)
        else:
            col=next((a1[j],b1[j]) for j in range(3) if a1[j] or b1[j])
            b=tuple(v//gcd(*col) for v in col)
            j=next(i for i,v in enumerate(b) if v)
            v=tuple(x//(b[j]*c) for x in (a1,b1)[j])
            key=(1,c,sum(x*x for x in b),*sorted(map(abs,v)))
        out.append((w,key));group[key]+=sum(map(abs,w))**2
    return out,group


@lru_cache(None)
def sector(axis,ex):
    # Euclidean disk and the integer equation axis.u=0, without a plane basis.
    M=384
    i,j,k=axis
    u,v=np.meshgrid(np.arange(-M,M+1,dtype=np.int64),np.arange(-M,M+1,dtype=np.int64),indexing='ij')
    num=-i*u-j*v;n=num//k
    sq=u*u+v*v+n*n
    keep=(k*n==num)&(sq<=M*M)&((u>0)|((u==0)&(v>0)))&(np.gcd(np.gcd(abs(u),abs(v)),abs(n))==1)
    # When the first two entries vanish, the last is zero because k>0.
    qs,ct=np.unique(sq[keep],return_counts=True)
    total=sum((int(m)/arb(int(z))**(arb(ex)/2) for z,m in zip(qs,ct)),arb(0))
    tail=arb(ex)/2*sum(a(Q(t,(ex-h)*M**(ex-h))) for h,t in enumerate([1,4,4]))
    return total+arb(0).union(tail)


def bk(k,z):
    # Laplace representation and the two alternating Taylor polynomials of
    # sqrt(1+v) or (1+v)^(-1/2). Bounds apply at all positive arguments.
    coeff=arb(1);t=arb(1);lo=arb(0);hi=arb(2)
    for n in range(1,9):
        coeff*=arb(4*k*k-(2*n-1)**2)/(8*n)
        t+=coeff/z**n
        if (k==0 and n%2) or (k==1 and n%2==0):lo=max(lo,t.lower())
        else:hi=min(hi,t.upper()) if k==0 or n>1 else t.upper()
    if k==0:hi=min(arb(1),hi)
    else:lo=max(arb(1),lo)
    return (PS/(2*z)).sqrt()*(-z).exp()*ball(lo,hi)


@lru_cache(None)
def riemann_nodes():
    return [(arb(i)/80).cosh() for i in range(201)]


def chi_bound(x,y):
    # A second integration, with no complex quadrature or numerical K calls.
    # Monotone exp is integrated against the endpoint bounds of its two factors.
    u=riemann_nodes();s=x+y;val=arb(0)
    for l,h in zip(u,u[1:]):
        def fac(z):
            lo=max(arb(1),(1+3/(8*z*h)-15/(128*(z*l)**2)).lower())
            hi=(1+3/(8*z*l)).upper()
            return ball(lo,hi)
        val+=ball((-s*h).exp(),(-s*l).exp())*fac(x)*fac(y)/80
    end=arb(5)/2
    tail=(1+3/(8*x))*(1+3/(8*y))*(-s*u[-1]).exp()/(s*end.sinh())
    return (x*y).sqrt()*(val+arb(0).union(tail))


@lru_cache(32000)
def cubic_chi(s,d,rtag,sign,r,dual):
    p=arb(d).sqrt();t=(PS*arb(2).sqrt() if rtag=='D' else rs(rtag))*(sign*a(r)).exp()
    sm=(s+2*p).sqrt();z=t*sm
    if dual:return z*bk(1,z)+p*t*t*bk(0,z)
    # Use Jensen on reciprocal cosh with its mean under e^{-s cosh}.
    big=t*( (arb(s)+(arb(0) if s*s==4*d else arb(s*s-4*d).sqrt()))/2 ).sqrt()
    small=t*t*p/big
    K=bk(0,z);h=K/bk(1,z)
    def minor(x):return max(arb(0),(3/(8*x)-15/(128*x*x)).lower())
    return (big*small).sqrt()*K*ball((1+h*minor(big))*(1+h*minor(small)),(1+3/(8*big))*(1+3/(8*small)))


def coefficient(key,be,r,dual):
    p=PS*arb(2).sqrt()
    lo=p if be[0]=='D' else rs(be[1]);hi=p if be[0]=='D' else rs(be[0])
    e=a(r).exp();scale=ball(lo/(2*PS),hi/(2*PS));K=8*PS**2/(3*Z)
    sh=lambda f:powers(e,f)
    if key[0]==2:
        _,s,d,c,g=key;klo=cubic_chi(s,d,be[0],1,r,dual);khi=cubic_chi(s,d,be[1],-1,r,dual)
        val=ball(klo,khi)
        ar=sum(a(Q(sum((m*(g//j))%i==0 for m in range(i)),(i*j)**(3 if dual else 2)))
               for i in range(1,c+1) if c%i==0 for j in range(1,g+1) if g%j==0)
        if dual:
            q=arb(d)/(c*g)**2
            v3=4*PS**2/(3*Z*Z4)*sh(arb(5)/2)*ar*val/q**(arb(3)/2)
        else:v3=8*PS**3/(3*Z*Z4)*ar*val
        return v3,Z*PS*v3/15
    _,c,b,*aa=key
    sn=tuple(aa);h=sum(j*j for j in sn);N=c*arb(b*h).sqrt()
    dl=lo*N/e;dh=hi*N*e;i=[j for j in range(1,c+1) if c%j==0]
    if dual:
        k=ball(bk(1,dh),bk(1,dl));k2=ball(bk(0,dh)+2*bk(1,dh)/dh,bk(0,dl)+2*bk(1,dl)/dl)
        q=ball(dh*bk(1,dh),dl*bk(1,dl))
        v1=2*K*scale*sh(2)*(arb(h)/b).sqrt()*k*sum(a(Q(c,j*j)) for j in i)
        v3=(2*K*scale**4*sh(5)*k2/(b*h)*sum(a(Q(c*c,j**4)) for j in i)+
            4*PS**2/(3*Z*Z4)*sh(arb(5)/2)*arb(3).zeta()*sector(sn,3)*q*sum(a(Q(1,j*j)) for j in i))
    else:
        ex=ball((-dh).exp(),(-dl).exp());inv=ball(1/dh,1/dl);fac=K*ex*(1+inv)*sum(a(Q(c,j**3)) for j in i)
        v1=fac*scale*sh(arb(5)/2)*arb(b).sqrt()/h
        v3=(fac*scale**2*sh(arb(9)/2)*arb(h).sqrt()/b*sector(sn,4)+
            8*PS**3*arb(2).zeta()/(3*Z*Z4)*ex*sum(a(Q(1,j)) for j in i))
    return v3,Z*(v1+PS*v3/15)


@lru_cache(1)
def tensors():
    u=sp.symbols('u');n=5
    tabs=[]
    for sine in (False,True):
        group=[[],[]]
        for j in range(5):
            t=sp.chebyshevu(j-1,1-2*u) if sine and j else 0 if sine else sp.chebyshevt(j,1-2*u)
            d=2*u*(1-u)*sp.diff(t,u)+((1-2*u)*t if sine else 0)
            for z,rows in zip((t,d),group):
                p=sp.Poly(z,u)
                rows.append([sum((Q(p.nth(h))*Q(comb(i,h),comb(n,h)) for h in range(i+1)),Q()) for i in range(n+1)])
        tabs.extend(group)
    den=lcm(*(x.denominator for a1 in tabs for b in a1 for x in b))
    return den,[np.array([[int(x*den) for x in r] for r in m],np.int64).T for m in tabs]


def controls(weights):
    modes,g=raw_modes();W=np.array([w for w,k in modes])
    coef=np.array([weights[k] for w,k in modes],np.int64)*(1-2*(W.sum(axis=1)%2))
    ids=tuple(abs(W).T)
    assert len(modes)*max(map(abs,map(int,coef)))<2**60
    den,tabs=tensors();grid=(6,)*6
    s=4*np.indices(grid)*(5-np.indices(grid)) # denominator 20
    sub=np.zeros(grid,dtype=object)
    for cyc in [(),*CYC]:
        tt=np.zeros((5,)*6,np.int64);sgn=np.prod(np.sign(W[:,cyc]),axis=1) if cyc else 1
        np.add.at(tt,ids,coef*sgn)
        dp=np.zeros(grid,dtype=object)
        for j in range(6):
            v=tt
            for i in range(6):
                m=tabs[2*int(i in cyc)+int(i==j)]
                if int(abs(v).max())*int(np.sum(abs(m),axis=1).max())>=2**61:v=v.astype(object)
                v=np.moveaxis(np.tensordot(m,v,axes=(1,i)),0,i)
            dp+=v
        if cyc:sub-=int(abs(dp).max())*sum(s[i]*s[j] for i,j in combinations(cyc,2)).astype(object)
        else:sub+=6*20**2*dp
    v=s.sum(axis=0)
    assert np.all(sub[v==0]==0)
    safe=(sub[v>0]*(1<<25))//(120*den**6*(1<<28)*v[v>0].astype(object))
    return Q(int(min(safe)),1<<25)


@lru_cache(16)
def uniform_tail(lo,hi,r,dual):
    return tail_bounds(rs(hi),rs(lo),a(r),dual)


def audit(be,r,dual,tail):
    _,g=raw_modes();ww=[{},{}];err=[arb(0),arb(0)]
    for k,m in g.items():
        for d,v in enumerate(coefficient(k,be,r,dual)):
            z=round(float(v.mid()*(1<<28)));ww[d][k]=z
            err[d]+=m*abs(v-a(Q(z,1<<28))).upper()/6
    out=[]
    for d in range(2):
        h=controls(ww[d])
        out.append(dict(finite=str(h),core=bounds(err[d])[1],tail=bounds(tail[d])[1],lower=bounds(a(h)-err[d]-tail[d])[0]))
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dual',action='store_true')
    p.add_argument('--range',action='store_true');p.add_argument('--out',type=Path)
    z=p.parse_args();ctx.prec=144;start=perf_counter()
    if z.range:
        rr=Q(1,2048);lo=Q(11,8);hi=Q(5,3);out=[]
        def cover(l,h,depth):
            t=uniform_tail(l,h,rr,z.dual)
            v=audit((l,h),rr,z.dual,t)
            if min(x['lower'] for x in v)>.001 or depth>=10:
                out.append(dict(beta=[str(l),str(h)],results=v));print(out[-1],flush=True)
            else:
                m=(l+h)/2;cover(l,m,depth+1);cover(m,h,depth+1)
        cover(lo,hi,0)
    else:
        rr=Q(1,512);t=tail_bounds(PS*arb(2).sqrt(),PS*arb(2).sqrt(),a(rr),z.dual)
        out=[dict(beta='D',results=audit(('D','D'),rr,z.dual,t))]
        print(out,flush=True)
    rec=dict(dual=z.dual,radius=str(rr),annular_oriented_count=histogram()[1],seconds=perf_counter()-start,records=out)
    if z.out:z.out.write_text(json.dumps(rec,indent=2)+'\n')
