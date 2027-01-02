"""Taylor polynomials at the D points, with exact signed-permutation orbits.

The physical tangent is the traceless projection of a symmetric integer test
matrix. Polynomial coefficients are recovered from finite differences of each
homogeneous directional derivative. Only complete finite charge shells enter.
"""
import argparse
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement,permutations,product
from math import comb,factorial,prod
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb
from ambient import am,bounds
from certify import PI,X4,X5,lattices,ceil_upper
from box_charges import enumerate_box
from ewald import compound
from d_balls import induced,kernels
from flat_support import DATA

COORD=list(combinations_with_replacement(range(5),2))
PERMS=np.array([[COORD.index(tuple(sorted((p[i],p[j])))) for i,j in COORD] for p in permutations(range(5))],int)
MASK=np.array([0 if i==j else (1<<i)|(1<<j) for i,j in COORD])


def orbits(n):
    pool={x for x in combinations_with_replacement(range(15),n) if np.bitwise_xor.reduce(MASK[list(x)])==0}
    groups=[]
    while pool:
        x=min(pool)
        allx={tuple(y) for y in np.sort(PERMS[:,x],axis=1).tolist()}
        pool.difference_update(allx)
        groups.append((x,len(allx)))
    return groups


def partitions(n):
    vals=[]
    def rec(r,begin,parts):
        if r==0:
            cnt=Counter(parts)
            mult=factorial(n)//prod(factorial(h)**t*factorial(t) for h,t in cnt.items())
            vals.append((tuple(parts),mult));return
        for h in range(begin,r+1):rec(r-h,h,parts+[h])
    rec(n,1,[])
    return vals


@lru_cache(20000)
def canonical(x):
    if not x:return ()
    y=np.sort(PERMS[:,x],axis=1)
    return min(map(tuple,y.tolist()))


def polar(x):
    keys,counts=zip(*sorted(Counter(x).items()))
    terms=Counter()
    for z in product(*(range(n+1) for n in counts)):
        if not any(z):continue
        y=tuple(j for j,t in zip(keys,z) for _ in range(t))
        terms[canonical(y)]+=(-1)**(len(x)-len(y))*prod(comb(n,i) for n,i in zip(counts,z))
    return terms,prod(factorial(t) for t in counts)


def packets(vc,rc):
    out=[]
    for name in ('D5','D5dual'):
        b=lattices()[name]
        g=b.T*b;scale=1/arb(int(g.det())).root(5)
        u,rows=enumerate_box(am(g)*scale,vc+1,rc+1)
        t=np.array(b,dtype=np.int64)@u
        for p,(z,w) in enumerate(rows,1):
            tr=t if p==1 else compound(t)
            assert 10*int(abs(z).max())*int(abs(tr).max())<2**26
            mat=z@tr.T
            norms=(mat*mat).sum(axis=1)
            cut=ceil_upper((arb(vc) if p==1 else arb(rc)**2)/scale**p)
            assert cut*scale**p<(arb(vc+1) if p==1 else arb(rc+1)**2)
            take=norms<=cut
            mat=mat[take];w=w[take];norms=norms[take]
            keys,idx=np.unique(norms,return_inverse=True)
            assert len(mat)<2**36 and int(w.max())<2**30
            out.append((name,p,scale**p,keys,idx,mat,w))
    return out


@njit(cache=True)
def shellmom(mat,wt,index,A,part,n,nshell):
    d=mat.shape[1];count=len(mat)
    tot=np.zeros((len(part),nshell))
    absolute=np.zeros((len(part),nshell))
    for i in range(count):
        x=mat[i].copy()
        jets=np.zeros(n+1)
        for k in range(1,n+1):
            y=np.zeros(d,np.int64)
            for a in range(d):
                for b in range(d):
                    if A[b,a]!=0:y[a]+=x[b]*A[b,a]
            x=y
            v=0
            for a in range(d):v+=x[a]*mat[i,a]
            jets[k]=float(v)
        for j in range(len(part)):
            z=float(wt[i])
            for h in part[j]:
                if not h:break
                z*=jets[h]
            tot[j,index[i]]+=z;absolute[j,index[i]]+=abs(z)
    return tot,absolute


