"""Directed lower bounds on full 2+3 shear tori and on Loewner neighborhoods."""
import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from flint import arb, arb_mat, fmpz_mat, ctx
from numba import njit

from ambient import chol, bounds
from certify import CFP, PI, X3, X4, X5, X2, xi
from ewald import lattice_vectors
from parabolic23 import divisors, nullplane
from validated_value import evaluate_ball

UNIT=1<<40
GRID_UNIT=1<<28
Z5=arb(5).zeta()
Z4=arb(4).zeta()


def mat(z):
    return arb_mat([[arb(int(v)) for v in r] for r in z])


def quad(k,M):
    a=mat([k])
    return (a*M*a.transpose())[0,0]


def key(row):
    w=tuple(map(int,row))
    if not any(w):
        raise ValueError('zero character')
    return w if next(t for t in w if t)>0 else tuple(-t for t in w)


def factors(row):
    w=np.array(row,dtype=int).reshape(2,3)
    assert int(np.abs(w).max())<2**22
    r=next(t for t in w if any(t))
    a=key(r//np.gcd.reduce(abs(r)))
    j=next(i for i,v in enumerate(a) if v)
    multipliers=w[:,j]//a[j]
    c=int(np.gcd.reduce(abs(multipliers)))
    b=tuple(int(t)//c for t in multipliers)
    assert c and gcd(*map(abs,a))==gcd(*map(abs,b))==1
    assert np.array_equal(c*np.outer(b,a),w)
    return a,b,c


def nearest_gram(entries,den=1<<20):
    n=len(entries)
    z=[[round(den*(entries[i][j]+entries[j][i])/2) for j in range(n)] for i in range(n)]
    assert z==list(map(list,zip(*z)))
    G=mat(z)/den
    chol(G)
    return z,G


def epstein_lower(G,s,stretch=arb(1),hat=False):
    """Lower support by any finite set of distinct split-theta terms on each side.

    G is determinant one. A second such metric, in [G/stretch, stretch*G],
    has both direct and dual squared lengths bounded above by stretch times G's.
    """
    n=G.nrows()
    assert stretch>=1 and (G.det()-1).contains(0)
    d=arb(n)/2;s=arb(s)
    v=-1/(2*s)+(-CFP if hat else 1/(2*s-n))
    for M,u in ((G,s),(G.inv(),d-s)):
        f=np.array([[float(M[i,j].mid()) for j in range(n)] for i in range(n)])
        candidates=lattice_vectors(np.linalg.cholesky(f).T,4.)
        rows={key(row) for row in candidates}
        for row in rows:
            x=(PI*stretch*quad(row,M)).upper()
            v+=x.gamma_upper(u)/x**u
    return (v/xi(2*s)).lower()


def constant(B,C,radius):
    D=B.det();stretch=radius.exp()
    t=1/D.root(6);band=arb(0,radius/3).exp()*t
    A=B/D.sqrt();K=C.inv()*D.root(3)
    one=(band**(arb(15)/2)*epstein_lower(A,2.5,stretch**2)
         +X3/X5*epstein_lower(K,1.5,stretch**(arb(5)/3),True)-band.log()/X5)
    a=epstein_lower(A,1.5,stretch**2)
    c=epstein_lower(K.inv(),2,stretch**(arb(5)/3))
    assert a>0 and c>0
    three=(band**10*epstein_lower(K,2.5,stretch**(arb(5)/3))
           +band**(arb(5)/2)*X3/X5*a*c-3*X2*band.log()/(X4*X5))
    return [one.lower(),three.lower(),(Z5*(one+PI*three/15)).lower()]


def common_blocks(B,C):
    out=arb_mat(5,5)
    for G,k in ((B,0),(C.inv(),2)):
        for i in range(G.nrows()):
            for j in range(G.ncols()):
                out[k+i,k+j]=G[i,j]
    return out


def characteristic_lower(x,y,panels):
    # Monotonicity of z K_1(z t) in z holds for t>=1.
    x=x.upper();y=y.upper()
    if not panels:
        return ((x*y).sqrt()*(x+y).bessel_k(0)).lower()
    a=arb(0)
    # Right endpoints on 0<=t<=2 use monotonicity of K_1 in its argument.
    for j in range(1,panels+1):
        t=(1+(arb(2*j)/panels)**2).sqrt()
        a+=(t*x).bessel_k(1)*(t*y).bessel_k(1)
    return (4*x*y*a/(PI*panels)).lower()


class FourierLower:
    def __init__(self,B,C,radius,panels):
        self.Bi=B.inv();self.C=C;self.Ci=C.inv();self.D=B.det()
        self.e=radius.exp();self.panels=panels

    @lru_cache(None)
    def section(self,a):
        # An injective integer map suffices for a lower sum on a primitive plane
        # if it is saturated; HNF returns the last two rows of a unimodular matrix.
        g,u=fmpz_mat([[v] for v in a]).hnf(transform=True)
        assert abs(u.det())==1 and list(g.entries())==[1,0,0]
        V=mat(u.tolist()[1:]);Q=V*self.C*V.transpose()
        d=Q.det().sqrt()
        return (epstein_lower(Q/d,2)/(d**2*self.e**2)).lower()

    def rank1(self,w,obj):
        a,b,c=factors(w)
        U=quad(b,self.Bi);V=quad(a,self.Ci);e=self.e
        z=2*PI*c*(U*V).sqrt()*e
        common=8*PI**2*(-z).exp()*(1+1/z)/(3*Z5*self.D.sqrt()*e)
        fac=sum((arb(c//d)/d**2 for d in divisors(c)),arb(0))
        one=common*(U/e).sqrt()/(V*e)*fac
        three=(common*(V/e).sqrt()/(U*e)*self.section(a)*fac
               +8*PI**3*arb(2).zeta()/(3*Z5*Z4)*(-z).exp()*sum(arb(1)/d for d in divisors(c)))
        return (three if obj==1 else Z5*(one+PI*three/15)).lower()

    def rank2(self,w,obj):
        A=np.array(w,int).reshape(2,3)
        assert int(np.abs(A).max())<2**22
        cross=tuple(map(int,np.cross(*A)))
        index=gcd(*map(abs,cross));c=gcd(*map(abs,w))
        assert index and index%c==0 and index//c%c==0
        d=index//c
        weight=sum((arb(gcd(i,d//j))/(i*j)**2 for i in divisors(c) for j in divisors(d)),arb(0))
        W=mat(A);P=self.Bi*W*self.Ci*W.transpose()
        norm=P[0,0]+P[1,1];det=P.det()
        assert det>0
        t=det.sqrt()
        s=(norm+2*t).sqrt()
        delta=norm-2*t
        # Ordered singular values include equal pairs.
        dlo=max(arb(0),delta.lower());dhi=max(arb(0),delta.upper())
        diff=dlo.sqrt().union(dhi.sqrt())
        x=PI*(s+diff);y=4*PI**2*t/x
        v=8*PI**3*weight/(3*Z5*Z4)*characteristic_lower(self.e*x,self.e*y,self.panels)
        return (v if obj==1 else Z5*PI*v/15).lower()


def dyad(v):
    return int((v*UNIT).lower().floor().unique_fmpz())


def square_corrections(record,allkeys):
    exps=[tuple(map(int,w)) for w in record['exponents']]
    assert len(set(exps))==len(exps) and all(len(w)==6 for w in exps)
    out={w:0 for w in allkeys};norm=0
    for v,mu in zip(record['vectors'],record['coeff'],strict=True):
        a=[round(x*512) for x in v];m=max(0,round(mu*(1<<22)))
        assert len(a)==len(exps)
        norm+=m*sum(x*x for x in a)
        nz=[i for i,x in enumerate(a) if x]
        for j,s in enumerate(nz):
            for t in nz[:j]:
                w=key(a-b for a,b in zip(exps[s],exps[t]))
                out[w]+=2*m*a[s]*a[t]
    return norm,out


@njit(cache=True)
def character_minimum(V,weights,cosine,dim):
    N=len(cosine)
    lowest=np.int64(2**62)
    for i in range(N):
        for j in range(N):
            base=V[:,0]*i+V[:,1]*j
            for k in range(N if dim==3 else 1):
                total=np.int64(0)
                for u in range(len(weights)):
                    total+=weights[u]*cosine[(base[u]+k*V[u,2])%N]
                lowest=min(lowest,total)
    return lowest


@lru_cache(None)
def cosine_table(N):
    cs=[]
    for i in range(N):
        v=(arb(2*i)/N).cos_pi()*GRID_UNIT
        k=round(float(v.mid()))
        assert abs(v-k)<1
        cs.append(k)
    return np.array(cs,dtype=np.int64)


def marginal(vectors,weights,N):
    dim=len(vectors[0])
    vecs=[tuple(x) if dim==3 else (*x,0) for x in vectors];ws=list(map(int,weights))
    trivial=-sum(abs(j) for j in ws)
    if len(ws)==1 or not any(ws):
        return trivial
    ww=[round(Fraction(z*GRID_UNIT,UNIT)) for z in ws]
    mass=sum(map(abs,ww))
    assert mass*GRID_UNIT<2**61 and max(abs(t) for v in vecs for t in v)*N<2**31
    z=int(character_minimum(np.array(vecs,np.int64),np.array(ww,np.int64),cosine_table(N),dim))
    diff=sum(abs(w-z*(UNIT//GRID_UNIT)) for w,z in zip(ws,ww))
    mesh_error=sum(abs(w)*sum(j*j for j in v) for w,v in zip(ws,vecs))
    lower=(arb((z-mass)*UNIT)/GRID_UNIT**2-diff-PI**2*mesh_error/(2*N**2))
    return max(trivial,int(lower.floor().lower().unique_fmpz()))


def run(record,radius,N,panels):
    zi,B=nearest_gram(record['B']);zj,C=nearest_gram(record['C'])
    C=C*(B.det()/C.det()).root(3)
    obj={'Wilson':2,'E3':1}[record['objective']]
    rs=arb(radius.numerator)/radius.denominator
    H=common_blocks(B,C)
    F0=evaluate_ball(H,13,5.5,rs)[0][obj].upper()
    CT=constant(B,C,rs)[obj]
    m=FourierLower(B,C,rs,panels)
    w1=list(map(key,record['w1']));w2=list(map(key,record['w2']))
    assert len(set(w1+w2))==len(w1+w2)
    coeff={w:dyad(max(arb(0),m.rank1(w,obj))) for w in w1}
    coeff.update({w:dyad(max(arb(0),m.rank2(w,obj))) for w in w2})
    norm,column=square_corrections(record,coeff)
    alloc=[round(a*UNIT) for a in record['weights']]
    groups=defaultdict(list)
    for w,p in zip(w1,alloc,strict=True):
        a,b,c=factors(w)
        groups[0,a].append((tuple(c*t for t in b),p))
        groups[1,b].append((tuple(c*t for t in a),coeff[w]-column[w]-p))
    grp=[]
    for (side,k),rows in groups.items():
        vs,ws=zip(*rows)
        val=marginal(vs,ws,N)
        grp.append(dict(side=side,key=k,lower=val))
    residual=sum(abs(coeff[w]-column[w]) for w in w2)
    lower=2*CT-F0+(arb(sum(coeff.values())-norm-residual+sum(x['lower'] for x in grp))/UNIT)
    return dict(objective=record['objective'],B_numerator=zi,C_input_numerator=zj,denominator=1<<20,
                log_radius=str(radius),mesh=N,panels=panels,constant_lower=bounds(CT)[0],
                block_upper=bounds(F0)[1],character_mass=sum(coeff.values()),unit=UNIT,
                weights1=[coeff[w] for w in w1],weights2=[coeff[w] for w in w2],
                square_constant=norm,rank2_residual=residual,groups=grp,lower=bounds(lower)[0])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('proposal',type=Path);ap.add_argument('--radius',type=Fraction,default=Fraction(0))
    ap.add_argument('--grid',type=int,default=64);ap.add_argument('--panels',type=int,default=0);ap.add_argument('--out',type=Path)
    a=ap.parse_args();ctx.prec=128;tic=perf_counter()
    r=run(json.loads(a.proposal.read_text()),a.radius,a.grid,a.panels)
    r.update(seconds=perf_counter()-tic,proposal=a.proposal.name)
    if a.out:a.out.write_text(json.dumps(r,indent=2)+'\n')
    print({k:v for k,v in r.items() if k not in ('groups','B_numerator','C_input_numerator')},flush=True)
