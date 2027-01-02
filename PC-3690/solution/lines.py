"""Rational block projectors on all CARAT lines and bounds in both cusp ends."""
from fractions import Fraction
from functools import lru_cache,reduce
from math import gcd,isqrt
from pathlib import Path
import json

from flint import arb,fmpz_mat
import numpy as np
import sympy as sp

from certify import CFP, PI, X2, X4, X5, XI2DER, ceil_upper, integer_multiple, tails, xi
from interval_value import integer_planes, ball
from reduce_search import exact_vectors

DATA=Path(__file__).parent/'data'


def pair_integral(a,b):
    den=sp.ilcm(1,*[sp.denom(x) for c in (a,b) for x in c])
    a,b=a*den,b*den
    div=reduce(gcd,(abs(int(x)) for c in (a,b) for x in c))
    return a/div,b/div


def line(row):
    c=sp.Matrix(row['base'])
    for f in row['forms']:
        d=c.inv()*sp.Matrix(f)
        ev=d.eigenvals()
        if len(ev)==2:
            # Choose the lower rank summand as short block at the positive end.
            (u,k),(v,l)=sorted(ev.items(),key=lambda x:x[1])
            assert (k,l) in [(1,4),(2,3)] and u.is_Rational and v.is_Rational
            proj=(d-v*sp.eye(5))/(u-v)
            a,b=pair_integral(c*proj,c*(sp.eye(5)-proj))
            ai,bi=pair_integral(proj*c.inv(),(sp.eye(5)-proj)*c.inv())
            return k,a,b,ai,bi
    raise ArithmeticError(row['id'])


def lll(c):
    # Small exact positive form, dimension at most four.
    n=c.rows
    if n==1:return c
    m=sp.eye(n)
    def GS():
        q=m.T*c*m
        mu=sp.eye(n);ds=[]
        for j in range(n):
            for i in range(j):
                mu[j,i]=(q[i,j]-sum(mu[i,h]*mu[j,h]*ds[h] for h in range(i)))/ds[i]
            ds.append(q[j,j]-sum(mu[j,h]**2*ds[h] for h in range(j)))
        return mu,ds
    k=1
    while k<n:
        for j in range(k-1,-1,-1):
            mu,d=GS()
            m[:,k]-=sp.floor(mu[k,j]+sp.Rational(1,2))*m[:,j]
        mu,d=GS()
        if d[k]>=(sp.Rational(99,100)-mu[k,k-1]**2)*d[k-1]:
            k+=1
        else:
            m.col_swap(k,k-1)
            k=max(1,k-1)
    return m.T*c*m


def levi_blocks(short,long):
    n=5
    m=fmpz_mat(np.array(long.T,dtype=int).tolist())
    h,t=m.hnf(transform=True)
    order=sorted(range(5),key=lambda i:any(h[i,j] for j in range(5)))
    u=sp.Matrix(t.tolist())[order,:].T
    k=short.rank();l=5-k
    assert abs(u.det())==1 and long*u[:,:k]==sp.zeros(5,k)
    c=u.T*(short+long)*u
    a=c[:k,:k];b=c[k:,k:]-c[k:,:k]*a.inv()*c[:k,k:]
    assert a.det()*b.det()==c.det()
    ratio=ball(b.det()).root(2*l)/ball(a.det()).root(2*k)
    a=integer_multiple(lll(a))
    b=integer_multiple(lll(b.inv()).inv())
    # d0 is the worst individual imaginary shear length at unit block ratio.
    d0=(max(int(a[i,i]) for i in range(k))/arb(int(a.det())).root(k)*
        ball(max(b.inv()[j,j] for j in range(l)))*arb(int(b.det())).root(l)).sqrt()
    return a,b,ratio,d0