class Derivative:
    def __init__(self,n,pkts):
        self.n=n;self.data=[]
        self.pa=partitions(n);self.rows=np.array([list(a)+[0]*(n-len(a)) for a,c in self.pa],int)
        for name,p,scale,keys,idx,mat,wt in pkts:
            # Each of the two assignments of primal/dual is evaluated from the same moments.
            weights=[]
            for center in ('D5','D5dual'):
                du=int(name!=center)
                types=[(4 if du else -1,0,1)] if p==2 else [
                    (0 if du else 2.5,1,0),(1,0,-.25 if du else 1),(1.5,0,1 if du else -.25)]
                blocks=[]
                for key in keys:
                    q=scale*int(key)
                    jets=[[arb(0) for _ in range(n+1)] for _ in range(2)]
                    for kind,w1,w3 in types:
                        c=arb(w3)/(X4*X5)
                        w=[c,arb(5).zeta()*(arb(w1)/X5+PI*c/15)]
                        deriv=kernels(q,kind,p,n)
                        for ob in range(2):
                            for k,v in enumerate(deriv):jets[ob][k]+=w[ob]*v*(-1)**k
                    blocks.append([[jets[ob][len(a)]*scale**len(a)*c*(-1 if du else 1)**n/5**n
                                    for a,c in self.pa] for ob in range(2)])
                weights.append(blocks)
            self.data.append((p,idx,mat,wt,weights,len(keys)))
        self.cache={}

    def at(self,x):
        if x in self.cache:return self.cache[x]
        M=np.zeros((5,5),np.int64)
        for q,j in Counter(x).items():
            a,b=COORD[q];M[a,b]=M[b,a]=j
        M=5*M-np.trace(M)*np.eye(5,dtype=np.int64)
        z=[arb(0) for _ in range(4)]
        for p,idx,mat,wt,weights,nk in self.data:
            A=induced(M,p)
            # Infinity norm of A controls every repeated integer matvec.
            k=int(np.max(np.abs(A).sum(axis=1)));d=mat.shape[1];u=int(np.max(abs(mat)))
            assert d*u*u*max(1,k)**self.n<2**62
            t,ab=shellmom(mat,wt,idx,A,self.rows,self.n,nk)
            # At most n product and N additions in each sign-sensitive sum;
            # the positive sum is itself rounded by at most the same gamma.
            fac=(2*(len(mat)+self.n+4))*2.**-52
            for j in range(nk):
                mom=[arb(t[h,j],np.nextafter(fac*ab[h,j],np.inf)) for h in range(len(self.pa))]
                for k in range(4):
                    z[k]+=sum(v*w for v,w in zip(mom,weights[k//2][j][k%2]))
        self.cache[x]=z
        return z


def run(n,vc,rc):
    pkt=packets(vc,rc)
    evaln=Derivative(n,pkt)
    arr=[]
    for x,count in orbits(n):
        terms,den=polar(x)
        z=[arb(0) for _ in range(4)]
        for m,k in terms.items():
            if k:
                vals=evaln.at(m)
                for i in range(4):z[i]+=k*vals[i]
        arr.append(dict(key=list(x),multiplicity=count,coeff=[list(bounds(v/den)) for v in z]))
    out=dict(degree=n,cutoffs=[vc,rc],directions=len(evaln.cache),orbits=arr)
    path=DATA/f'radial_polynomial_{n}.json'
    path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(n,len(arr),len(evaln.cache),max(v[1]-v[0] for m in arr for v in m['coeff']),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('degree',type=int);ap.add_argument('--vector',type=int,default=12)
    ap.add_argument('--area',type=float,default=5.0);a=ap.parse_args();run(a.degree,a.vector,a.area)
