"""Angular certificates through the sixth variation at the two D centers."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial
import argparse
import gzip
import json

import clarabel
from flint import arb, ctx, fmpz_mat
import numpy as np
from scipy import sparse
from scipy.linalg import qr
import sympy as sp

from ambient import bounds
from geodesic_moments import DirectionMoments
from geodesic_tensors import action, orbits
from local_radial_moments import OUT, exact, load


class Six:
    minimum=DirectionMoments.minimum

    def __init__(self):
        self.coord,perm,mask=action(5)
        self.monomials=[()]+[k for n in range(1,7) for k,_ in orbits(5,n)]
        self.n=len(self.monomials);self.tag={};self.mult=[]
        for j,mon in enumerate(self.monomials):
            group=set(map(tuple,np.sort(perm[:,mon],axis=1).tolist()))
            self.mult.append(len(group))
            for v in group:self.tag[v]=j
        self.equations,self.rhs=self.identities()
        self.blocks=self.character_forms(mask)
        cones=[clarabel.ZeroConeT(len(self.rhs))]
        matrices=[sparse.csc_matrix(self.equations)]
        for m in self.blocks:
            a,b=np.tril_indices(len(m))
            matrices.append(sparse.csc_matrix(-m[a,b]*np.where(a==b,1.,np.sqrt(2.))[:,None]))
            cones.append(clarabel.PSDTriangleConeT(len(m)))
        A=sparse.vstack(matrices,format='csc')
        s=clarabel.DefaultSettings();s.verbose=False;s.max_threads=1;s.max_iter=140
        s.chordal_decomposition_enable=False
        s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2e-9
        self.solver=clarabel.DefaultSolver(sparse.csc_matrix((self.n,self.n)),np.zeros(self.n),
                       A,np.r_[self.rhs,np.zeros(A.shape[0]-len(self.rhs))],cones,s)

    def identities(self):
        trace=[(1,(i,)) for i,(a,b) in enumerate(self.coord) if a==b]
        norm=[(1 if a==b else 2,(i,i)) for i,(a,b) in enumerate(self.coord)]
        rows=[np.eye(1,self.n,dtype=np.int64)[0]]
        labels=[("unit",())]
        for terms,d,const in [(trace,1,0),(norm,2,-1)]:
            for key in self.monomials:
                if len(key)>6-d:continue
                v=np.zeros(self.n,dtype=np.int64);v[self.tag[key]]=const
                for c,mon in terms:v[self.tag[tuple(sorted(key+mon))]]+=c
                rows.append(v)
                labels.append(("trace" if d==1 else "norm",key))
        rows=np.array(rows);rhs=np.r_[1,np.zeros(len(rows)-1,dtype=np.int64)]
        ids=list(sp.Matrix(rows.T).rref()[1])
        self.row_identity=[labels[i] for i in ids]
        return rows[ids],rhs[ids]

    def character_forms(self,mask):
        group=[]
        for bits in range(4):
            order=[i^((bits>>(i//2))&1) if i<4 else 4 for i in range(5)]
            group.append([self.coord.index(tuple(sorted((order[i],order[j])))) for i,j in self.coord])
        out=[]
        self.row_polynomials=[]
        for parity in (0,3,15):
            universe={u for k in range(4) for u in combinations_with_replacement(range(15),k)
                      if int(np.bitwise_xor.reduce([int(mask[a]) for a in u],initial=0,dtype=int))==parity}
            polys=[[] for _ in range(4)]
            while universe:
                u=min(universe,key=lambda k:(len(k),k))
                images=[tuple(sorted(g[i] for i in u)) for g in group]
                universe.difference_update(images)
                for chi in range(4):
                    co=Counter()
                    for g,v in enumerate(images):co[v]+=(-1)**((g&chi).bit_count())
                    div=max(map(abs,co.values()))
                    if div:polys[chi].append({k:v//div for k,v in co.items() if v})
            for bank in polys:
                if not bank:continue
                # Row selection only weakens the PSD necessary condition.
                rng=np.random.default_rng(369063+parity)
                sample=rng.normal(size=(240,15))
                diag=[i for i,(a,b) in enumerate(self.coord) if a==b]
                sample[:,diag]-=sample[:,diag].mean(axis=1)[:,None]
                sample/=np.sqrt(2*(sample**2).sum(1)-(sample[:,diag]**2).sum(1))[:,None]
                V=np.column_stack([sum(c*np.prod(sample[:,key],axis=1) for key,c in p.items()) for p in bank])
                _,R,idx=qr(V,mode='economic',pivoting=True)
                sel=sorted(idx[:int(np.sum(abs(R.diagonal())>1e-8))]);bank=[bank[i] for i in sel]
                if not bank:continue
                M=np.zeros((len(bank),len(bank),self.n),dtype=np.int16)
                for i,P in enumerate(bank):
                    for j,Q in enumerate(bank[:i+1]):
                        for a,c in P.items():
                            for b,d in Q.items():M[i,j,self.tag[tuple(sorted(a+b))]]+=c*d
                        M[j,i]=M[i,j]
                out.append(M)
                self.row_polynomials.append([[ [list(key),int(c)] for key,c in P.items()] for P in bank])
        return out


@lru_cache(None)
def geometry():return Six()


@lru_cache(None)
def polynomials(ob):
    from local_radial_moments import coefficients
    from geodesic_moments import problem
    D=geometry();small=problem('D5')
    data=[[arb(0) for j in range(D.n)] for k in range(5)]
    for j,v in enumerate(coefficients(ob)):
        for key,co in zip(small.monomials,v):
            data[j][D.tag[key]]=co
    for degree in (5,6):
        z=load(f'radial_polynomial_{degree}.json')
        for item in z['orbits']:
            k=D.tag[tuple(item['key'])]
            assert item['multiplicity']==D.mult[k]
            a,b=item['coeff'][ob]
            data[degree-2][k]=D.mult[k]*arb(a).union(arb(b))
    return data


def polynomial(ob,l,h,j):
    base=polynomials(ob)
    weights=[]
    for k in range(5):
        value=sum(F(comb(j,n)*comb(4-j,k-n),comb(4,k))*h**n*l**(k-n)
                  for n in range(max(0,k-4+j),min(k,j)+1))
        weights.append(exact(value/F(factorial(k+1))))
    return [sum((v[i]*w for v,w in zip(base,weights)),arb(0)) for i in range(len(base[0]))]


def certificate(c):
    D=geometry();_,_,v,blocks=D.minimum([float(a.mid()) for a in c],True)
    den=2**32
    def dyadic(x):
        assert np.max(np.abs(x))*den < 2**51
        return np.rint(x*den).astype(np.int64).tolist()
    return dict(den=den,linear=dyadic(v),matrices=[dyadic(B) for B in blocks])


def verify(c,w):
    D=geometry();den=w['den'];lin=np.array(w['linear'],dtype=object)
    delta=(D.equations.T@lin)*den
    assert len(w['matrices'])==len(D.blocks)
    for poly,factor in zip(D.blocks,w['matrices']):
        U=fmpz_mat(factor);M=U*U.transpose();assert M.nrows()==len(poly)
        for i in range(len(poly)):
            for j in range(i+1):
                v=int(M[i,j])*(1 if i==j else 2)
                for k in np.flatnonzero(poly[i,j]):
                    delta[k]-=v*int(poly[i,j,k])
    residual=[a+arb(int(d))/den**2 for a,d in zip(c,delta)]
    return residual[0]-sum((abs(z) for z in residual[1:]),arb(0))-arb(int(lin@D.rhs))/den


def error(ob,h):
    from local_radial_moments import remaining
    r=exact(h)
    # The removed two rounded lower coefficients in remaining must be exactly
    # identical. Arb subtraction encloses the resulting tail after cancellation.
    return remaining(ob,h)-sum(min(arb(0),arb(load(f'radial_flatten_{j}.json')['global_min'][ob]))*
                               r**(j-2)/factorial(j-1) for j in (5,6))


def test(ob,l,h):
    dest=OUT/f'six_{ob}_{l.numerator}_{l.denominator}_{h.numerator}_{h.denominator}.json.gz'
    if dest.exists():
        with gzip.open(dest,'rt') as f:row=json.load(f)
        assert row['ob']==ob and row['l']==str(l) and row['h']==str(h)
        witness=row['gram']
    else:witness=[certificate(polynomial(ob,l,h,j)) for j in range(5)]
    b=[bounds(verify(polynomial(ob,l,h,j),w))[0] for j,w in enumerate(witness)]
    er=bounds(error(ob,h))[0]
    doc=dict(ob=ob,l=str(l),h=str(h),lower=bounds(arb(min(b))+arb(er))[0],poly=b,remainder=er,gram=witness)
    if not dest.exists():
        with gzip.open(dest,'wt') as f:json.dump(doc,f,separators=(',',':'))
    print(ob,l,h,doc['lower'],min(b),er,flush=True)
    return doc


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=12);p.add_argument('--stop',type=int,default=23)
    p.add_argument('--den',type=int,default=64);p.add_argument('--objectives',type=int,nargs='+',default=[0,2])
    a=p.parse_args();ctx.prec=168
    for ob in a.objectives:
        for i in range(a.start,a.stop):
            z=test(ob,F(i,a.den),F(i+1,a.den))
