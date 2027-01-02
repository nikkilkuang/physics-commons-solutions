"""Finite reduced charts for the eight remaining four-dimensional fixed-form cones."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb, arb_mat
from scipy.optimize import linprog
from sympy.matrices.normalforms import hermite_normal_form

from ambient import bounds
from binary_support import am, wedge
from catalogue import TABLE as CARAT, lines, matrix
from flat_support import DATA, STABLE, saturated_basis
from lines import ball


def missing(dim=4):
    rows=json.loads((DATA/'strata_catalogue.json').read_text())
    split=json.loads((DATA/'split_classes.json').read_text())
    flats={v['id'] for v in json.loads((DATA/'higher_flats.json').read_text())}
    return [r for r in rows if r['dim']==dim and r['id'] not in split and r['id'] not in flats]


def base_data(row):
    name=row['family'];complex_block="'" in name
    quadratic='2-2' in name
    metric=sp.Matrix([[2,-1],[-1,2]]) if quadratic else sp.eye(2)
    unit=sp.Matrix([[0,-1],[1,-int(quadratic)]])
    data=lines(CARAT/'dim5'/name)
    centers=[sp.eye(5)]+[matrix(data) for _ in range(int(data.pop(0)[1:]))]
    b=centers[row['zclass']-1]
    if name=='1,1;1;1;1':
        blocks=[sp.eye(1) for _ in range(5)];units=[sp.eye(1)]
    elif complex_block:
        blocks=[metric,metric,sp.eye(1)]
        units=[sp.eye(2),unit]
    else:
        b=b[[2,3,0,1,4],:]
        blocks=[sp.eye(1),sp.eye(1),metric,sp.eye(1)]
        units=[sp.eye(1)]
    return b,blocks,units


def action(unit):
    r=unit.rows
    a=sp.zeros(5);a[:r,r:2*r]=unit
    return a


def block_metrics(blocks):
    matrices=[];start=0
    for block in blocks:
        m=sp.zeros(5);m[start:start+block.rows,start:start+block.rows]=block
        matrices.append(m);start+=block.rows
    assert start==5
    return matrices


def factor(row):
    b,blocks,units=base_data(row)
    base=block_metrics(blocks)
    ref=[b.T*a*b for a in base]
    for unit in units:
        n=action(unit);ref.append(b.T*(base[0]*n+n.T*base[0])*b)
    cat=[sp.Matrix(v).reshape(25,1) for v in row['forms']]
    ref=[v.reshape(25,1) for v in ref]
    assert sp.Matrix.hstack(*cat).rank()==len(cat)==row['dim']+1
    assert sp.Matrix.hstack(*ref).rank()==len(cat) and sp.Matrix.hstack(*ref,*cat).rank()==len(cat)
    for u in units:assert u.T*blocks[0]*u==blocks[0]
    r=units[0].rows
    swap=sp.eye(5);swap[:2*r,:2*r]=sp.zeros(2*r);swap[:r,r:2*r]=-sp.eye(r);swap[r:2*r,:r]=sp.eye(r)
    gen=[swap]+[sp.eye(5)+action(u) for u in units]
    orb=[hermite_normal_form(b)];index={tuple(orb[0]):0};trans=[]
    for l in orb:
        targets=[]
        for g in gen:
            assert g.det()==1
            v=hermite_normal_form(g*l)
            if tuple(v) not in index:index[tuple(v)]=len(orb);orb.append(v)
            targets.append(index[tuple(v)])
        trans.append(targets)
    for column in zip(*trans):assert set(column)==set(range(len(orb)))
    return dict(id=row['id'],dim=row['dim'],blocks=[v.tolist() for v in blocks],units=[v.tolist() for v in units],
                orbit=[v.tolist() for v in orb],transitions=trans)


def box_bounds(poly,n):
    mat=sp.Matrix([list(v) for v,rhs in poly])
    rhs=np.array([t for v,t in poly])
    aa=np.asarray(mat,float);result=[]
    if not linprog(np.zeros(n),A_ub=-aa,b_ub=-rhs,bounds=(None,None),method='highs').success:
        # Even an empty stable region must get coordinate bounds from a subset
        # of its necessary inequalities. Feasibility of the multipliers is enough.
        maximize=False
    else:maximize=True
    for i in range(n):
        ends=[]
        for sign in [1,-1]:
            target=sp.eye(n)[:,i]*sign
            sol=linprog(-rhs if maximize else np.zeros(len(rhs)),A_eq=aa.T,b_eq=np.asarray(target,float).ravel(),bounds=(0,None),method='highs')
            assert sol.success
            ids=np.flatnonzero(sol.x>1e-9).tolist()
            z=next(iter(sp.linsolve((mat[ids,:].T,target))))
            assert all(v.is_Rational and v>=0 for v in z)
            ans=sum(F(v)*F(float(rhs[j])) for v,j in zip(z,ids))
            ends.append(float((ans*128).__floor__())/128)
        result.append([ends[0],-ends[1]])
    return np.array(result).T


class Geometry:
    def __init__(self,row,i,section_floors=None):
        self.record=row;self.index=i;self.name=row['id']
        self.b=sp.Matrix(row['orbit'][i]);self.blocks=list(map(sp.Matrix,row['blocks']))
        self.units=list(map(sp.Matrix,row['units']))
        self.ranks=np.array([v.rows for v in self.blocks],dtype=int)
        self.r=self.ranks[0];self.n=len(self.ranks)-1;self.t=len(self.units)
        self.slopes=np.vstack([np.eye(self.n,dtype=int),-self.ranks[:-1]])
        assert self.ranks[-1]==1 and self.n+self.t==row.get('dim',4)
        self.det=int(self.b.det()**2*sp.diag(*self.blocks).det());self.scale=1/arb(self.det).root(5)
        self.bounds_poly=[]
        Ks=block_metrics(self.blocks)
        for prefix in range(3):
            for mask in product((0,1),repeat=len(Ks)-2):
                flags=tuple(j<prefix for j in range(2))+mask
                rank=int(np.dot(flags,self.ranks))
                if rank in (0,5):continue
                comp=sum((m for m,flag in zip(Ks,flags) if not flag),sp.zeros(5))
                base=saturated_basis(self.b.T*comp*self.b,rank)
                raw=base.T*self.b.T*sum(Ks,sp.zeros(5))*self.b*base
                lin=(self.ranks*np.array(flags,int))@self.slopes
                lower=STABLE**2 if section_floors is None else section_floors[rank]
                threshold=bounds((lower/(ball(raw.det())*self.scale**rank)).log())[0]
                self.bounds_poly.append((tuple(map(int,lin)),threshold))
        self.omega=self.r==2 and self.units[1].trace()==-1
        gap=F(2,3) if self.omega else F(1,2) if self.r==2 else F(3,4)
        limit=F(2,3) if self.omega else F(1,2)
        self.gap=bounds(A(gap).log())[0]
        self.bounds_poly.append((tuple(map(int,self.slopes[1]-self.slopes[0])),self.gap))
        box=box_bounds(self.bounds_poly,self.n)
        ext=bounds(A(limit))[1]
        self.box=np.hstack([box,np.array([[-ext]*self.t,[ext]*self.t])])
        self.pm=np.array([v for v,_ in self.bounds_poly],float)
        self.pb=np.array([y for _,y in self.bounds_poly])
        self.signs=[1,-1]
        self.linear=[self.slopes,np.array([self.slopes[i]+self.slopes[j] for i,j in combinations_with_replacement(range(self.n+1),2)])]

    def floating_metric(self,point,du):
        dims=tuple(self.ranks);r=int(dims[0])
        w=np.r_[point[:self.n],-self.ranks[:-1]@point[:self.n]]
        U=np.eye(5);x=sum(v*np.asarray(t,float) for v,t in zip(point[self.n:],self.units))
        if du:U[r:2*r,:r]=-x.T
        else:U[:r,r:2*r]=x
        b=U@np.asarray(self.b.inv().T if du else self.b,float)
        k=np.asarray(sp.diag(*[v.inv() if du else v for v in self.blocks]),float)
        h=(b.T@(k*np.repeat(np.exp((1-2*du)*w),dims)))@b
        return h*float((1/self.scale if du else self.scale).mid())

    def direct(self,point,du):
        w=[arb(x) for x in point[:self.n]];w.append(-sum((int(r)*y for r,y in zip(self.ranks,w)),arb(0)))
        U=arb_mat(np.eye(5,dtype=int).tolist())
        for x,u in zip(point[self.n:],self.units):
            T=action(u) if not du else -action(u).T
            U+=arb(x)*am(T)
        k=block_metrics([b.inv() if du else b for b in self.blocks])
        b=U*am(self.b.inv().T if du else self.b)
        d=sum((am(m)*((1-2*du)*z).exp() for m,z in zip(k,w)),arb_mat(5,5))
        return b.transpose()*d*b*(1/self.scale if du else self.scale)

    @lru_cache(None)
    def coefficients(self,du,p):
        # Direct evaluation on a unisolvent triangular grid. The total shear
        # degree is at most two for vectors and four for squared Plücker norms.
        degree=2*p;mon=[e for e in product(range(degree+1),repeat=self.t) if sum(e)<=degree]
        interp=sp.Matrix([[sp.prod(sp.Integer(x)**y for x,y in zip(v,e)) for e in mon] for v in mon]).inv()
        base=block_metrics([k.inv() if du else k for k in self.blocks])
        B=self.b.inv().T if du else self.b
        points=[]
        for v in mon:
            N=sp.eye(5)+sum(((action(g) if not du else -action(g).T)*x for x,g in zip(v,self.units)),sp.zeros(5))
            M=[(N*B).T*k*N*B for k in base]
            if p==2:
                singles=[wedge(u) for u in M]
                M=[singles[i] if i==j else wedge(M[i]+M[j])-singles[i]-singles[j] for i,j in combinations_with_replacement(range(len(M)),2)]
            points.append(M)
        N=5 if p==1 else 10
        packed=sp.Matrix([sum(([t for t in m] for m in mats),[]) for mats in points])
        exact=interp*packed
        den=sp.ilcm(1,*[t.q for t in exact])
        numer=np.array(exact*den,dtype=object).reshape(len(mon),-1,N,N)
        assert max(abs(t) for t in numer.ravel())<2**37
        coeff=np.asarray(numer,dtype=np.int64).transpose(1,0,2,3)
        return mon,coeff,(1/self.scale if du else self.scale)**p/int(den)


def A(v):
    return arb(v.numerator)/v.denominator


def catalogue(dim=4):
    entries=[factor(row) for row in missing(dim)]
    path=DATA/('four_factors.json' if dim==4 else 'five_factors.json')
    path.write_text(json.dumps(entries,default=int,separators=(',',':'))+'\n')
    return entries


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,choices=[4,5],default=4);a=p.parse_args()
    for i,r in enumerate(catalogue(a.dim)):
        boxes=[Geometry(r,j).box for j in range(len(r['orbit']))]
        print(i,r['id'],len(boxes),sum(np.all(b[1]>=b[0]) for b in boxes),flush=True)
