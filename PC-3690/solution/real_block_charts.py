"""Integral reduced charts for the nonsplit six-dimensional fixed-form loci."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json

import numpy as np
import sympy as sp
from flint import arb
from sympy.matrices.normalforms import hermite_normal_form

from ambient import bounds
from catalogue import TABLE as CARAT, lines, matrix
from ewald import compound
from flat_support import DATA, STABLE, saturated_basis
from four_charts import block_metrics, box_bounds, missing
from lines import ball


def layout(name):
    if name == '1,1;1,1;1':
        return [sp.eye(1) for _ in range(5)], [(0,1),(2,3),(4,)]
    if name in ('1,1,1;1;1','1,1,1;1,1','1,1,1,1;1','1,1,1,1,1'):
        start=0;groups=[]
        for g in name.split(';'):
            width=len(g.split(','));groups.append(tuple(range(start,start+width)));start+=width
        return [sp.eye(1) for _ in range(5)],groups
    if name.startswith('2-'):
        K = sp.Matrix([[2,-1],[-1,2]]) if name.startswith('2-2') else sp.eye(2)
        return [K,sp.eye(1),sp.eye(1),sp.eye(1)], [(0,), (1,2,3)]
    raise ValueError(name)


def centering(row):
    text = lines(CARAT/'dim5'/row['family'])
    centers = [sp.eye(5)]+[matrix(text) for _ in range(int(text.pop(0)[1:]))]
    return centers[row['zclass']-1]


def cells(blocks, groups):
    starts = list(map(int,np.cumsum([0]+[b.rows for b in blocks])))
    pairs = [(i,j) for g in groups for i,j in combinations(g,2)]
    assert all(blocks[i].shape==blocks[j].shape==(1,1) for i,j in pairs)
    axes = [(starts[i],starts[j]) for i,j in pairs]
    return pairs,axes


def find_family(row):
    blocks,groups = layout(row['family']); b = centering(row)
    poles=block_metrics(blocks); pairs,axes=cells(blocks,groups)
    cross=[]
    for i,j in axes:
        v=sp.zeros(5);v[i,j]=v[j,i]=1;cross.append(v)
    span=sp.Matrix.hstack(*[(b.T*x*b).reshape(25,1) for x in poles+cross])
    original=sp.Matrix.hstack(*[sp.Matrix(x).reshape(25,1) for x in row['forms']])
    assert span.rank()==original.rank()==span.row_join(original).rank()==row['dim']+1
    generators=[]
    for i,j in axes:
        shift=sp.eye(5);shift[i,j]=1
        swap=sp.eye(5);swap[i,i]=swap[j,j]=0;swap[i,j]=-1;swap[j,i]=1
        generators.extend([shift,swap])
    # Real coordinate sign changes permit nonnegative nearest-neighbor shears.
    for i in {u for ij in axes for u in ij}:
        sg=sp.eye(5);sg[i,i]=-1;generators.append(sg)
    orb=[hermite_normal_form(b)]; ids={tuple(orb[0]):0}; transitions=[]
    for v in orb:
        targets=[]
        for g in generators:
            dest=hermite_normal_form(g*v)
            if tuple(dest) not in ids:
                ids[tuple(dest)]=len(orb);orb.append(dest)
            targets.append(ids[tuple(dest)])
        transitions.append(targets)
    assert all(set(col)==set(range(len(orb))) for col in zip(*transitions))
    # These physical maps preserve the reduced domain, including the shear signs.
    offsets=np.cumsum([0]+[k.rows for k in blocks]); actions=[]
    for signs in product((-1,1),repeat=len(groups)):
        g=sp.eye(5)
        for sg,gp in zip(signs,groups):
            for j in gp:
                for k in range(offsets[j],offsets[j+1]):g[k,k]=sg
        actions.append(g)
    physical=[[i for b in g for i in range(offsets[b],offsets[b+1])] for g in groups]
    perms=[]
    for perm in permutations(range(len(groups))):
        if all([blocks[k] for k in groups[i]]==[blocks[k] for k in groups[perm[i]]] for i in range(len(groups))):
            order=[j for i in perm for j in physical[i]];perms.append(sp.eye(5)[order,:])
    actions=[P*g for g in actions for P in perms]
    if blocks[0].rows==2:
        fixed=[];K=blocks[0]
        for x in product((-1,0,1),repeat=4):
            t=sp.Matrix(2,2,x)
            if abs(t.det())==1 and t.T*K*t==K:
                a=sp.eye(5);a[:2,:2]=t;fixed.append(a)
        actions=[g*k for g in actions for k in fixed]
    representatives=[];maps=[]
    for j,bj in enumerate(orb):
        match=None
        for i in representatives:
            for g in actions:
                U=(g*orb[i]).inv()*bj
                if all(z.is_Integer for z in U):
                    assert abs(U.det())==1
                    match=dict(rep=i,physical=g.tolist(),integral=U.tolist());break
            if match:break
        if match is None:
            representatives.append(j);match=dict(rep=j,physical=sp.eye(5).tolist(),integral=sp.eye(5).tolist())
        maps.append(match)
    return dict(id=row['id'],dimension=row['dim'],family=row['family'],blocks=[x.tolist() for x in blocks],groups=groups,axes=axes,
                orbit=[x.tolist() for x in orb],generators=[g.tolist() for g in generators],transitions=transitions,maps=maps,representatives=representatives)


class RealChart:
    def __init__(self,row,j):
        self.record=row;self.index=j;self.name=row['id'];self.b=sp.Matrix(row['orbit'][j])
        self.blocks=list(map(sp.Matrix,row['blocks']));self.groups=row['groups'];self.pairs,self.axes=cells(self.blocks,self.groups)
        self.ranks=np.array([v.rows for v in self.blocks],int);self.n=len(self.blocks)-1;self.t=len(self.axes)
        assert self.ranks[-1]==1 and self.n+self.t==row.get('dimension',6)
        self.slopes=np.vstack([np.eye(self.n,dtype=int),-self.ranks[:-1]])
        self.det=int(self.b.det()**2*sp.diag(*self.blocks).det()); self.scale=1/arb(self.det).root(5)
        self.lin2=list(combinations_with_replacement(range(len(self.ranks)),2))
        self.linear=[self.slopes,np.array([self.slopes[i]+self.slopes[j] for i,j in self.lin2])]
        self.log_weights=np.vstack([w*(1-2*du) for w in self.linear for du in (0,1)])
        self.all_monomials=tuple(product(range(3),repeat=self.t))
        self.poles=block_metrics(self.blocks);self.bounds_poly=[]
        for prefs in product(*(range(len(g)+1) for g in self.groups)):
            active={k for g,p in zip(self.groups,prefs) for k in g[:p]}
            rank=sum(int(self.ranks[k]) for k in active)
            if rank in (0,5):continue
            other=sum((m for k,m in enumerate(self.poles) if k not in active),sp.zeros(5))
            basis=saturated_basis(self.b.T*other*self.b,rank)
            det=(basis.T*self.b.T*sum(self.poles,sp.zeros(5))*self.b*basis).det()
            lam=sum((self.ranks[k]*self.slopes[k] for k in active),np.zeros(self.n,dtype=int))
            rhs=bounds((STABLE**2/(self.scale**rank*ball(det))).log())[0]
            self.bounds_poly.append((tuple(map(int,lam)),rhs))
        for g in self.groups:
            for i,k in zip(g,g[1:]):
                self.bounds_poly.append((tuple(map(int,self.slopes[k]-self.slopes[i])),bounds((arb(3)/4).log())[0]))
        self.pm=np.array([a for a,_ in self.bounds_poly],float); self.pb=np.array([r for _,r in self.bounds_poly])
        base=box_bounds(self.bounds_poly,self.n); self.box=np.column_stack([base,np.array([[0. if j==i+1 else -.5,.5] for i,j in self.pairs]).T])
        self.width_weights=np.r_[np.sqrt(self.ranks[:-1]+self.ranks[:-1]**2),np.full(self.t,np.sqrt(2))]
        self.factors=[np.asarray(self.b,float),np.asarray(self.b.inv().T,float)]
        self.metric_blocks=[np.asarray(sp.diag(*self.blocks),float),np.asarray(sp.diag(*[k.inv() for k in self.blocks]),float)]
        self.starts=np.repeat(np.arange(len(self.blocks)),self.ranks)

    def unipotent(self,x):
        n=sp.eye(5)
        for z,(i,j) in zip(x,self.axes): n[i,j]=z
        return n

    def floating_metric(self,point,du):
        w=np.r_[point[:self.n],-self.ranks[:-1]@point[:self.n]];n=np.eye(5)
        for x,(i,j) in zip(point[self.n:],self.axes):n[i,j]=x
        t=(np.linalg.inv(n).T if du else n)@self.factors[du]
        return (t.T@(self.metric_blocks[du]*np.exp((1-2*du)*w[self.starts])))@t*float((1/self.scale if du else self.scale).mid())

    @lru_cache(None)
    def coefficients(self,du,p):
        V=self.b.inv().T if du else self.b
        K=block_metrics([b.inv() if du else b for b in self.blocks])
        dv=sp.ilcm(1,*[z.q for z in V]);dk=sp.ilcm(1,*[z.q for k in K for z in k]);tables=[]
        for point in product((-1,0,1),repeat=self.t):
            n=self.unipotent(point);t=(n.inv().T if du else n)*V*dv
            raw=[(t.T*k*t)*dk for k in K]
            if p==2:
                from binary_support import wedge
                sums=[wedge(x) for x in raw]
                raw=[sums[i] if i==j else wedge(raw[i]+raw[j])-sums[i]-sums[j] for i,j in self.lin2]
            tables.append(np.array([list(m) for m in raw],dtype=object))
        trans=np.array([[0,2,0],[-1,0,1],[1,-2,1]],dtype=object)
        interp=trans
        for i in range(1,self.t):interp=np.kron(interp,trans)
        N=5 if p==1 else 10; arr=(interp@np.array(tables,dtype=object).reshape(len(tables),-1)).reshape(len(tables),-1,N,N)
        assert all(q.is_Integer for q in arr.ravel()) and max(abs(v) for v in arr.ravel())<2**40
        den=int((dk*dv**2)**p*2**self.t)
        return self.all_monomials,np.array(arr,dtype=np.int64).transpose(1,0,2,3),(1/self.scale if du else self.scale)**p/den


def factor_file(dim):return DATA/('six_real_factors.json' if dim==6 else f'real_factors_{dim}.json')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--dim',type=int,default=6);args=parser.parse_args()
    rows=[find_family(x) for x in missing(args.dim)]
    factor_file(args.dim).write_text(json.dumps(rows,default=int,separators=(',',':'))+'\n')
    for i,row in enumerate(rows):
        print(i,row['id'],len(row['orbit']),row['representatives'],flush=True)
