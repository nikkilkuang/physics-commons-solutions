"""Directed upper bounds on the two Eisenstein values at a diagonal log-pivot box."""
from fractions import Fraction
from functools import lru_cache
from math import frexp,isqrt,ldexp
import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from box_charges import planes,vbox
from certify import CFP,PI,X2,X4,X5,XI2DER
from ewald import PAIRS
from kernel_table import FILE,FIRST,PARTS
from tail_bounds import split_upper

@lru_cache(1)
def table():
    return np.load(FILE,mmap_mode='r')

def bucket(x):
    mant,e=frexp(x)
    return ldexp(int(mant*8),e-3)

def combine(rows,w):
    # Absolute coordinate patterns agree at every positive diagonal metric.
    a=np.ascontiguousarray(abs(rows),dtype=np.uint16)
    assert np.array_equal(a,abs(rows))
    ids,counts=np.unique(a.view(dtype=f'V{2*a.shape[1]}').ravel(),return_inverse=True)
    v=ids.view(np.uint16).reshape(-1,a.shape[1]).astype(np.int32)
    assert v.max()<30000 and int(w.max())*len(w)<2**51
    wt=np.zeros(len(v),np.int64);np.add.at(wt,counts,w)
    return v*v,wt

@lru_cache(36)
def packet(key,vc,rc):
    # key is sorted in descending size; choosing its coordinate order is an isometry.
    a=[Fraction(x) for x in key]
    d=max(x.denominator for x in a)
    assert all(d%t.denominator==0 and t>0 for t in a)
    ac=Fraction(rc)**2
    kv=np.array([isqrt(int(Fraction(vc)/x)) for x in a],np.int64)
    p=[a[i]*a[j] for i,j in PAIRS]
    kp=np.array([isqrt(int(ac/z)) for z in p],np.int64)
    # Every quadratic test in the two enumeration loops is exact after common denominator.
    assert sum(int(x*d)*int(k)**2 for x,k in zip(a,kv))<2**52
    assert sum(int(x*d*d)*int(k)**2 for x,k in zip(p,kp))<2**52
    K=int(kp.max());assert 4*(K+1)**3<2**62
    rows=vbox(kv,np.diag(np.array(key)),float(vc))
    proj=np.zeros((4,5,5))
    for i in range(4):
        for j in range(i+1,5):proj[i,j,j]=float(a[i]*a[j])
    q=planes(kp,np.diag(np.array(p,float)),float(ac),proj,np.full(4,float(ac)),np.sqrt(np.array(key)))
    n=int(q[:,10].max()) if len(q) else 0
    sigma=np.zeros(n+1,np.int64)
    for v in range(1,n+1):sigma[v::v]+=v
    return combine(rows,np.ones(len(rows),np.int64)),combine(q[:,:10],sigma[q[:,10]])

@njit(cache=True)
def cell(q):
    m,e=frexp(q)
    return (e-1-FIRST)*PARTS+int(2*m*PARTS)-PARTS

@njit(cache=True)
def sums(vec,w,l,h,tab,kinds,sign):
    # A coarse kernel cell is evaluated at its lower or upper end using complete monotonicity.
    z=np.zeros(len(kinds));dirichlet=0.
    for i in range(len(w)):
        ql=0.;qh=0.
        for j in range(len(l)):
            ql+=vec[i,j]*l[j];qh+=vec[i,j]*h[j]
        ql*=1-2.**-44;qh*=1+2.**-44
        a=cell(ql);b=cell(qh)+1
        assert 0<=a and b<len(tab) and w[i]<2**51
        for j in range(len(kinds)):
            z[j]+=w[i]*(tab[a,kinds[j],0,1] if sign[j]>0 else tab[b,kinds[j],0,0])
        dirichlet+=w[i]/(ql**3)
    gap=(len(w)+20)*2.**-49
    assert gap<.01
    for j in range(len(kinds)):z[j]=z[j]*(1+sign[j]*gap)+sign[j]*2.**-800
    return z,dirichlet*(1+gap)+2.**-800

def upper(p,vc=8,rc=4):
    # p contains directed endpoints for the squared diagonal entries of a determinant-one form.
    x1=-arb(1)/5-CFP;x3=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
    v=arb(0);q=arb(0);t=table()
    for side in (0,1):
        iv=p if not side else [(1/h,1/l) for l,h in p]
        ends=np.array([[bounds(l)[0],bounds(h)[1]] for l,h in iv])
        order=np.argsort(-ends[:,0])
        l,h=ends[order].T
        key=tuple(bucket(x) for x in l)
        a,b=packet(key,vc,rc)
        kd=np.array([0,2,1] if side else [3,1,2]);sg=np.array([1,1,-1])
        terms,v0=sums(*a,l,h,t,kd,sg)
        x1+=arb(terms[0]);x3+=arb(terms[1])-arb(terms[2])/4
        lp=np.nextafter(l[PAIRS[:,0]]*l[PAIRS[:,1]],-np.inf);hp=np.nextafter(h[PAIRS[:,0]]*h[PAIRS[:,1]],np.inf)
        val,q0=sums(*b,lp,hp,t,np.array([5 if side else 4]),np.array([1]))
        x3+=arb(val[0]);v+=v0;q+=q0
    tv,tp=split_upper(v,q,vc,rc)
    # At Q>=vc, A>=rc, each single positive kernel is at most its bare exponential.
    return [(x1+tv)/X5,(x3+tv+tp)/(X4*X5)]
