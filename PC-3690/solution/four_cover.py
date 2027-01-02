"""Pointwise lower comparisons on the eight remaining rank-five four-dimensional charts."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import gzip
import json
from math import comb, gcd
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb

from ambient import bounds
from box_charges import enumerate_box
from ewald import compound,charges,PAIRS
from flat_support import CONST, DATA, DEN, MAXQ, REF, TABLE, outside_poly
from four_charts import Geometry, action, am
from lines import ball
from reduce_search import match_d

OUT=DATA/'four_covers'
RADIUS=51/256
U=np.inf
TINY=2.**-800


@lru_cache(150000)
def exp_hi(x):
    return bounds(arb(x).exp())[1]


def log_vertices(slopes,lo,hi):
    w=np.array(list(product(*zip(lo,hi))))
    # Every dyadic linear form is enclosed above independently of cancellation.
    mid=w@slopes.T
    err=(abs(w)@abs(slopes).T)*2.**-48+TINY
    v=np.nextafter(mid+err,U)
    return np.array([[exp_hi(float(z)) for z in row] for row in v])


@lru_cache(6000)
def scalar_bernstein(a,b):
    l,h=F(a),F(b)
    # All entries have absolute value at most one. Controls of x^k are
    # elementary symmetric means in the degree-elevated multiset of endpoints.
    assert -1<=l<=h<=1
    return np.array([[float(sum(comb(k,j)*F(comb(i,j),comb(4,j))*(h-l)**j*l**(k-j)
                         for j in range(min(i,k)+1))) for k in range(5)] for i in range(5)])


@lru_cache(2300)
def bernstein(lo,hi):
    parts=[scalar_bernstein(a,b) for a,b in zip(lo,hi)]
    mon=tuple(e for e in product(range(5),repeat=len(lo)) if sum(e)<=4)
    if len(lo)==1:return parts[0],mon
    return np.array([np.outer(parts[0][:,j],parts[1][:,k]).ravel() for j,k in mon]).T,mon


class Model(Geometry):
    def __init__(self,row,j,section_floors=None):
        super().__init__(row,j,section_floors)
        self.table=np.load(TABLE,mmap_mode='r')
        self.all_monomials=tuple(e for e in product(range(5),repeat=self.t) if sum(e)<=4)
        self.log_weights=np.vstack([q*(1-2*du) for q in self.linear for du in (0,1)])
        self.width_weights=np.r_[np.sqrt(self.ranks[:-1]+self.ranks[:-1]**2),np.full(self.t,np.sqrt(2*self.r))]
        self.marks=[];self.seen=set()

    def packet(self,point,fast=False,area_cut=4.3,vector_cut=9.,lower_pair=None):
        slots=[None]*4
        for du in range(2):
            if fast:
                # Only a finite subset is required. Sign, deduplication,
                # decomposability and multiplicity are all checked in Z.
                vec,pl,_=charges(self.floating_metric(point,du),area_cut,vector_cut)
                lists=[]
                for rank,Z in [(1,vec),(2,pl)]:
                    assert len(Z) and int(abs(Z).max())<2**22
                    first=np.argmax(Z!=0,axis=1)
                    Z=np.unique(Z*np.sign(Z[np.arange(len(Z)),first])[:,None],axis=0)
                    assert np.all(np.any(Z!=0,axis=1))
                    if rank==1:weights=np.ones(len(Z),dtype=int)
                    else:
                        from itertools import combinations
                        idx={tuple(t):i for i,t in enumerate(PAIRS)}
                        for a,b,c,d in combinations(range(5),4):
                            assert np.all(Z[:,idx[a,b]]*Z[:,idx[c,d]]-Z[:,idx[a,c]]*Z[:,idx[b,d]]+Z[:,idx[a,d]]*Z[:,idx[b,c]]==0)
                        g=np.gcd.reduce(abs(Z),axis=1)
                        assert g.max()<2048
                        mult=[0]+[sum(i for i in range(1,int(k)+1) if k%i==0) for k in range(1,int(g.max())+1)]
                        weights=np.array(mult)[g]
                    lists.append((Z,weights))
            else:
                lower=self.direct(point,du) if lower_pair is None else lower_pair[du]
                u,data=enumerate_box(lower,vector_cut,area_cut)
                lists=[]
                for rank,(vec,mult) in enumerate(data,1):
                    trans=u if rank==1 else compound(np.asarray(u,dtype=object))
                    co=np.asarray(vec,dtype=object)@np.asarray(trans,dtype=object).T
                    assert int(max(abs(z) for z in co.ravel()))<2**30
                    lists.append((np.asarray(co,dtype=np.int64),mult))
            for p,(co,mult) in enumerate(lists,1):
                L=co.shape[1]
                mon,A,scale=self.coefficients(du,p)
                assert L*L*int(abs(co).max())**2*int(abs(A).max())<2**51
                si,mi=np.nonzero(np.any(A!=0,axis=(2,3)))
                nums=np.stack([((co@A[i,j])*co).sum(axis=1) for i,j in zip(si,mi)],axis=1)
                labels,ids=np.unique(nums,axis=0,return_inverse=True)
                assert sum(map(int,mult))<2**45
                weights=np.zeros(len(labels),np.int64);np.add.at(weights,ids,mult)
                subst=np.array([self.all_monomials.index(mon[k]) for k in mi])
                slots[2*(p-1)+du]=(labels.astype(float),weights,si,subst,scale,A.shape[0])
        return slots

    def tangent(self,packet,at):
        intercept=CONST.copy();blocks=[];errors=[]
        powers=np.array([np.prod(at[self.n:]**m) for m in self.all_monomials])
        for s,(lab,w,si,mi,scale,ng) in enumerate(packet):
            p=s//2;du=s%2
            ex=np.exp((1-2*du)*(self.linear[p]@at[:self.n]))
            values=lab@(powers[mi]*ex[si])*float(scale.mid())
            indices=np.clip(np.rint(values*DEN),DEN if not p else DEN//2,MAXQ*DEN+1).astype(int)
            ok=indices<=MAXQ*DEN
            C=self.table[s,np.minimum(indices,MAXQ*DEN),:,0]*w[:,None]
            C[~ok]=0.
            eta=(len(lab)+4)*2.**-49
            assert eta<1.e-6
            intercept=np.nextafter(intercept+np.nextafter(C.sum(axis=0)*(1-eta),-U),-U)
            slopes=np.nextafter(np.nextafter(self.table[s,np.minimum(indices,MAXQ*DEN),:,1]*w[:,None],U)*bounds(scale)[1],U)
            slopes[~ok]=0.
            co=slopes.T@lab
            err=(slopes.T@abs(lab))*eta+TINY
            tensor=np.zeros((2,ng,len(powers)));tensor[:,si,mi]=co
            error=np.zeros_like(tensor);error[:,si,mi]=err
            blocks.append(tensor);errors.append((error.sum(axis=2)+2.**-40*abs(tensor).sum(axis=2))*(1+2.**-41)+TINY)
        P=np.concatenate(blocks,axis=1)
        return intercept,P,np.concatenate(errors,axis=1)

    def lower(self,support,lo,hi):
        const,pol,err=support
        verts=log_vertices(self.log_weights,lo[:self.n],hi[:self.n])
        B,mon=bernstein(tuple(lo[self.n:]),tuple(hi[self.n:]))
        assert mon==self.all_monomials
        return np.nextafter(const-np.max((verts@pol)@B.T+(verts@err.T).T[:,:,None]+TINY,axis=(1,2)),-U)

    def recognize(self,point,fast=False):
        for dual in (0,1):
            if fast:rel=4.**.2*self.floating_metric(point,dual)
            else:
                h=self.direct(point,dual)
                rel=4.**.2*np.array([[float(h[i,j].mid()) for j in range(5)] for i in range(5)])
            raw=np.rint(rel).astype(np.int64)
            if np.max(abs(rel-raw))>.34:continue
            key=dual,tuple(raw.ravel())
            if key in self.seen:continue
            self.seen.add(key);G=sp.Matrix(raw)
            if G.det()!=4 or not G.is_positive_definite:continue
            tr,_=match_d(np.asarray(raw,float)*4.**(-.2),False)
            if tr is None:continue
            D=sp.eye(5)
            for i in range(4):D[i+1,i]=-1
            D[:,4]=sp.Matrix([0,0,0,1,1]);T=sp.Matrix(tr)
            assert abs(T.det())==1 and T.T*G*T==D.T*D
            geom=G.inv() if dual else G
            W=self.b.inv().T*geom*self.b.inv()
            a=W[0,0]/self.blocks[0][0,0];r=self.r;K=self.blocks[0]
            X=K.inv()*W[:r,r:2*r]/a
            mat=sp.Matrix.hstack(*(u.reshape(r*r,1) for u in self.units))
            sol=list(sp.linsolve((mat,X.reshape(r*r,1))))
            if not sol:continue
            x=list(sol[0]);b=(W[r:2*r,r:2*r]-a*X.T*K*X)[0,0]/K[0,0]
            coeff=[a,b];j=2*r
            for V in self.blocks[2:]:
                coeff.append(W[j,j]/V[0,0]);j+=V.rows
            if any(v<=0 for v in coeff):continue
            N=sp.eye(5)+sum((u*action(v) for u,v in zip(x,self.units)),sp.zeros(5))
            if N.T*sp.diag(*[u*k for u,k in zip(coeff,self.blocks)])*N!=W:continue
            fac=1/ball(geom.det()).root(5)/self.scale
            logs=[list(map(float,bounds((ball(c)*fac).log()))) for c in coeff]
            self.marks.append(dict(dual=dual,raw=raw.tolist(),basis=np.asarray(tr,dtype=np.int64).tolist(),shear=list(map(str,x)),coeff=list(map(str,coeff)),logs=logs))

    def distance(self,lo,hi):
        if not self.marks:return -1,1.e100
        lows=list(lo[:self.n]);highs=list(hi[:self.n])
        last=-sum((int(r)*arb(a).union(arb(b)) for a,b,r in zip(lows,highs,self.ranks)),arb(0))
        a,b=bounds(last);ranges=list(zip(lows+[a],highs+[b]))
        best=(-1,1.e100)
        for i,m in enumerate(self.marks):
            logs=[arb(a).union(arb(b)) for a,b in m['logs']]
            dif=[abs(arb(a).union(arb(b))-w).upper() for (a,b),w in zip(ranges,logs)]
            radial=sum((int(r)*d*d for r,d in zip(self.ranks,dif)),arb(0)).sqrt()
            if radial>=RADIUS:continue
            shift=[ball(sp.Rational(s)) for s in m['shear']]
            sq=arb(0)
            for z in product(*zip(lo[self.n:],hi[self.n:])):
                v=[arb(x)-s for x,s in zip(z,shift)]
                val=sum(t*t for t in v)-(v[0]*v[1] if self.omega else arb(0))
                sq=max(sq,val.upper())
            radius=bounds(radial+(2*int(self.r)*sq).sqrt()*((logs[0]-logs[1])/2).exp())[1]
            if radius<best[1]:best=(i,radius)
        return best

    def outside(self,lo,hi):
        i=outside_poly(self.pm,self.pb,lo[:self.n],hi[:self.n])
        if i>=0:return ['stable',int(i)]
        if self.omega:
            for j,(a,b) in enumerate(((2,-1),(-1,2),(1,1))):
                v=a*arb(lo[-2]).union(arb(hi[-2]))+b*arb(lo[-1]).union(arb(hi[-1]))
                if v>1 or v< -1:return ['hexagon',j]
        return None

    def split(self,lo,hi):
        j=int(np.argmax((hi-lo)*self.width_weights));mid=(lo[j]+hi[j])/2
        a=hi.copy();a[j]=mid;b=lo.copy();b[j]=mid
        return (lo,a),(b,hi)


@lru_cache(3)
def get(i,j,dim=4):
    file='four_factors.json' if dim==4 else 'five_factors.json'
    return Model(json.loads((DATA/file).read_text())[i],j)


def cover(task):
    i,j,prefix,limit,out,*option=task
    fast,dimension=option or (False,4)
    m=get(i,j,dimension);m.marks=[];m.seen=set();at=perf_counter()
    leaves=[];nodes=0;packets=0;tangents=0
    def visit(code,lo,hi,packet=None,pwidth=1.e100,support=None):
        nonlocal nodes,packets,tangents
        nodes+=1
        cut=m.outside(lo,hi)
        if cut:leaves.append([code,*cut]);return
        mid=(lo+hi)/2;width=np.max((hi-lo)*m.width_weights)
        if width<.30:
            if not fast and width<.15 and nodes%3==0:m.recognize(mid)
            k,d=m.distance(lo,hi)
            if d<RADIUS:leaves.append([code,'D',k,d]);return
        if width<1.5:
            lower=m.lower(support,lo,hi) if support is not None else np.full(2,-1.e50)
            if not np.all(lower>REF):
                if packet is None or not fast and (width<.3 and pwidth>.55 or width<.10 and pwidth>.24):
                    packet=m.packet(mid,fast);pwidth=width;packets+=1
                support=m.tangent(packet,mid);tangents+=1
                lower=m.lower(support,lo,hi)
                if fast and not np.all(lower>REF) and width<.65 and width<pwidth*.6:
                    if np.any(m.lower(support,mid,mid)<REF+.001):
                        packet=m.packet(mid,True);pwidth=width;packets+=1
                        support=m.tangent(packet,mid);tangents+=1
                        lower=m.lower(support,lo,hi)
            if np.all(lower>REF):leaves.append([code,'value',*lower]);return
            if fast and width<.2:
                m.recognize(mid,True)
                k,d=m.distance(lo,hi)
                if d<RADIUS:leaves.append([code,'D',k,d]);return
        if len(code)>=limit:leaves.append([code,'open']);return
        for z,(a,b) in enumerate(m.split(lo,hi)):
            visit(code+str(z),a,b,packet,pwidth,support)
    lo,hi=m.box
    for bit in prefix:lo,hi=m.split(lo,hi)[int(bit)]
    if np.all(m.box[0]<=m.box[1]):visit(prefix,lo,hi)
    dest=Path(out)/f'chart_{i:02d}_{j:02d}_{prefix or "root"}.json.gz'
    data=dict(id=m.name,index=j,prefix=prefix,fast=fast,dim=dimension,box=m.box.tolist(),centers=m.marks,leaves=leaves,nodes=nodes,packets=packets,tangents=tangents,depth=limit,seconds=perf_counter()-at)
    tmp=dest.with_suffix('.part')
    with gzip.open(tmp,'wt') as f:json.dump(data,f,separators=(',',':'))
    tmp.replace(dest)
    return i,j,prefix,nodes,dict(Counter(v[1] for v in leaves)),round(data['seconds'],3)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('families',type=int,nargs='*');p.add_argument('--charts',type=int,nargs='*')
    p.add_argument('--jobs',type=int,default=3);p.add_argument('--prefix',type=int,default=0);p.add_argument('--depth',type=int,default=50)
    p.add_argument('--codes',nargs='*');p.add_argument('--fast',action='store_true');p.add_argument('--representatives',action='store_true');p.add_argument('--dim',type=int,choices=[4,5],default=4);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.out is None:a.out=OUT if a.dim==4 else DATA/'five_covers'
    factors=json.loads((DATA/('four_factors.json' if a.dim==4 else 'five_factors.json')).read_text());a.out.mkdir(exist_ok=True)
    reps=None if not a.representatives else [{z['representative'] for z in row} for row in json.loads((DATA/('four_isometries.json' if a.dim==4 else 'five_isometries.json')).read_text())]
    tasks=[(i,j,c,a.depth,a.out,a.fast,a.dim) for i in (a.families or range(len(factors))) for j in (a.charts or range(len(factors[i]['orbit'])))
           for c in (a.codes or [''.join(z) for z in product('01',repeat=a.prefix)]) if (reps is None or j in reps[i]) and not (a.out/f'chart_{i:02d}_{j:02d}_{c or "root"}.json.gz').exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        for fut in as_completed([pool.submit(cover,t) for t in tasks]):print(fut.result(),flush=True)
