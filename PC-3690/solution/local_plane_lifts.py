"""Guaranteed vector and mixed-plane lifts in a least binary-plane chart."""
from fractions import Fraction as F
from math import isqrt
import numpy as np


def root_down(a, degree=2, den=2**19):
    """Rational lower bound, with integer-only bracketing of the root."""
    assert a>=0 and degree in (2,3)
    n=(a.numerator*den**degree)//a.denominator
    if degree==2:
        k=isqrt(n)
    else:
        l,h=0,1
        while h**degree<=n:h*=2
        while h>l+1:
            m=(h+l)//2
            if m**degree>n:h=m
            else:l=m
        k=l
    assert (F(k,den))**degree<=a<(F(k+1,den))**degree
    return F(k,den)


def root_up(a,degree=2):
    return root_down(a,degree)+F(1,2**19)


def families(z):
    a,b,q=map(lambda k:F(str(z[k])),('lo','hi','q'))
    o=z['orientation']
    # Upper bounds on three different binary lines and their reciprocal images.
    g0=2*b/root_down(F(3))
    g1=b*b/q+q/4
    phase=root_down(max(F(0),1-b*b/q**2))
    g2=b*b/q+g0*(1-phase)**2
    B=(g0,g1,g2)
    bcover=min((g0+b*b/q)/4,g0*g1*g2/(4*a*a))
    bdual=[(q/(b*b),u/(a*a)) for u in B]
    def ternary(dethi,minimum,opposite):
        t0=root_up(2*dethi**2,3)
        t1=2*dethi/root_down(3*minimum)
        t2=min(1/opposite,4*dethi**2/(3*minimum**2))
        return (t0,t1+t0/4,t2+(t0+t1)/4),(t0+t1+t2)/4,(t1+t2)/4
    # C* has covolume 1/A with min squared length >=1. C has covolume A.
    v,_,_=ternary(1/a,F(1),q)
    w,ccover,cfirst=ternary(b,q,F(1))
    rows=[]
    def add(slot,tag,sl,sh,extra):
        # t or t^2 = s+g, 0<=g<=extra. For mixed-plane rows s is
        # the squared norm of the component with one index in each block.
        power=2 if slot>=2 else 1
        floor=a if power==2 else q
        low=max(floor,root_down(sl) if power==2 else sl)
        high=root_up(sh+extra) if power==2 else sh+extra
        assert high>=low
        rows.append(dict(slot=slot,tag=tag,sl=sl,sh=sh,extra=extra,low=low,high=high))
    for j in v:add(o,'vin',F(1),j,bcover)
    for sl,sh in bdual:add(1-o,'vout',sl,sh,ccover)
    for u in B:
        for j in v:add(o+2,'pin',q,u*j,b*b/4)
    for k,u in enumerate(w):
        for sl,sh in bdual:add(3-o,'pout',q*sl,u*sh,u*(cfirst if k==0 else ccover))
    assert len(rows)==24
    return rows


def variable_range(f,l,h):
    # Enclose every eta = s/(s+g) over a length or area cell.
    power=2 if f['slot']>=2 else 1
    l,h=l**power,h**power
    return max(0,f['sl']/h,1-f['extra']/l),min(1,f['sh']/l)


def angles(tag,u):
    if tag=='vin':return 1-u,0
    if tag=='vout':return u,0
    if tag=='pin':return 2-u,1-u
    assert tag=='pout'
    return u,0


def sample_rows(model, rows, nx=22):
    # A sampled proposal for the new per-fibre lower bounds. Acceptance uses
    # full closed-interval verification on each angular and radial range.
    blocks=[]
    for row in rows:
        s=row['slot'];p=1+s//2
        ts=np.linspace(float(row['low']),float(row['high']),nx+1)
        R,phys=model.radial(s,p*np.pi*ts)
        phys=np.broadcast_to(phys,ts.shape)
        v=[];delta=[];right=[]
        for i,t in enumerate(ts):
            lo,hi=variable_range(row,t,t)
            if lo>hi:continue
            u=np.linspace(float(lo),float(hi),9)
            m,n=angles(row['tag'],u)
            mom=model.moments(m,n)
            weight=np.exp(-np.pi*p*t)/t**(p-1)
            v.extend(weight*mom@R[i])
            delta.extend([1.]*len(mom));right.extend([weight*phys[i]-.00006]*len(mom))
        blocks.append((np.asarray(v),np.asarray(delta),np.asarray(right)))
    return blocks
