"""Independent clipped-polytope checks for the eight- and ten-dimensional loci."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from itertools import combinations,permutations,product
from math import gcd
import gzip
import json
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb,arb_mat,ctx,fmpq,fmpq_mat
from numba import njit

from ambient import bounds,wedge
from binary_support import am
from box_charges import enumerate_box
from check_higher_comparisons import tangent
from check_real_blocks import Audit,compare_constraints,halves,verify_family
from certify import PI,X2,X4,X5,CFP,XI2DER
from ewald import compound
from flat_support import DATA, REF
from four_charts import missing
from real_block_charts import RealChart,factor_file


SCALE=2**35
OUT=2**24
PAIRS=list(combinations(range(5),2))


def determinant_batch(M):
    n=M.shape[1]
    ans=np.zeros(len(M),np.int64)
    for w in permutations(range(n)):
        sg=(-1)**sum(w[i]>w[j] for i,j in combinations(range(n),2))
        ans+=sg*M[:,np.arange(n),w].prod(axis=1)
    return ans


@lru_cache(10)
def geometry(normals):
    A=np.array(normals,np.int64)
    idx=np.array(list(combinations(range(len(A)),4)),np.int64)
    mats=A[idx];d=determinant_batch(mats)
    good=d!=0;d=d[good];idx=idx[good];mats=mats[good]
    adj=np.empty_like(mats)
    for k,j in product(range(4),repeat=2):
        sub=np.delete(np.delete(mats,j,axis=1),k,axis=2)
        adj[:,k,j]=(-1)**(k+j)*np.sign(d)*determinant_batch(sub)
    den=abs(d)
    assert np.array_equal(mats@adj,den[:,None,None]*np.eye(4,dtype=np.int64))
    assert int(abs(adj).max())<=64 and int(abs(A).max())<=8 and int(den.max())<=64
    # An infeasible set of linear inequalities is detected by a positive
    # dependence of its rows. Every circuit is supported on at most five.
    deps=set()
    for ids,B,k in zip(idx,adj,den):
        co=-A@B
        for j in np.flatnonzero(np.all(co>=0,axis=1)):
            raw=np.zeros(len(A),np.int64);raw[ids]=co[j];raw[j]+=k
            div=gcd(*map(int,raw));raw//=div
            assert np.all(raw@A==0) and np.all(raw>=0) and np.any(raw)
            deps.add(tuple(raw))
    return A,idx,adj,den,np.array(sorted(deps),np.int64)


@njit(cache=True)
def tips(A,idx,B,den,b):
    out=[]
    for k in range(len(idx)):
        num=np.zeros(4,np.int64)
        for i in range(4):
            for j in range(4):num[i]+=B[k,i,j]*b[idx[k,j]]
        ok=True
        for r in range(len(b)):
            w=-den[k]*b[r]
            for i in range(4):w+=A[r,i]*num[i]
            if w<0:ok=False;break
        if ok:
            # Both orientations and exterior degrees are bounded below.
            out.append(num//(den[k]*(SCALE//OUT)))
    arr=np.empty((len(out),4),np.int64)
    for j in range(len(out)):arr[j]=out[j]
    return arr


@lru_cache(15000)
def expup(k):
    return bounds((arb(k)/OUT).exp())[1]


@lru_cache(7500)
def logmax(normals,b):
    A,idx,B,d,dep=geometry(normals)
    rhs=np.array(b,np.int64)
    if (dep@rhs).max()>0:return np.empty((0,30))
    arr=np.unique(tips(A,idx,B,d,rhs),axis=0)
    assert len(arr)>0
    first=np.vstack([np.eye(4,dtype=np.int64),-np.ones((1,4),np.int64)])
    both=np.vstack([first,np.array([first[i]+first[j] for i,j in PAIRS])])
    slopes=np.vstack([both,-both])
    # The lower vertex representatives err upward by less than one unit
    # in each coordinate. Only the positive log coefficients need allowance.
    a=arr@slopes.T+np.maximum(slopes,0).sum(axis=1)
    vals,ind=np.unique(a,return_inverse=True)
    return np.array([expup(int(i)) for i in vals])[ind].reshape(a.shape)


@lru_cache(5000)
def pivot_bound(h):
    z=(1-arb(h)**2).log()*SCALE
    return int(z.lower().floor().unique_fmpz())


def to_q(X):
    return fmpq_mat([[fmpq(int(v.p),int(v.q)) for v in row] for row in sp.Matrix(X).tolist()])


class Independent:
    def __init__(self,m,records):
        self.m=m
        self.dref=Audit(m,records)
        rows={tuple(map(int,a)):int(np.floor(b*SCALE)) for a,b in m.bounds_poly}
        # Keep the strongest lower bound for a repeated normal.
        for a,b in m.bounds_poly:
            t=tuple(map(int,a));rows[t]=max(rows[t],int(np.floor(b*SCALE)))
        ident=np.eye(4,dtype=np.int64)
        for a in np.vstack([ident,-ident]):rows.setdefault(tuple(a),-32*SCALE)
        self.normals=tuple(sorted(rows))
        self.fixed=np.array([rows[a] for a in self.normals],np.int64)
        ids={a:i for i,a in enumerate(self.normals)}
        self.box=[(ids[tuple(row)],ids[tuple(-row)]) for row in ident]
        self.ka=[(k,ids[tuple(m.slopes[j]-m.slopes[i])]) for k,(i,j) in enumerate(m.pairs) if j==i+1]
        self.factors=[to_q(m.b),to_q(m.b.inv().T)]
        self.cm=[]
        for X,du in self.dref.marks:
            A=to_q(X)
            self.cm.append([(A.inv() if d==du else A, m.scale**(1-2*d)*arb(4).root(5)**(1 if d==du else -1))
                            for d in (0,1)])

    def rhs(self,lo,hi):
        r=self.fixed.copy()
        for k,(p,m) in enumerate(self.box):
            r[p]=max(r[p],int(np.floor(SCALE*lo[k])))
            r[m]=max(r[m],int(np.floor(-SCALE*hi[k])))
        for t,k in self.ka:r[k]=max(r[k],pivot_bound(float(max(abs(lo[4+t]),abs(hi[4+t])))))
        assert int(abs(r).max())<=32*SCALE
        return tuple(map(int,r))

    def empty(self,lo,hi):
        r=self.rhs(lo,hi);dep=geometry(self.normals)[-1]
        return bool((dep@np.array(r,np.int64)).max()>0)

    @lru_cache(24000)
    def sectors(self,u):
        N=fmpq_mat(np.eye(5,dtype=int).tolist())
        for (i,j),h in zip(self.m.axes,u):
            a,b=float(h).as_integer_ratio();N[int(i),int(j)]=fmpq(a,b)
        return [N*self.factors[0],N.inv().transpose()*self.factors[1]]

    @lru_cache(30000)
    def center_sector(self,u,idx):
        out=[]
        for R,(C,s) in zip(self.sectors(u),self.cm[idx]):
            X=R*C*R.transpose()
            out.extend(bounds(arb(X[k,k])*s)[1] for k in range(5))
        return out

    def center(self,lo,hi,idx):
        V=logmax(self.normals,self.rhs(lo,hi))
        if len(V)==0:return 0.
        ix=[*range(5),*range(15,20)]
        sectors=np.array([self.center_sector(u,idx) for u in product(*zip(lo[4:],hi[4:]))])
        top=float(np.max(V[:,ix]@sectors.T))
        return bounds(arb(top)*(1+arb(2)**-42)-10)[1]

    @lru_cache(20000)
    def vector_sector(self,u,side,coords):
        C=self.sectors(u)[side]*fmpq_mat([[t] for t in coords])
        return [bounds(arb(C[k,0])**2*self.m.scale**(1-2*side))[1] for k in range(5)]

    def vector(self,lo,hi,side,coords):
        assert side in (0,1) and len(coords)==5 and any(coords) and all(type(t) is int for t in coords)
        V=logmax(self.normals,self.rhs(lo,hi))
        if not len(V):return 0.
        S=np.array([self.vector_sector(u,side,tuple(coords)) for u in product(*zip(lo[4:],hi[4:]))])
        idx=15*side
        return bounds(arb(float((V[:,idx:idx+5]@S.T).max()))*(1+arb(2)**-43))[1]

    def value(self,lo,hi):
        V=logmax(self.normals,self.rhs(lo,hi))
        if len(V)==0:return np.array([100.,100.])
        point=(lo+hi)/2
        base=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
        cc=[base,arb(5).zeta()*((-arb(1)/5-CFP)/X5+PI*base/15)]
        matrices=[]
        for du in (0,1):
            M=self.dref.gram(point[:4],point[4:],du)
            U,raw=enumerate_box(M,10,4.5)
            Z=float_gram(M)
            for p,(v,wt) in enumerate(raw,1):
                X=U if p==1 else compound(U)
                assert int(abs(v).max())*int(abs(X).max())*v.shape[1]<2**28
                y=v@X.T;G=Z if p==1 else compound(Z)
                q=((y@G)*y).sum(axis=1)
                ix=np.maximum(256 if p==1 else 128,np.rint(q*256)).astype(int)
                dim=y.shape[1];cost=[arb_mat(dim,dim) for _ in range(2)]
                for k in np.unique(ix):
                    sub=y[ix==k];weights=wt[ix==k];w=int(weights.sum())
                    assert w*int(abs(sub).max())**2 < 2**54
                    mat=am(sp.Matrix((sub.T*weights)@sub))
                    for o,(a,b) in enumerate(tangent(2*(p-1)+du,int(k))):
                        assert b<0
                        cc[o]+=a*w;cost[o]-=b*mat
                matrices.append(cost)
        maxsector=[]
        for u in product(*zip(lo[4:],hi[4:])):
            sectors=[[],[]]
            for du,R in enumerate(self.sectors(u)):
                B=arb_mat([[arb(v) for v in row] for row in R.tolist()])
                for p,Z in enumerate((B,exterior(B)),1):
                    s=self.m.scale**((1-2*du)*p)
                    for o,C in enumerate(matrices[2*du+p-1]):
                        vals=Z*C*Z.transpose()
                        sectors[o].extend(bounds(vals[i,i]*s)[1] for i in range(vals.nrows()))
            maxsector.append(sectors)
        maxsector=np.array(maxsector)
        assert min(maxsector.flat)>=0
        high=np.max(maxsector@V.T,axis=(0,2))
        return np.array([bounds(c-arb(float(h))*(1+arb(2)**-42))[0] for c,h in zip(cc,high)])


def float_gram(M):
    return np.array([[float(x.mid()) for x in row] for row in M.tolist()])


def exterior(B):
    return arb_mat([[B[i,k]*B[j,l]-B[i,l]*B[j,k] for k,l in PAIRS] for i,j in PAIRS])


def length_prefixes(m):
    # Rebuild the necessary right sides from the complementary minors,
    # independently of the saturation basis and of the producer's increments.
    coefficients=[]
    for widths in product(*(range(len(g)+1) for g in m.groups)):
        rows=[i for group,k in zip(m.groups,widths) for i in group[:k]]
        if not 0<len(rows)<5:continue
        j=[i for i in range(5) if i not in rows]
        g=gcd(*(abs(int(m.b[j,c].det())) for c in combinations(range(5),len(j))))
        ind=abs(int(m.b.det()))//g
        assert g*ind==abs(int(m.b.det()))
        rank=len(rows)
        b=arb(19)/16 if rank in (1,4) else arb(1083)/1024
        assert rank in (1,4) or b==3*(arb(19)/16)**2/4
        a=tuple(map(int,m.slopes[rows].sum(axis=0)))
        coeff=(b/(m.scale**rank*ind**2)).log()
        coefficients.append((a,bounds(coeff)[0]))
    assert [a for a,b in coefficients]==[a for a,b in m.bounds_poly[:len(coefficients)]]
    m.bounds_poly=coefficients+m.bounds_poly[len(coefficients):]


def check(task):
    dim,f,samples=task;ctx.prec=150
    with gzip.open(f,'rt') as src:z=json.load(src)
    i,j=z['family'],z['chart'];prefix=z['prefix']
    m=RealChart(json.loads(factor_file(dim).read_text())[i],j)
    assert np.all(m.ranks==1) and z['stationary'] and z['ordinary'] and z['id']==m.name
    assert z['cutoff'] is None and np.array_equal(m.box,z['box'])
    co=compare_constraints(m)
    length=bool(z.get('length',False))
    if length:length_prefixes(m)
    audit=Independent(m,z['centers'])
    leaves={k:r for k,*r in z['leaves']};assert len(leaves)==len(z['leaves'])
    candidates=sorted((min(np.array(row[1:])-REF),k) for k,row in leaves.items() if row[0]=='value')
    picked={k for _,k in candidates[:samples]}
    if candidates:picked.add(candidates[len(candidates)*61//100][1])
    nn=0;counts=Counter();dmax=0.;extra=[];mins=np.full(2,np.inf)
    def visit(path,lo,hi):
        nonlocal nn,dmax,mins
        nn+=1
        if path not in leaves:
            assert len(path)<(76 if z.get('repair') else 61)
            for b,(l,h) in enumerate(halves(m,lo,hi)):visit(path+str(b),l,h)
            return
        row=leaves[path];tag=row[0];counts[tag]+=1
        if tag=='stable':
            a,b=m.bounds_poly[row[1]]
            v=sum((int(k)*arb(h if k>=0 else l) for k,l,h in zip(a,lo,hi)),arb(0))
            assert v<=arb(b)
        elif tag=='pivot':
            u=m.pairs[row[1]];alpha=m.slopes[u[1]]-m.slopes[u[0]]
            v=sum((int(k)*arb(h if k>=0 else l) for k,l,h in zip(alpha,lo,hi)),arb(0))
            assert v.exp()+max(arb(hi[4+row[1]])**2,arb(lo[4+row[1]])**2)<1
        elif tag=='clipped':
            assert audit.empty(lo,hi),(i,j,path)
        elif tag=='short':
            assert length and audit.vector(lo,hi,row[1],row[2])<19/16,(i,j,path)
        elif tag in ('stationary_D','D'):
            if tag=='D':assert z.get('repair') and row[2]<(51/256)**2
            top=audit.center(lo,hi,row[1]);assert top<.76 and row[2]<.76,(i,j,path,top)
            dmax=max(dmax,top)
        else:
            assert tag=='value' and np.all(np.array(row[1:])>REF)
            mins=np.minimum(mins,row[1:])
            if path in picked:extra.append((path,lo.copy(),hi.copy()))
    box=m.box
    if np.all(box[0]<=box[1]):
        for bit in prefix:box=halves(m,*box)[int(bit)]
        visit(prefix,*box)
    assert nn==z['nodes'] and counts==Counter(z['stats']) and sum(counts.values())==len(leaves)
    replay=[]
    for k,lo,hi in extra:
        todo=[(lo,hi,0)];parts=0;low=np.full(2,np.inf)
        while todo:
            l,h,dep=todo.pop();v=audit.value(l,h)
            if np.all(v>REF):parts+=1;low=np.minimum(low,v)
            else:
                assert dep<12,(i,j,k,dep,v)
                todo.extend((x,y,dep+1) for x,y in halves(m,l,h))
        replay.append(dict(path=k,parts=parts,lower=low.tolist()))
    return dict(family=i,chart=j,prefix=prefix,length=length,nodes=nn,counts=dict(counts),centers=len(z['centers']),
                coordinate_bounds=co,minimum_recorded=mins.tolist() if candidates else [],
                maximum_D_shape=dmax,alternate=replay)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,required=True)
    p.add_argument('--samples',type=int,default=1);p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--repaired',action='store_true');p.add_argument('--short',action='store_true');p.add_argument('--pattern',default='*.json.gz');p.add_argument('--limit',type=int);a=p.parse_args()
    mode='repaired' if a.repaired else ('length' if a.short else 'stationary')
    path=DATA/f'real_{mode}_{a.dim}';out=DATA/f'{mode}_check_{a.dim}';out.mkdir(exist_ok=True)
    for row,cat in zip(json.loads(factor_file(a.dim).read_text()),missing(a.dim),strict=True):
        verify_family(row,cat)
    fs=[f for f in sorted(path.glob(a.pattern)) if not (out/f.name[:-3]).exists()]
    if a.limit is not None:fs=fs[:a.limit]
    with ProcessPoolExecutor(a.jobs) as pool:
        ff={pool.submit(check,(a.dim,f,a.samples)):f for f in fs}
        for t in as_completed(ff):
            z=t.result();dest=out/ff[t].name[:-3];tmp=dest.with_suffix('.part')
            tmp.write_text(json.dumps(z,separators=(',',':'))+'\n');tmp.replace(dest)
            print(dest.name,z['nodes'],z['maximum_D_shape'],len(z['alternate']),flush=True)
