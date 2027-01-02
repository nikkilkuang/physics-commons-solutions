"""Pointwise comparisons from separately convex charge lengths on real block charts."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from itertools import product
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb

from ambient import bounds
from flat_support import DATA, REF, TABLE, outside_poly
from four_cover import Model, RADIUS, log_vertices
from lines import ball
from real_block_charts import RealChart,factor_file
from reduce_search import match_d

SMALL=2.**-800
OUT=DATA/'six_real_covers'


@lru_cache(4096)
def shear_vertices(lo,hi):
    vertices=np.array(list(product(*zip(lo,hi))))
    degrees=np.array(list(product(range(3),repeat=len(lo))))
    return np.prod(vertices[:,None,:]**degrees,axis=2)


def value_bounds(intercept,polys,errors,V,S):
    # Both true sector masses are nonnegative before their exponential factors.
    upper=(V@polys)@S.T+(V@errors.T).T[:,:,None]+SMALL
    return np.nextafter(intercept-np.max(upper,axis=(1,2)),-np.inf)


class CoverChart(RealChart):
    packet=Model.packet
    tangent=Model.tangent
    split=Model.split

    def __init__(self,row,j):
        super().__init__(row,j)
        self.table=np.load(TABLE,mmap_mode='r');self.marks=[];self.seen=set()

    def recognize(self,point):
        D=sp.eye(5)
        for i in range(4):D[i+1,i]=-1
        D[:,4]=sp.Matrix([0,0,0,1,1])
        for side in (0,1):
            rel=4.**.2*self.floating_metric(point,side);raw=np.rint(rel).astype(np.int64)
            if np.max(abs(rel-raw))>.48: continue
            key=(side,tuple(raw.flat))
            if key in self.seen:continue
            self.seen.add(key);G=sp.Matrix(raw)
            if G.det()!=4 or not G.is_positive_definite:continue
            tr,_=match_d(raw*4.**(-.2),False)
            if tr is None:continue
            U=sp.Matrix(tr);assert abs(U.det())==1 and U.T*G*U==D.T*D
            self.add_mark(side,raw,np.array(tr,int))

    def add_mark(self,side,raw,transform):
        G=sp.Matrix(raw);pack=[];err=[]
        for du in (0,1):
            _,mat,sc=self.coefficients(du,1)
            if side==du:
                c=G.inv();factor=arb(4).root(5)
            else:
                c=G;factor=1/arb(4).root(5)
            den=int(sp.ilcm(1,*[q.q for q in c]));num=np.array(c*den,np.int64)
            assert 25*int(abs(num).max())*int(abs(mat).max())<2**48
            co=(mat*num[None,None,:,:]).sum(axis=(2,3))
            # The trace of each sector against a positive definite center is nonnegative.
            h=bounds(sc*factor/den)[1]
            vals=co*h;pack.append(vals);err.append((abs(vals).sum(axis=1)*2.**-38+SMALL)*(1+2.**-43))
        pol=np.concatenate(pack);rad=np.concatenate(err)
        rec=dict(dual=side,raw=raw.tolist(),basis=transform.tolist())
        self.marks.append((pol,rad,rec))

    def check_bounds(self,support,lo,hi):
        V=log_vertices(self.log_weights,lo[:self.n],hi[:self.n]);S=shear_vertices(tuple(lo[self.n:]),tuple(hi[self.n:]))
        a=value_bounds(*support,V,S) if support is not None else np.array([-1.e50]*2)
        if np.all(a>REF):return ['value',*map(float,a)]
        for i,(t,e,rec) in enumerate(self.marks):
            v=V[:,:len(t[0:])];upper=(v@t)@S.T+(v@e)[:,None]+SMALL
            bound=float(np.nextafter(upper.max()-10.,np.inf))
            if bound<RADIUS**2:return ['D',i,bound]
        return None

    def geometry(self,lo,hi):
        k=outside_poly(self.pm,self.pb,lo[:self.n],hi[:self.n])
        if k>=0:return ['stable',int(k)]
        # The next projected primitive vector cannot be shorter than the first pivot.
        for t,(i,j) in enumerate(self.pairs):
            if j!=i+1:continue
            l=self.slopes[j]-self.slopes[i]
            z=float(l@np.where(l<0,lo[:self.n],hi[:self.n]));error=2.**-47*(abs(l)@np.maximum(abs(lo[:self.n]),abs(hi[:self.n])))+SMALL
            side=max(abs(hi[self.n+t]),abs(lo[self.n+t]))
            if (arb(z)+arb(error)).exp()+arb(side)**2 < 1:return ['pivot',t]
        return None


@lru_cache(4)
def chart(i,j,fast=False,dim=6,ordinary=False):
    from real_block_fast import FastCover
    from area_affine import FixedAffine
    model=FixedAffine if ordinary else (FastCover if fast else CoverChart)
    return model(json.loads(factor_file(dim).read_text())[i],j)


def work(task):
    i,j,prefix,depth,cap,output,fast,*extra=task
    dim=extra[0] if extra else 6;lean=extra[1] if len(extra)>1 else False
    ordinary=len(extra)>2 and extra[2]
    stationary=len(extra)>3 and extra[3]
    length=len(extra)>4 and extra[4]
    m=chart(i,j,fast,dim,ordinary);m.lean=lean;m.marks=[];m.seen=set();start=perf_counter()
    if stationary:
        assert ordinary
        from stationary_blocks import convert, prepare
        if length:
            from length_blocks import make
            m=make(m)
        else:
            m=convert(m);prepare(m)
        m.lean=lean
    lo0,hi0=m.box
    for bit in prefix:lo0,hi0=m.split(lo0,hi0)[int(bit)]
    leaves=[];counts=Counter();nodes=0;packs=0;ns=0
    def visit(path,lo,hi,packet=None,pwidth=100.,support=None,sdepth=-100):
        nonlocal nodes,packs,ns
        nodes+=1
        if nodes>cap:raise TimeoutError(path)
        def take(row):leaves.append([path,*row]);counts[row[0]]+=1
        cut=m.geometry(lo,hi)
        if cut:take(cut);return
        width=max((hi-lo)*m.width_weights);mid=(lo+hi)/2
        if width<1.5:
            cut=m.check_bounds(support,lo,hi)
            if cut:take(cut);return
            if lean and support is not None and len(path)-sdepth<4:
                retest=m.check_bounds(support,mid,mid) if len(path)-sdepth>=2 else ['reuse']
                if retest and len(path)<depth:
                    for b,(l,h) in enumerate(m.split(lo,hi)):visit(path+str(b),l,h,packet,pwidth,support,sdepth)
                    return
            if packet is None:
                packet=m.packet(mid,True);packs+=1;pwidth=width
            support=m.tangent(packet,mid);ns+=1;sdepth=len(path)
            cut=m.check_bounds(support,lo,hi)
            if cut:take(cut);return
            if width<.7*pwidth and width<.7:
                vals=m.check_bounds(support,mid,mid)
                if vals is None or vals[0]=='value' and np.min(np.array(vals[1:])-REF)<.002:
                    packet=m.packet(mid,True);packs+=1;pwidth=width
                    support=m.tangent(packet,mid);ns+=1;sdepth=len(path)
                    cut=m.check_bounds(support,lo,hi)
                    if cut:take(cut);return
            if width<(.76 if stationary else .3):
                size=len(m.marks);m.recognize(mid)
                if len(m.marks)>size:
                    cut=m.check_bounds(support,lo,hi)
                    if cut:take(cut);return
        if len(path)>=depth:take(['open']);return
        for b,(l,h) in enumerate(m.split(lo,hi)):visit(path+str(b),l,h,packet,pwidth,support,sdepth)
    stop=None
    if np.all(m.box[0]<=m.box[1]):
        try:visit(prefix,lo0,hi0)
        except TimeoutError as exc:stop=str(exc)
    result=dict(family=i,chart=j,id=m.name,prefix=prefix,fast=fast,lean=lean,ordinary=ordinary,stationary=stationary,length=length,box=m.box.tolist(),nodes=nodes,leaves=leaves,stats=dict(counts),cutoff=stop,
                centers=[v[2] for v in m.marks],packets=packs,tangents=ns,seconds=perf_counter()-start)
    if output and stop is None:
        dest=Path(output)/f'chart_{i:02d}_{j:02d}_{prefix or "root"}.json.gz';temp=dest.with_suffix('.part')
        with gzip.open(temp,'wt') as f:json.dump(result,f,separators=(',',':'))
        temp.replace(dest)
    return {k:v for k,v in result.items() if k not in ('leaves','box','centers')}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,default=6);p.add_argument('--families',nargs='*',type=int);p.add_argument('--charts',nargs='*',type=int)
    p.add_argument('--prefix',type=int,default=0);p.add_argument('--codes',nargs='*');p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--cap',type=int,default=100000000);p.add_argument('--depth',type=int,default=60);p.add_argument('--save',action='store_true');p.add_argument('--fast',action='store_true');p.add_argument('--lean',action='store_true');p.add_argument('--ordinary',action='store_true');p.add_argument('--stationary',action='store_true');p.add_argument('--length',action='store_true');a=p.parse_args()
    if a.length:assert a.ordinary and a.stationary
    data=json.loads(factor_file(a.dim).read_text());out=(OUT if a.dim==6 else DATA/f'real_covers_{a.dim}') if a.save else None
    if a.save and a.stationary:out=DATA/f'real_stationary_{a.dim}'
    if a.save and a.length:out=DATA/f'real_length_{a.dim}'
    if out:out.mkdir(exist_ok=True)
    tasks=[(i,j,path,a.depth,a.cap,out,a.fast,a.dim,a.lean,a.ordinary,a.stationary,a.length) for i in (a.families if a.families is not None else range(len(data)))
           for j in (a.charts if a.charts is not None else data[i]['representatives'])
           for path in (a.codes if a.codes is not None else [''.join(h) for h in product('01',repeat=a.prefix)])
           if not out or not (out/f'chart_{i:02d}_{j:02d}_{path or "root"}.json.gz').exists()]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(work,t) for t in tasks]):print(f.result(),flush=True)