def rank_shells(c,vc,rc):
    n=c.rows
    scale=1/arb(int(c.det())).root(n)
    nv=ceil_upper(arb(vc)/scale);nd=ceil_upper((arb(rc)/scale)**2)
    ci=c.tolist()
    ci=[[int(x) for x in row] for row in ci]
    sm=min(w for w,_ in exact_vectors(ci,min(ci[i][i] for i in range(n))))
    col=nv if not rc else max(nv,(4*nd+sm*sm)//(4*sm),isqrt(4*nd//3))
    vs=list(exact_vectors(ci,col))
    vec={}
    for w,_ in vs:
        if w<=nv:vec[w]=vec.get(w,0)+1
    planes={}
    if rc:
        u=np.zeros((len(vs),5),np.int64)
        u[:,:n]=[row for _,row in vs]
        g=np.eye(5,dtype=np.int64);g[:n,:n]=np.array(c,np.int64)
        assert 10*col**2<2**63 and 25*int(abs(u).max())**2*int(abs(g).max())<2**63
        q=integer_planes(u,g,nd)
        from ewald import compound
        geom=compound(g)
        assert 100*int(abs(q[:,:10]).max())**2*int(abs(geom).max())<2**63
        det=((q[:,:10]@geom)*q[:,:10]).sum(axis=1)
        vals,idx=np.unique(det,return_inverse=True)
        wt=np.zeros(len(vals),np.int64);np.add.at(wt,idx,q[:,10])
        assert all(wt%6==0)
        planes=dict(zip(map(int,vals),map(int,wt//6)))
    return vec,planes,scale,(scale*sm).sqrt()


def key(c):
    return tuple(tuple(int(z) for z in row) for row in integer_multiple(c).tolist())


@lru_cache(None)
def levi(n,p,twos,mat,hat=False):
    if p==0 or p==n:return arb(0 if hat else 1)
    c=sp.Matrix(mat)
    if 2*p>n:
        return levi(n,n-p,twos,key(c.inv()),hat)
    s=arb(twos)/2
    d=arb(n)/2
    def jval(x,b):
        return x.gamma_upper(b)/x**b
    pole=(-CFP if hat else 1/(2*s-n))-1/(2*s)
    val=pole if p==1 else X2*pole-(XI2DER if hat else 0)
    for dual,m in enumerate([c,integer_multiple(c.inv())]):
        v,pl,scale,ell=rank_shells(m,15,6 if p==2 else 0)
        if p==1:
            for w,ct in v.items():
                val+=ct*jval(PI*w*scale,d-s if dual else s)
            val+=arb(0,tails(ell,15,6)[0][0])
        else:
            assert n==4
            coeff=(1/(2*s-3)-1/(2*s-1))
            for det,ct in pl.items():
                a=arb(det).sqrt()*scale
                val+=2*ct/a*jval(2*PI*a,n-2*s-1 if dual else 2*s-1)
            val+=arb(0,tails(ell,15,6)[1][0])
    if p==2:
        # F^4(M,1) is self-dual; regular point for vector rank one.
        val+=coeff*xi(arb(2))*levi(4,1,2,key(c))
    factor=xi(2*s)*(xi(2*s-1) if p==2 else 1)
    return val/factor


def terms(k,a,b,p,twos):
    l=5-k
    out=[]
    for j in range(max(0,p-l),min(k,p)+1):
        h=p-j
        # At the target, skip the single zero-power term; its derivative is the known constant.
        exponent=Fraction((5*j-k*p)*twos,5)+(k-j)*h
        if twos==5 and not exponent:continue
        coeff=arb(1)
        for i in range(h):coeff*=xi(arb(twos-k+j-i))/xi(arb(twos-i))
        coeff*=levi(k,j,twos-h,key(a))*levi(l,h,twos-k+j,key(b))
        out.append((arb(exponent.numerator)/exponent.denominator,coeff))
    return out


def cusp_end(row,direction):
    k,a,b,_,_=line(row)
    if direction==-1:k,a,b=5-k,b,a
    a,b,ratio,d0=levi_blocks(a,b)
    # R=ratio*exp(direction*x). Only the chosen summand shrinks as R increases.
    power=[terms(k,a,b,p,6) for p in [1,4,2,3]]
    target=[terms(k,a,b,p,5) for p in [1,3]]
    c=arb('0.48'); theta=arb('0.60')
    vec=2*arb(6).zeta()/(PI*c)**3
    plane=48*arb(6).zeta()*arb(5).zeta()/((2*PI)**5*c**3)
    t0=abs(-arb(1)/5-CFP)
    t3=abs(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
    for step in range(-64,256):
        x=arb(step)/32
        R=ratio*x.exp()
        z=2*PI*theta*R/d0
        # Bound the shell multiplicities by 3^kl m^kl for shell m>=1.
        # m^d <= 2^{d(m-1)}; geometric bound with q*2^kl <= 1/2.
        # z>10 also makes every R^exponent*exp(-z) decreasing hereafter.
        if not z>10:continue
        q=(-z).exp()
        if not q*2**(k*(5-k))<arb(1)/2:continue
        ct=[sum(cf*R**e for e,cf in ls) for ls in power]
        b1=(t0+vec*(ct[0]+ct[1]))/X5
        b3=(t3+arb(5)/4*vec*(ct[0]+ct[1])+plane*(ct[2]+ct[3]))/(X5*X4)
        loss=64*(3**(k*(5-k)))*q
        pos=[sum(e*cf*R**e for e,cf in ls) for ls in target]
        # d/d(log R) is (2/5) d/d(log t).
        pos[0]-=arb(k)/(5*X5)
        pos[1]-=arb([3,6,4,2][k-1])*X2/(5*X5*X4)
        if pos[0]>loss*b1 and pos[1]>loss*b3:
            assert all(e<10 for ls in power for e,cf in ls)
            return dict(edge=direction*step/32,ratio=str(ratio),d0=str(d0),z=str(z),
                        CT_derivative=list(map(str,pos)),error=list(map(str,[loss*b1,loss*b3])))
    raise ArithmeticError((row['id'],direction))


if __name__=='__main__':
    rows=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==1]
    out={}
    for r in rows:
        out[r['id']]=[cusp_end(r,s) for s in [-1,1]]
        print(r['id'],[a['edge'] for a in out[r['id']]],flush=True)
        (DATA/'line_ends.json').write_text(json.dumps(out,indent=2)+'\n')
