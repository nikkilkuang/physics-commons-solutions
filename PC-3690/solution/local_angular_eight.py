"""Angular moment Gram certificates through degree eight at the two D forms."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, gcd, prod
from pathlib import Path
from time import perf_counter
import gzip
import json

import clarabel
import numpy as np
from flint import arb,ctx,fmpz_mat
from scipy import sparse
from scipy.linalg import qr

from ambient import bounds
from geodesic_moments import DirectionMoments
from geodesic_tensors import action,orbits
from local_radial_moments import coefficients,exact
from local_radial_curvature import contour
from radial_contour import norm_floor

DATA=Path(__file__).resolve().parent/'data'
OUT=DATA/'local_d_annuli/eight_angular'


def read(path):
    return json.loads(path.read_text())


def partitions(k,m=None):
    if not k:
        yield ()
    else:
        for i in range(1,min(k,m or k)+1):
            for rest in partitions(k-i,i):yield (i,*rest)


def tableau(shape,sites):
    rows=[];i=0
    for t in shape:
        rows.append(sites[i:i+t]);i+=t
    cols=[tuple(w[i] for w in rows if len(w)>i) for i in range(shape[0])] if shape else []
    return rows,cols


def subgroup(groups,alternating):
    for vals in product(*(permutations(z) for z in groups)):
        perm=list(range(5));sgn=1
        for group,order in zip(groups,vals):
            for i,j in zip(group,order):perm[i]=j
            if alternating:
                sgn*=(-1)**sum(a>b for k,a in enumerate(order) for b in order[k+1:])
        yield perm,sgn


def independent_rows(values):
    _,R,ix=qr(values,pivoting=True,mode='economic')
    return sorted(ix[:np.sum(abs(R.diagonal())>1.e-8)])


class Angular:
    minimum=DirectionMoments.minimum

    def __init__(self):
        self.coord,perms,mask=action(5)
        self.monomials=[()];self.tag={():0};self.mult=[1]
        for n in range(1,9):
            z=list(orbits(5,n)) if n<=3 else [(tuple(r['key']),r['multiplicity']) for r in read(DATA/f'radial_polynomial_{n}.json')['orbits']]
            for word,m in z:
                group=set(map(tuple,np.sort(perms[:,word],axis=1).tolist()))
                assert m==len(group) and min(group)==word
                j=len(self.monomials);self.monomials.append(word);self.mult.append(m)
                for k in group:
                    assert k not in self.tag
                    self.tag[k]=j
        self.n=len(self.monomials)
        self.equations,self.rhs=self.identities()
        self.row_polynomials=[];self.blocks=[]
        for parity in ((),(0,1),(0,1,2,3)):self.add_blocks(parity,mask)
        cones=[clarabel.ZeroConeT(len(self.rhs))];matrices=[sparse.csc_matrix(self.equations)]
        for M in self.blocks:
            a,b=np.tril_indices(len(M));matrices.append(sparse.csc_matrix(-M[a,b]*np.where(a==b,1.,np.sqrt(2.))[:,None]))
            cones.append(clarabel.PSDTriangleConeT(len(M)))
        A=sparse.vstack(matrices,format='csc')
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=160
        settings.chordal_decomposition_enable=False
        settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=1.e-9
        self.solver=clarabel.DefaultSolver(sparse.csc_matrix((self.n,self.n)),np.zeros(self.n),
                       A,np.r_[self.rhs,np.zeros(A.shape[0]-len(self.rhs))],cones,settings)
        print('moments',self.n,'linear',len(self.rhs),'Gram sizes',[len(m) for m in self.blocks],flush=True)

    def identities(self):
        rows=[np.eye(1,self.n,dtype=int)[0]];labels=[('unit',())]
        trace=[((j,),1) for j,(a,b) in enumerate(self.coord) if a==b]
        length=[((j,j),1 if a==b else 2) for j,(a,b) in enumerate(self.coord)]
        for degree,co,name,const in [(1,trace,'trace',0),(2,length,'norm',-1)]:
            for k in self.monomials:
                if degree+len(k)>8:continue
                v=np.zeros(self.n,int);v[self.tag[k]]=const
                for t,c in co:v[self.tag[tuple(sorted(k+t))]]+=c
                rows.append(v);labels.append((name,k))
        rows=np.array(rows);inds=independent_rows(rows.T)
        self.row_identity=[labels[i] for i in inds]
        return rows[inds],np.array([int(i==0) for i in inds])

    def add_blocks(self,sites,mask):
        bits=sum(1<<k for k in sites);rest=tuple(i for i in range(5) if i not in sites)
        keys=[k for d in range(5) for k in combinations_with_replacement(range(15),d)
              if int(np.bitwise_xor.reduce([int(mask[i]) for i in k],initial=0,dtype=int))==bits]
        label={k:i for i,k in enumerate(keys)}
        pair=np.array([[self.tag[tuple(sorted(k+t))] for t in keys] for k in keys],np.int32)
        rng=np.random.default_rng(3690612+bits)
        test=rng.normal(size=(240,15));dg=[i for i,(a,b) in enumerate(self.coord) if a==b]
        test[:,dg]-=test[:,dg].mean(axis=1)[:,None]
        test/=np.sqrt(2*(test*test).sum(1)-(test[:,dg]**2).sum(1))[:,None]
        mval=np.array([np.prod(test[:,k],axis=1)*2**len(k) for k in keys]).T
        for s,t in product(partitions(len(sites)),partitions(len(rest))):
            u,v=tableau(s,sites);w,x=tableau(t,rest)
            ops=Counter()
            for a,_ in subgroup(u+w,False):
                for b,sign in subgroup(v+x,True):
                    perm=tuple(a[b[i]] for i in range(5))
                    ops[perm]+=sign
            M=np.zeros((len(keys),len(keys)),np.int16);col=np.arange(len(keys))
            for p,h in ops.items():
                mapper=[self.coord.index(tuple(sorted((p[i],p[j])))) for i,j in self.coord]
                dest=[label[tuple(sorted(mapper[i] for i in k))] for k in keys]
                M[dest,col]+=h
            for j in range(len(keys)):
                div=int(np.gcd.reduce(abs(M[:,j]))) or 1;M[:,j]//=div
            indices=independent_rows(mval@M)
            if not indices:continue
            # Each retained column is an actual polynomial. No representation
            # completeness or numerical rank decision is used in verification.
            bank=[]
            for j in indices:
                ix=np.flatnonzero(M[:,j]);bank.append((ix,M[ix,j].astype(np.int64)*2**len(keys[j])))
            B=np.zeros((len(bank),len(bank),self.n),dtype=np.int32)
            for j,(y,vv) in enumerate(bank):
                for i,(z,ww) in enumerate(bank[:j+1]):
                    assert sum(map(abs,vv))*sum(map(abs,ww))<2**29
                    b=np.bincount(pair[np.ix_(y,z)].ravel(),weights=np.outer(vv,ww).ravel(),minlength=self.n)
                    B[i,j]=B[j,i]=b.astype(np.int32)
            self.blocks.append(B)
            self.row_polynomials.append([[[list(keys[k]),int(h)] for k,h in zip(ix,v)] for ix,v in bank])
        print('parity',sites,'monomials',len(keys),'blocks',len(self.blocks),flush=True)

    def write_geometry(self):
        doc=dict(monomials=self.monomials,identities=self.row_identity,banks=self.row_polynomials)
        dest=OUT/'geometry.json.gz'
        if dest.exists():
            with gzip.open(dest,'rt') as f:assert json.load(f)==json.loads(json.dumps(doc))
        else:
            with gzip.open(dest,'wt') as f:json.dump(doc,f,separators=(',',':'))


@lru_cache(None)
def geometry():
    d=Angular();d.write_geometry();return d


@lru_cache(None)
def angular_coefficients(ob):
    from geodesic_moments import problem
    d=geometry();small=problem('D5')
    ret=[[arb(0) for _ in range(d.n)] for k in range(7)]
    for k,row in enumerate(coefficients(ob)):
        for key,c in zip(small.monomials,row):ret[k][d.tag[key]]=c
    for k in range(5,9):
        for item in read(DATA/f'radial_polynomial_{k}.json')['orbits']:
            j=d.tag[tuple(item['key'])];a,b=item['coeff'][ob]
            ret[k-2][j]=d.mult[j]*arb(a).union(arb(b))
    return ret


def coefficient(ob,x,n):
    d=geometry();raw=angular_coefficients(ob)
    return [sum((raw[k][j]*exact(x**k*(n-k-1)/(n*factorial(k+1))) for k in range(7)),arb(0)) for j in range(d.n)]


@lru_cache(None)
def absolute(key):
    if not key:return arb(1)
    d=geometry();v=arb(1);n=len(key)
    for j,m in Counter(key).items():
        a,b=d.coord[j]
        v*=exact(F(m,n*(1 if a==b else 2)))**m
    return v.sqrt().upper()


def witness(c):
    d=geometry();opt,_,v,b=d.minimum([float(x.mid()) for x in c],True)
    den=2**35
    def ints(A):
        assert np.max(abs(A))*den<2**52
        return np.rint(A*den).astype(np.int64).tolist()
    return dict(den=den,equalities=ints(v),squares=[ints(B) for B in b]),opt


def residual(c,w):
    d=geometry();y=np.array(w['equalities'],dtype=object);den=w['den']
    delta=(d.equations.T@y)*den
    for M,B in zip(d.blocks,w['squares']):
        u=fmpz_mat(B);g=u*u.transpose()
        for i in range(len(M)):
            for j in range(i+1):
                a=int(g[i,j])*(1 if i==j else 2)
                ix=np.flatnonzero(M[i,j])
                for k in ix:delta[k]-=a*int(M[i,j,k])
    z=[v+arb(int(t))/den**2 for t,v in zip(delta,c)]
    return z[0]-sum((abs(t)*absolute(k) for k,t in zip(d.monomials[1:],z[1:])),arb(0))-arb(int(y@d.rhs))/den


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('--radii',nargs='+',default=['17/32','9/16','5/8','11/16'])
    a.add_argument('--centers',type=int,nargs='+',default=[0,2]);a.add_argument('--order',type=int,default=10)
    args=a.parse_args();OUT.mkdir(exist_ok=True);ctx.prec=160
    for ob in args.centers:
        for s in args.radii:
            r=F(s);c=coefficient(ob,r,args.order)
            w,obj=witness(c);b=residual(c,w)
            tail=contour(ob,r,r,args.order)
            high=sum(min(arb(0),norm_floor(k,ob))*exact(r)**(k-2)*(args.order+1-k)/(args.order*factorial(k-1)) for k in range(9,args.order+1))
            print('probe',ob,r,'SDP',obj,'bound',float(b.lower()),'high',float(high.lower()),'contour',float(tail),flush=True)
            dest=OUT/f'probe_{ob}_{r.numerator}_{r.denominator}_{args.order}.json.gz'
            with gzip.open(dest,'wt') as f:json.dump(dict(ob=ob,r=s,order=args.order,w=w,bound=bounds(b)[0]),f,separators=(',',':'))
