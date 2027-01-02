"""A second Haar upper integral, including short reciprocal lifts and all ten shears."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
import json
from math import isqrt
from pathlib import Path

from flint import arb,ctx
from numba import njit
import numpy as np

from ambient import bounds
from certify import xi
from flag_measure import interval_weights, pair_factor

OUT=Path(__file__).resolve().parent/'data/local_frames'
D=1<<23
C=np.array([[min(i,j)*5-i*j for j in range(1,5)] for i in range(1,5)],np.int64)
LOG=np.diff(np.vstack([np.zeros(4,np.int64),C,np.zeros(4,np.int64)]),axis=0)
R=(Q(73,64),Q(17**2,16**2),Q(17**2,16**2),Q(73,64))


def fq(x):
    return arb(x.numerator)/x.denominator


def upper(x):
    return int(x.upper().ceil().unique_fmpz())


def lower(x):
    return int(x.lower().floor().unique_fmpz())


@njit(cache=True)
def root_below(n):
    r=int(np.sqrt(n))
    if r*r>n:r-=1
    assert r*r<=n<(r+1)*(r+1)
    return r


@njit(cache=True)
def clip(z):
    return min(D,max(0,z))


@njit(cache=True)
def extra(t,g,offset,elow,ehigh,maxh,arcs,cap,base):
    zlo=np.zeros(5,np.int64);zhi=zlo.copy()
    slo=np.zeros(5,np.int64)
    for i in range(5):
        for j in range(4):
            t0=LOG[i,j]*t[j];zlo[i]+=t0+min(0,LOG[i,j]);zhi[i]+=t0+max(0,LOG[i,j])
            if i<4:slo[i]+=C[i,j]*(t[j]+1)
    p=elow[zlo+offset]
    inv=ehigh[-zlo+offset]
    deltas=np.zeros((5,5),np.int64)
    # The last chosen coordinate is j. Tail boundary h gives the rank m=5-h.
    for i in range(4):
        for j in range(i+1,5):
            best=0
            for h in range(j,5):
                rank=5-h
                tail=D if h==4 else elow[offset-slo[h]]
                rhs=cap[rank-1]*tail//D-inv[i]
                for k in range(i+1,h+1):
                    if k!=j:rhs-=(inv[k]+3)//4
                if rhs>0:
                    assert rhs<32*D and p[j]<16*D
                    best=max(best,root_below(p[j]*rhs))
            deltas[i,j]=best
    allow=np.zeros(4,np.int64)
    for i in range(4):
        u=maxh[t[i]-base]
        if deltas[i,i+1]>=D//2: allow[i]=0
        elif u==D//2:allow[i]=D
        else:
            num=D*(D//2-deltas[i,i+1]);den=D//2-u
            allow[i]=clip((num+den-1)//den)
    factors=np.ones(7,np.int64)*D
    factors[0]=allow[0]
    for i in range(3):
        undirected=clip(D-2*deltas[i,i+2])
        integrated=arcs[t[i]-base,t[i+1]-base]
        factors[i+1]=min(integrated,(allow[i+1]*undirected+D-1)//D)
    index=4
    for i,j in ((0,3),(0,4),(1,4)):
        # Test the column with all intervening integer coefficients zero.
        cumulative=0
        left=D
        for a in range(i+1,j+1):
            cumulative+=t[a-1]
            invratio=ehigh[offset-5*cumulative]
            left-=invratio if a==j else (invratio+3)//4
        r=root_below(D*max(0,left))
        factors[index]=clip(D-2*max(deltas[i,j],r));index+=1
    value=D
    for v in factors:value=(value*v+D-1)//D
    return value


def arrays(g,coarse):
    assert g%coarse==0
    herm=[(arb(4)/3).log(),arb(2).log(),arb(4).log(),arb(8).log()]
    floors=[fq(x).log() for x in R]
    # Entries of C are nonnegative. Bound one t at a time using all other t<=log(4/3).
    mins=[max(((5*floors[k]-(int(C[k].sum())-int(C[k,j]))*herm[0])/int(C[k,j])).lower()
               for k in range(4)) for j in range(4)]
    L=min(lower(z*g) for z in mins);U=upper(herm[0]*g)
    cl=L*coarse//g;cu=-((-U*coarse)//g)
    lim=40*max(abs(cl),abs(cu))+20
    assert max(np.abs(LOG).sum(1).max(),C.sum(1).max(),20)<40
    el=np.array([lower(D*(arb(v)/(5*coarse)).exp()) for v in range(-lim,lim+1)],np.int64)
    eh=np.array([upper(D*(arb(v)/(5*coarse)).exp()) for v in range(-lim,lim+1)],np.int64)
    hh=[];arc=np.zeros((cu-cl,cu-cl),np.int64)
    for i in range(cl,cu):
        hi=arb(i+1)/coarse
        hh.append(min(D//2,upper(D*max(arb(0), (1-(-hi).exp()).upper()).sqrt())))
        for j in range(cl,cu):
            v=pair_factor(arb(i)/coarse,hi,arb(j)/coarse,arb(j+1)/coarse)
            arc[i-cl,j-cl]=min(D,upper(arb(D)*arb(v)))
    weights=interval_weights(g,L,U)
    norm=arb(1)/5
    for i in range(2,6):norm/=xi(arb(i))
    cuts=np.array([lower(v*5*g) for v in floors],np.int64)
    ceiling=upper((arb(14523)/10000).log()*5*g)
    hcut=np.array([upper(v*g) for v in herm],np.int64)
    return L,U,cl,cu,lim,el,eh,np.array(hh,np.int64),arc,np.array([lower(D*fq(x)) for x in R],np.int64),weights,bounds(norm)[1],cuts,ceiling,hcut


@njit(cache=True)
def row(a,g,cg,L,U,cl,cu,lim,el,eh,hh,arc,caps,w,normal,cuts,ceiling,hcut):
    # Cache only one first-gap slice.
    cache=np.full((cu-cl,cu-cl,cu-cl),-1,np.int64)
    units=0;boxes=0;nonzero=0;marks=0
    t=np.zeros(4,np.int64);t[0]=a
    for b in range(L,U):
        t[1]=b
        for c in range(L,U):
            t[2]=c
            for d in range(L,U):
                t[3]=d
                if max(a,b,c,d)>hcut[0] or max(2*a+b,2*b+c,2*c+d)>hcut[1]:continue
                if max(3*a+2*b+c,3*b+2*c+d)>hcut[2] or 4*a+3*b+2*c+d>hcut[3]:continue
                good=True
                for i in range(4):
                    z=0;shift=0
                    for j in range(4):
                        z+=C[i,j]*t[j];shift+=C[i,j]
                    if z+shift<=cuts[i] or (i==0 and z>ceiling):good=False;break
                if not good:continue
                boxes+=1
                tb,tc,td=b*cg//g-cl,c*cg//g-cl,d*cg//g-cl
                f=cache[tb,tc,td]
                if f<0:
                    f=extra(t*cg//g,cg,lim,el,eh,hh,arc,caps,cl)
                    cache[tb,tc,td]=f;marks+=1
                if f==0:continue
                nonzero+=1
                v=(f/D)*w[0,a-L]*w[1,b-L]*w[1,c-L]*w[0,d-L]*normal
                u=int(np.ceil(v*2.0**62*(1+2.**-44)))+1
                assert 0<u<2**50 and units<2**61
                units+=u
    return units,boxes,nonzero,marks


def run(g,cg):
    dat=arrays(g,cg);L,U=dat[:2]
    rows=[row(a,g,cg,*dat) for a in range(L,U)]
    totals=[sum(col) for col in zip(*rows)]
    z=dict(grid=g,coarse=cg,mesh=2**23,domain=[L,U],units=totals[0],power=-62,cells=totals[1],
           nonzero=totals[2],coarse_reconstructions=totals[3],
           upper=bounds(arb(totals[0])/2**62)[1])
    OUT.mkdir(exist_ok=True)
    (OUT/f'shear_volume_{g}_{cg}.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z,flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--grid',type=int,default=128);p.add_argument('--coarse',type=int,default=64)
    a=p.parse_args();ctx.prec=160;run(a.grid,a.coarse)
