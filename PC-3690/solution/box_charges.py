"""Exact Plücker parametrization with certified metric and coordinate cutoffs."""
from math import gcd
from itertools import combinations
import numpy as np
from flint import arb, arb_mat, fmpz_mat
from numba import njit
from ambient import am, bounds, wedge
from certify import ceil_upper
from ewald import PAIRS
from optimize import integer_reduce

@njit(cache=True)
def advance(x,lo,hi):
    for i in range(len(x)):
        if x[i]<hi[i]:
            x[i]+=1
            return True
        x[i]=lo[i]
    return False

@njit(cache=True)
def testq(q,m,limit):
    v=0.
    for i in range(len(q)):
        if q[i]:
            t=0.
            for j in range(len(q)):
                t+=m[i,j]*q[j]
            v+=q[i]*t
    return v<=limit

@njit(cache=True)
def vbox(k,m,limit):
    lo=-k;v=lo.copy()
    rows=[]
    while True:
        for x in v:
            if x:
                if x>0 and testq(v,m,limit):
                    rows.append(v.copy())
                break
        if not advance(v,lo,k):break
    out=np.empty((len(rows),5),np.int64)
    for i,row in enumerate(rows):out[i]=row
    return out

@njit(cache=True)
def planes(k,m,limit,proj,plim,short_order):
    index=np.zeros((5,5),np.int64)
    for i in range(10):
        s,t=PAIRS[i]
        index[t,s]=index[s,t]=i
    rows=[]
    for a in range(4):
        hi=np.zeros(5,np.int64)
        for i in range(a+1,5):hi[i]=k[index[a,i]]
        lo=-hi;v=lo.copy()
        while True:
            b=-1;score=-1.;z=0
            for i in range(a+1,5):
                if v[i]:
                    s=abs(v[i])*short_order[i]
                    if s>score:b=i;score=s
                    z=gcd(z,abs(v[i]))
            if b>=0 and v[b]>0 and testq(v,proj[a],plim[a]):
                n=v//z
                q=np.zeros(11,np.int64)
                for i in range(a+1,5):q[index[a,i]]=v[i]
                for wb in range(n[b]):
                    wl=np.zeros(5,np.int64);wh=wl.copy()
                    wl[b]=wb;wh[b]=wb
                    valid=True
                    for i in range(a+1,5):
                        if i!=b:
                            K=k[index[b,i]]
                            wl[i]=-((K-n[i]*wb)//n[b])
                            wh[i]=(K+n[i]*wb)//n[b]
                            if wl[i]>wh[i]:valid=False
                    if not valid:continue
                    w=wl.copy()
                    while True:
                        ok=True;common=z
                        for i in range(a+1,5):
                            for j in range(i+1,5):
                                c=n[i]*w[j]-n[j]*w[i]
                                idx=index[i,j]
                                if abs(c)>k[idx]:ok=False;break
                                q[idx]=c
                                common=gcd(common,abs(c))
                            if not ok:break
                        if ok and testq(q[:10],m,limit):
                            q[10]=common
                            rows.append(q.copy())
                        if not advance(w,wl,wh):break
            if not advance(v,lo,hi):break
    out=np.empty((len(rows),11),np.int64)
    for i,row in enumerate(rows):out[i]=row
    return out

def proposal(m,ks,cut):
    # Dot products in testq contain at most 2d+1 successive roundings on
    # any summand. Charge coordinates here are exactly representable.
    d=len(ks)
    a=np.array([[float(m[i,j].mid()) for j in range(d)] for i in range(d)])
    mass=arb(0);err=arb(0)
    for i in range(d):
        for j in range(d):
            coef=int(ks[i])*int(ks[j])
            mass+=coef*abs(arb(a[i,j]))
            err+=coef*abs(m[i,j]-arb(a[i,j]))
    assert mass<arb(2)**900 and int(max(ks))<2**32
    # Includes an additive allowance for gradual underflow.
    return a,bounds(arb(cut)+err+mass*arb(2)**-45+arb(2)**-900)[1]

def enumerate_box(lower,vc,rc):
    mid=np.array([[float(lower[i,j].mid()) for j in range(5)] for i in range(5)])
    reduced,u=integer_reduce(mid)
    order=np.argsort(-np.diag(reduced))
    u=u[:,order]
    tr=am(u)
    assert abs(fmpz_mat(u.tolist()).det())==1
    g=tr.transpose()*lower*tr
    ig=g.inv()
    pm=wedge(g);ipm=wedge(ig)
    ks=np.array([int((ig[i,i]*vc).sqrt().upper().floor().unique_fmpz()) for i in range(5)],np.int64)
    kp=np.array([int((ipm[i,i].sqrt()*rc).upper().floor().unique_fmpz()) for i in range(10)],np.int64)
    # The integer numerator of n_i*w_j-n_j*w_i and all intermediate products fit.
    K=int(kp.max());assert 4*(K+1)**3<2**62
    gm,lim=proposal(g,ks,vc)
    vv=vbox(ks,gm,lim)
    sm,slim=proposal(pm,kp,arb(rc)**2)
    projs=np.zeros((4,5,5));plim=np.zeros(4)
    lookup={tuple(map(int,p)):j for j,p in enumerate(PAIRS)}
    for a in range(4):
        tail=arb_mat([[g[i,j] for j in range(a+1,5)] for i in range(a+1,5)])
        row=arb_mat([[g[a,i] for i in range(a+1,5)]])
        d=g[a,a]-(row*tail.inv()*row.transpose())[0,0]
        km=kp[[lookup[a,i] for i in range(a+1,5)]]
        projs[a,a+1:,a+1:],plim[a]=proposal(tail*d,km,arb(rc)**2)
    q=planes(kp,sm,slim,projs,plim,1/np.sqrt(np.diag(np.linalg.inv(u.T@mid@u))))
    maxg=int(q[:,10].max()) if len(q) else 0
    sig=np.zeros(maxg+1,np.int64)
    for k in range(1,maxg+1):sig[k::k]+=k
    return u,[(vv,np.ones(len(vv),np.int64)),(q[:,:10],sig[q[:,10]])]
