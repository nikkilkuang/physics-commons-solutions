"""Invariant moments of the unit tangent for fourth-degree shell supports in rank five."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from functools import lru_cache
import json
from math import sqrt

import clarabel
import numpy as np
from scipy import sparse
from scipy.linalg import null_space
import sympy as sp

from geodesic_tensors import action, orbits


class DirectionMoments:
    """The relaxed problem uses the Gram matrix of polynomials of degree at most two."""
    def __init__(self, chart):
        self.dim = 5 if chart == 'D5' else 6
        coord, permutations, mask = action(self.dim)
        self.coord = coord
        self.monomials = [()] + [key for k in range(1, 5) for key, n in orbits(self.dim, k)]
        self.represented = []
        self.tag = {}
        for j, key in enumerate(self.monomials):
            group = sorted(set(map(tuple, np.sort(permutations[:, key], axis=1).tolist())))
            self.represented.append(np.asarray(group, dtype=int))
            for item in group:
                self.tag[item] = j
        self.n = len(self.monomials)
        if self.dim == 5:
            trace = [(i,) for i, (a,b) in enumerate(coord) if a == b]
            norm = Counter({(i,i): 1 if a == b else 2 for i,(a,b) in enumerate(coord)})
            pivot = next(i for i,(a,b) in reversed(list(enumerate(coord))) if a == b)
        else:
            trace = [(i,) for i in range(15)]
            norm = Counter({(i,i): 2 for i in range(15)})
            for a in range(6):
                idx = [i for i,e in enumerate(coord) if a in e]
                norm.update(tuple(sorted((i,j))) for i,j in product(idx,repeat=2))
            pivot = 14
        self.trace = trace
        self.norm = norm
        rows, rhs = [np.eye(1,self.n,dtype=int)[0]], [1]
        for deg, pol, const in [(3, Counter(trace), 0), (2, norm, -1)]:
            for key in self.monomials:
                if len(key) > deg:
                    continue
                a = np.zeros(self.n, dtype=int)
                a[self.tag[key]] = const
                for mon, value in pol.items():
                    k = self.tag.get(tuple(sorted(key + mon)))
                    if k is not None:
                        a[k] += value
                rows.append(a)
                rhs.append(0)
        select = list(sp.Matrix(np.asarray(rows).T).rref()[1])
        self.equations = np.array(rows)[select]
        self.rhs = np.array(rhs)[select]
        # Deleting dependent coordinates keeps every retained principal minor valid.
        # Completeness of this reduced basis is unnecessary for a lower bound.
        ids = [j for j in range(15) if j != pivot]
        basis = [()] + [(j,) for j in ids] + list(combinations_with_replacement(ids,2))
        basis.remove((ids[0],ids[0]))
        blocks = {}
        for key in basis:
            bits = 0
            for j in key:
                bits ^= int(mask[j])
            blocks.setdefault(bits, []).append(key)
        self.blocks = []
        cones = [clarabel.ZeroConeT(len(self.rhs))]
        mats = [sparse.csc_matrix(self.equations)]
        if self.dim==5:
            for bits,members in sorted(blocks.items()):
                mat=np.array([[self.tag.get(tuple(sorted(a+b)),-1) for b in members] for a in members])
                assert mat.min()>=0
                self.blocks.append(mat)
        else:
            self.blocks=self.character_blocks()
        for mat in self.blocks:
            j,i=np.tril_indices(len(mat))
            data=-np.where(i==j,1.,sqrt(2.))
            if mat.ndim==2:
                put=sparse.csc_matrix((data,(np.arange(len(j)),mat[i,j])),shape=(len(j),self.n))
            else:
                put=sparse.csc_matrix(data[:,None]*mat[i,j])
            mats.append(put)
            cones.append(clarabel.PSDTriangleConeT(len(mat)))
        settings = clarabel.DefaultSettings()
        settings.verbose = False
        settings.max_iter = 120
        settings.max_threads = 1
        settings.chordal_decomposition_enable = False
        settings.tol_gap_abs = settings.tol_gap_rel = settings.tol_feas = 2.e-9
        A = sparse.vstack(mats, format='csc')
        self.solver = clarabel.DefaultSolver(sparse.csc_matrix((self.n,self.n)), np.zeros(self.n),
                    A, np.r_[self.rhs, np.zeros(A.shape[0]-len(self.rhs))], cones, settings)

    def character_blocks(self):
        # Three disjoint transpositions commute. Each orbit Fourier sum is an
        # actual polynomial; every block below is its orbit-averaged Gram matrix.
        from scipy.linalg import qr
        H=[]
        for bits in range(8):
            p=[a^((bits>>(a//2))&1) for a in range(6)]
            H.append([self.coord.index(tuple(sorted((p[i],p[j])))) for i,j in self.coord])
        keys=[()]+[(i,) for i in range(15)]+list(combinations_with_replacement(range(15),2))
        seen=set()
        parts=[[] for i in range(8)]
        for key in keys:
            if key in seen:continue
            images=[tuple(sorted(M[i] for i in key)) for M in H]
            seen.update(images)
            for chi in range(8):
                pol=Counter()
                for h,mon in enumerate(images):
                    pol[mon]+=1 if (h&chi).bit_count()%2==0 else -1
                norm=max(abs(w) for w in pol.values())
                if norm:
                    parts[chi].append({mon:(v//norm)*4**len(mon) for mon,v in pol.items() if v})
        sample=self.samples(80).mean(axis=0)
        out=[]
        for polys in parts:
            X=np.zeros((len(polys),len(polys),self.n),dtype=np.int32)
            for i,P in enumerate(polys):
                for j,Q in enumerate(polys[:i+1]):
                    for a,v in P.items():
                        for b,w in Q.items():
                            X[i,j,self.tag[tuple(sorted(a+b))]]+=v*w
                    X[j,i]=X[i,j]
            # Row selection is a proposal. Any subset of actual polynomials
            # supplies a positive semidefinite constraint for every direction.
            B=X@sample
            _,R,idx=qr(B,pivoting=True,mode='economic')
            rank=sum(abs(R.diagonal())>1.e-9)
            ii=sorted(idx[:rank])
            out.append(X[ii][:,ii])
        return out

    def minimum(self, objective, dual=False):
        c = np.asarray(objective, dtype=float)
        # Constant offsets are handled separately to improve scaling.
        c0 = c[0]
        q = c.copy()
        q[0] = 0.
        scale = max(1.e-8, np.max(np.abs(q)))
        self.solver.update(q=q/scale)
        sol = self.solver.solve()
        if str(sol.status) not in ('Solved','AlmostSolved','InsufficientProgress'):
            raise ArithmeticError(str(sol.status))
        y = np.asarray(sol.x)
        if abs(self.equations @ y - self.rhs).max() > 1.e-5:
            raise ArithmeticError('conic moment equations')
        if not dual:
            return c @ y, y
        v = np.asarray(sol.z)*scale
        # For the equality contribution the lower constant is -rhs^T z.
        # q + E^T z - A^*(Z) = 0, with each Z positive semidefinite.
        offset = len(self.rhs)
        eq = v[:offset]
        factors = []
        for mat in self.blocks:
            j,i = np.tril_indices(len(mat))
            packed = v[offset:offset+len(j)]
            offset += len(j)
            B = np.zeros((len(mat),len(mat)))
            B[i,j] = B[j,i] = packed/np.where(i==j,1.,sqrt(2.))
            lam,U = np.linalg.eigh(B)
            factors.append(U*np.sqrt(np.maximum(0.,lam))[None,:])
        assert offset == len(v)
        return c @ y, c0, eq, factors

    def samples(self, n=48):
        rng = np.random.default_rng(369053)
        coords = self.coord
        basis = np.eye(5) if self.dim == 5 else null_space(np.ones((1,6)))
        xs = []
        for j in range(n):
            R = np.linalg.qr(rng.normal(size=(5,5)))[0]
            if self.dim == 5 and j < 12:
                R = np.eye(5)
            L = rng.normal(size=5)
            if j < 32:
                k = 1+j%4
                L = np.r_[np.full(k,5-k),np.full(5-k,-k)]*(-1 if j%8<4 else 1)
            L = L-np.mean(L)
            L /= np.linalg.norm(L)
            S = (basis @ R * L) @ (basis @ R).T
            xs.append([S[i,k] for i,k in coords])
        X = np.asarray(xs)
        out = np.ones((n,self.n))
        for j,group in enumerate(self.represented[1:],1):
            out[:,j] = np.prod(X[:,group],axis=2).mean(axis=1)
        assert abs(out @ self.equations.T - self.rhs).max()<1.e-12
        return out


@lru_cache(3)
def problem(chart):
    return DirectionMoments(chart)


def shell_matrix(rec):
    from geodesic_exchange import tensor_data
    D = problem(rec['chart'])
    tab = tensor_data(rec['chart'])['tensors']
    n = len(rec['features'])
    mat = np.zeros((n*len(rec['shells']),D.n))
    mat[::n,0] = 1.
    inds = [0]*4
    slots = {}
    for pos,(s,b,N) in enumerate(rec['shells']):
        raw = 2*(s//2)+(s%2 ^ rec['reverse'])
        for j,key in enumerate(rec['features']):
            slots[raw,inds[s],tuple(key)] = pos*n+j
        inds[s]+=1
    for deg in range(2,rec['power']+1):
        t = tab[str(deg)]
        rows = [(s,i,tuple(key)) for s,i,key in t['entries']]
        ids = [i for i,key in enumerate(rows) if key in slots]
        select = [slots[rows[i]] for i in ids]
        fac = [(1 if rows[i][0]<2 else 2) for i in ids]
        fac = np.power(np.array(fac)*(5-np.array(fac))/5, -deg*.5)
        for key,sz,vals in t['orbits']:
            mat[select,D.tag[tuple(key)]] = sz*fac*np.array([float(Fraction(vals[i])) for i in ids])
    return mat


if __name__ == '__main__':
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser()
    p.add_argument('record',type=Path)
    a=p.parse_args()
    rec=json.loads(a.record.read_text())
    D=problem(rec['chart'])
    M=shell_matrix(rec)
    c=np.ravel(rec['support']) @ M
    value,c0,z,BB=D.minimum(c,True)
    residual=c+D.equations.T@z
    residual[0]-=c0
    for B,mat in zip(BB,D.blocks):
        if mat.ndim==2:np.add.at(residual,mat.ravel(),-(B@B.T).ravel())
        else:residual-=np.tensordot(B@B.T,mat,axes=2)
    print(D.n,[len(t) for t in D.blocks],len(z),value,c0-D.rhs@z,np.abs(residual).sum(),
          (D.samples() @ c).min())


def certified_average(rec, certificate=None):
    """Verify a rational sum of squares on orbit-averaged angular coordinates."""
    from flint import arb, fmpz_mat
    from check_axis_functional import ins
    from verify_spectral import A
    from geodesic_exchange import tensor_data
    D=problem(rec['chart'])
    M=shell_matrix(rec)
    coeff=np.ravel(rec['support'])
    if certificate is None:
        _,_,eq,blocks=D.minimum(coeff@M,True)
        den=2**36
        def dyadic(v):
            assert np.max(np.abs(v))*den < 2**50
            return np.rint(v*den).astype('int64').tolist()
        certificate=dict(denominator=den,linear=dyadic(eq),factors=[dyadic(B) for B in blocks])
    den=certificate['denominator']
    ez=np.array(certificate['linear'],dtype=object)
    assert type(den) is int and den>0 and all(type(z) is int for z in ez)
    assert ez.shape==(len(D.rhs),)
    total=(D.equations.T@ez)*den
    offset=-sum(a*int(b) for a,b in zip(ez,D.rhs))
    assert len(D.blocks)==len(certificate['factors'])
    for ids,B in zip(D.blocks,certificate['factors']):
        assert len(B)==len(ids) and all(len(v)==len(ids) and all(type(z) is int for z in v) for v in B)
        U=fmpz_mat(B)
        Q=U*U.transpose()
        for i in range(len(ids)):
            for j in range(i+1):
                value=int(Q[i,j])*(1 if i==j else 2)
                if ids.ndim==2:total[ids[i,j]]-=value
                else:
                    for k in np.flatnonzero(ids[i,j]):
                        total[k]-=value*int(ids[i,j,k])
    r=[arb(int(t))/(den*den) for t in total]
    r[0]+=sum((A(ins(a[0])) for a in rec['support']),arb(0))
    weights={};counts=[0]*4
    for i,(s,b,N) in enumerate(rec['shells']):
        side=2*(s//2)+(s%2 ^ rec['reverse'])
        bp=(arb((1+s//2)*(4-s//2))/5).sqrt()
        for j,(a,b,c) in enumerate(rec['features']):
            weights[side,counts[s],(a,b,c)]=A(ins(rec['support'][i][j]))/bp**(a+2*b+3*c)
        counts[s]+=1
    table=tensor_data(rec['chart'])['tensors']
    for m in range(2,rec['power']+1):
        t=table[str(m)]
        cols=[(i,weights[s,j,tuple(k)]) for i,(s,j,k) in enumerate(t['entries']) if (s,j,tuple(k)) in weights]
        for ky,size,vals in t['orbits']:
            idx=D.tag[tuple(ky)]
            r[idx]+=size*sum((z*A(Fraction(vals[i])) for i,z in cols),arb(0))
    error=sum((abs(v) for v in r[1:]),arb(0))
    return arb(int(offset))/den+r[0]-error,error,certificate
