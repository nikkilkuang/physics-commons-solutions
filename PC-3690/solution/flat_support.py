"""Positive tangent lower bounds and exact D candidates on rational fixed flats."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product,combinations_with_replacement,combinations
from math import floor,ceil,gcd,prod
from pathlib import Path
import json

import numpy as np
import sympy as sp
from numba import njit
from flint import arb,arb_mat,fmpz_mat

from ambient import am,bounds
from box_charges import enumerate_box
from certify import PI,X2,X4,X5,CFP,XI2DER,integer_multiple
from d_balls import kernels
from ewald import compound
from kernel_table import up,down
from lines import DATA,ball
from rational_flats import exact_model,pure_vector
from reduce_search import match_d

DEN=256
MAXQ=36
STABLE=arb(513)/512
TABLE=DATA/'flat_support_kernels.npy'
CONSTANT1=-arb(1)/5-CFP
CONSTANT3=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
CONST=np.array([bounds(CONSTANT3)[0],bounds(arb(5).zeta()*(CONSTANT1/X5+PI*CONSTANT3/15))[0]])
REF=np.array([68.831070127,26.231529092])
PAIR=lambda n:list(combinations_with_replacement(range(n),2))


def make_table():
    result=np.zeros((4,MAXQ*DEN+1,2,2))
    for s in range(4):
        p=1+(s>=2);du=s%2
        for i in range(DEN//2,MAXQ*DEN+1):
            q=arb(i)/DEN
            if p==2:
                a=[arb(0)]*2;b=kernels(q,4 if du else -1,2,1)
            else:
                if i<DEN:continue
                a=kernels(q,0 if du else 2.5,1,1)
                j=kernels(q,1,1,1);k=kernels(q,1.5,1,1)
                b=[(y-x/4 if du else x-y/4) for x,y in zip(j,k)]
            b=[x/(X4*X5) for x in b]
            w=[arb(5).zeta()*(y/X5+PI*x/15) for y,x in zip(a,b)]
            for o,(value,slope) in enumerate([b,w]):
                assert value>0 and slope>0
                result[s,i,o]=[bounds(value+slope*q)[0],bounds(slope)[1]]
    np.save(TABLE,result)


def integral_blocks(blocks):
    den=sp.ilcm(1,*[t.q for m in blocks for t in m])
    div=gcd(*(int(x*den) for m in blocks for x in m))
    return [m*sp.Rational(den,div) for m in blocks]


def saturated_basis(m,rank):
    z=integer_multiple(m)
    h,u=fmpz_mat([[int(x) for x in r] for r in z.tolist()]).hnf(transform=True)
    ids=[j for j in range(5) if not any(h[j,k] for k in range(5))]
    assert len(ids)==rank
    b=sp.Matrix(u.tolist())[ids,:].T
    assert m*b==sp.zeros(5,rank)
    return b


class Flat:
    def __init__(self,row):
        self.id=row['id']
        c,blocks=exact_model(row)
        # The largest block is the dependent scale.
        blocks=sorted(blocks,key=lambda v:v[0])
        self.ranks=[int(r) for r,_ in blocks];self.n=len(blocks);self.dim=self.n-1
        self.raw=[]
        self.poly=[]
        self.pure=[]
        for du in (0,1):
            original=[p*c.inv() if du else c*p for _,p in blocks]
            mm=integral_blocks(original);cc=sum(mm,sp.zeros(5))
            scale=1/arb(int(cc.det())).root(5)
            self.pure.append([pure_vector(mm,j)[1] for j in range(self.n)])
            pl=[]
            for i,j in PAIR(self.n):
                def wedge(x):
                    return compound(np.array(x,dtype=object))
                m=wedge(mm[i]) if i==j else wedge(mm[i]+mm[j])-wedge(mm[i])-wedge(mm[j])
                pl.append(m)
            v=[np.array(m,dtype=object) for m in mm]
            self.raw.append((mm,scale,v,pl))
            for n in range(1,self.n):
                for ids in combinations(range(self.n),n):
                    rank=sum(self.ranks[i] for i in ids)
                    b=saturated_basis(cc-sum((mm[i] for i in ids),sp.zeros(5)),rank)
                    # log squared volume equals log determinant at base + oriented log weights.
                    det=ball((b.T*cc*b).det())*scale**rank
                    req=2*STABLE.log()-det.log()
                    lam=[(1-2*du)*r*(int(i in ids)-int(self.dim in ids)) for i,r in enumerate(self.ranks[:-1])]
                    self.poly.append((lam,bounds(req)[0]))
        lows=[];highs=[]
        for j in range(self.n):
            q=[ball(v[j])*model[1] for v,model in zip(self.pure,self.raw)]
            lows.append(bounds(2*STABLE.log()-q[0].log())[0])
            highs.append(bounds(q[1].log()-2*STABLE.log())[1])
        self.low,self.high=lows,highs
        for du,edges in [(0,lows),(1,highs)]:
            for j,edge in enumerate(edges):
                z=[(1-2*du)*(F(i==j) if j<self.dim else -F(r,self.ranks[-1])) for i,r in enumerate(self.ranks[:-1])]
                self.poly.append((z,edge if not du else -edge))
        self.vertices=np.array(list(product((0,1),repeat=self.dim)),dtype=int)
        self.dmetrics=self.candidates()
        self.table=np.load(TABLE,mmap_mode='r')
        self.poly=[[list(map(float,v)),t] for v,t in self.poly]
        # All coefficients in the linear filters are integer except possibly the
        # dependent-block pure-vector tests. Use exact Fractions for their rigorous maximum.
        self.lam=[]
        for j in range(self.n):
            self.lam.append(tuple(F(i==j) if j<self.dim else -F(r,self.ranks[-1]) for i,r in enumerate(self.ranks[:-1])))
        self.slopes=[]
        for p in (1,2):
            for du in (0,1):
                vals=self.lam if p==1 else [tuple(a+b for a,b in zip(self.lam[i],self.lam[j])) for i,j in PAIR(self.n)]
                self.slopes.append([tuple((1-2*du)*a for a in seq) for seq in vals])
        self.total=sum(len(v) for v in self.slopes)

    def candidates(self):
        mm,sc,_,_=self.raw[0]
        gg=sum(mm,sp.zeros(5))
        base=sp.eye(5)
        for j in range(4):base[j+1,j]=-1
        base[:,4]=sp.Matrix([0,0,0,1,1]);dt=base.T*base
        result=[]
        for dual in (0,1):
            target=4*dt.inv() if dual else dt
            det=target.det();scalar=1/ball(det).root(5)
            choices=[]
            for j in range(self.n):
                q=ball(self.pure[0][j])*sc
                qd=ball(self.pure[1][j])*self.raw[1][1]
                N=4*self.pure[0][j]*self.pure[1][j]
                N/=((gg.det()*sum(self.raw[1][0],sp.zeros(5)).det())**sp.Rational(1,5))
                N=sp.simplify(N)
                if not N.is_Integer:
                    choices.append([]);continue
                choices.append([v for v in sp.divisors(int(N)) if v*scalar>1 and
                                (ball(N)/v)/(4*scalar)>1])
            for ns in product(*choices):
                cs=[sp.Rational(n,x) for n,x in zip(ns,self.pure[0])]
                if prod(a**r for a,r in zip(cs,self.ranks))*gg.det()!=det:continue
                m=sum((a*b for a,b in zip(cs,mm)),sp.zeros(5))
                if not all(t.is_Integer for t in m):continue
                h=np.array(m,float)*float(scalar)
                u,_=match_d(h,dual)
                if u is None:continue
                u=sp.Matrix(u)
                assert abs(u.det())==1 and u.T*m*u==target
                pars=[list(bounds((ball(a)*scalar/sc).log())) for a in cs]
                result.append(dict(dual=dual,parameter=pars,matrix=[[int(x) for x in v] for v in m.tolist()],
                                   basis=[[int(x) for x in v] for v in u.tolist()]))
        return result

    def packet(self,center,vc,rc):
        data=[None]*4
        logs=list(center)+[-sum(r*x for r,x in zip(self.ranks,center))/self.ranks[-1]]
        for du,(mm,sc,v,pl) in enumerate(self.raw):
            h=sum((am(m)*(arb((1-2*du)*z).exp()*sc) for m,z in zip(mm,logs)),arb_mat(5,5))
            u,charges=enumerate_box(h,vc,rc)
            for rank,(qs,weights) in enumerate(charges):
                mats=v if not rank else pl
                t=np.array(u,dtype=object) if not rank else compound(np.array(u,dtype=object))
                nums=[]
                for mat in mats:
                    m=t.T@mat@t
                    assert m.shape[0]**2*int(abs(m).max())*int(abs(qs).max())**2<2**61
                    nums.append(((qs@np.asarray(m,dtype=np.int64))*qs).sum(axis=1))
                labels,idx=np.unique(np.column_stack(nums),axis=0,return_inverse=True)
                assert labels.min()>=0 and int(labels.max())<2**49 and int(weights.max())*len(weights)<2**50
                wt=np.zeros(len(labels),np.int64);np.add.at(wt,idx,weights)
                scale=sc**(rank+1);hi=bounds(scale)[1]
                mid=labels*float(scale.mid());upper=np.nextafter(labels*hi,np.inf)
                upper[labels==0]=0.
                data[2*rank+du]=(mid,upper,wt)
        return data


@njit(cache=True)
def support(table,slot,mid,upper,wt,weights):
    n=mid.shape[1]
    val=np.zeros(2);beta=np.zeros((2,n))
    for i in range(len(wt)):
        # A proposal for a scalar tangent: an inexact reference choice is harmless.
        q=0.
        for j in range(n):q+=mid[i,j]*weights[j]
        k=max(DEN if slot<2 else DEN//2,int(q*DEN+.5))
        if k>MAXQ*DEN:continue
        for o in range(2):
            val[o]=down(val[o]+down(wt[i]*table[slot,k,o,0]))
            w=up(wt[i]*table[slot,k,o,1])
            for j in range(n):
                if upper[i,j]:beta[o,j]=up(beta[o,j]+up(w*upper[i,j]))
    return val,beta


@njit(cache=True)
def evaluate_vertices(const,betas,es):
    out=np.full(2,1e300)
    for o in range(2):
        for v in range(es.shape[0]):
            z=const[o]
            for j in range(es.shape[1]):
                z=down(z-up(betas[o,j]*es[v,j]))
            out[o]=min(out[o],z)
    return out


@lru_cache(16384)
def exp_edge(x,n,d):
    return bounds((arb(x)*n/d).exp())[1]


def vertex_scales(f,lo,hi):
    # Exact dyadic endpoints and rational exponents, with outward upper products.
    verts=np.where(f.vertices,hi,lo)
    cols=[]
    for slope in sum(f.slopes,[]):
        e=np.ones(len(verts))
        for i,c in enumerate(slope):
            if c:
                a=exp_edge(lo[i],c.numerator,c.denominator)
                b=exp_edge(hi[i],c.numerator,c.denominator)
                e=np.nextafter(e*np.where(f.vertices[:,i],b,a),np.inf)
        cols.append(e)
    return np.column_stack(cols)


def lower_bound(f,pkt,lo,hi):
    mid=(lo+hi)/2
    const=CONST.copy();betas=[]
    for s,(data,slopes) in enumerate(zip(pkt,f.slopes)):
        w=np.exp(np.array(slopes,float)@mid)
        c,b=support(f.table,s,*data,w)
        const=np.nextafter(const+c,-np.inf);betas.append(b)
    z=evaluate_vertices(const,np.hstack(betas),vertex_scales(f,lo,hi))
    return z


if __name__=='__main__':
    make_table()

@njit(cache=True)
def fast_vertices(edge,ranks,flags):
    n=len(ranks);d=n-1
    pairs=n*(n+1)//2
    z=np.zeros((len(flags),2*n+2*pairs))
    for vi in range(len(flags)):
        for du in (0,1):
            vals=np.empty(n);last=1.
            for j in range(d):
                bit=flags[vi,j]
                vals[j]=edge[du,j,bit,0]
                last=up(last*edge[du,j,bit,1])
            vals[-1]=last
            z[vi,du*n:(du+1)*n]=vals
            q=2*n+du*pairs
            for i in range(n):
                for j in range(i,n):
                    z[vi,q]=up(vals[i]*vals[j]);q+=1
    return z


def fast_scales(f,lo,hi):
    edge=np.empty((2,f.dim,2,2))
    for du,sign in [(0,1),(1,-1)]:
        for j,r in enumerate(f.ranks[:-1]):
            for bit,x in enumerate([lo[j],hi[j]]):
                edge[du,j,bit,0]=exp_edge(x,sign,1)
                edge[du,j,bit,1]=exp_edge(x,-sign*r,f.ranks[-1])
    return fast_vertices(edge,np.array(f.ranks),f.vertices)


@njit(cache=True)
def outside_poly(m,t,lo,hi):
    for i in range(len(t)):
        s=0.
        for j in range(len(lo)):
            a=m[i,j]
            s=up(s+up(a*(hi[j] if a>=0 else lo[j])))
        if s<=t[i]:return i
    return -1


@njit(cache=True)
def ball_match(par,ranks,lo,hi):
    n=len(ranks);a=0.;b=0.
    for i in range(n-1):
        a=down(a-up(hi[i]*ranks[i]));b=up(b-down(lo[i]*ranks[i]))
    a=down(a/ranks[-1]);b=up(b/ranks[-1])
    low=1e300;idx=-1
    for j in range(len(par)):
        w=0.
        for i in range(n):
            ll=a if i==n-1 else lo[i]
            rr=b if i==n-1 else hi[i]
            delta=max(abs(down(ll-par[j,i,1])),abs(up(rr-par[j,i,0])))
            w=up(w+up(ranks[i]*up(delta*delta)))
        if w<low:low=w;idx=j
    return idx,low


def proof_bound(f,pkt,lo,hi):
    mid=(lo+hi)/2
    const=CONST.copy();betas=[]
    if not hasattr(f,'numeric_slopes'):
        f.numeric_slopes=[np.array(p,float) for p in f.slopes]
    for s,(data,slopes) in enumerate(zip(pkt,f.numeric_slopes)):
        c,b=support(f.table,s,*data,np.exp(slopes@mid))
        const=np.nextafter(const+c,-np.inf);betas.append(b)
    return evaluate_vertices(const,np.hstack(betas),fast_scales(f,lo,hi))
