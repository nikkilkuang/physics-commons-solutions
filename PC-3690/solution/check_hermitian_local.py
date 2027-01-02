"""Check the four-dimensional local-minimum domains, both closed trees, and their incidence."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
from types import SimpleNamespace

from flint import arb, ctx
import numpy as np
import sympy as sp

from check_four import (check_centers, coord_bounds, exact_charts, split, true_dist)
from critical_three_cover import read
from flat_support import DATA, saturated_basis
from four_charts import action, block_metrics, missing
from four_flat_replay import tree
from hermitian_local_cover import OUT, charts, name
from hermitian_local_jets import iv
from hermitian_local_space import model
from hermitian_packets import sparse_packet
from lines import ball


def saved(path):
    return json.loads(path.read_text())


def save(path, z):
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp=path.with_suffix('.new')
    tmp.write_text(json.dumps(z, separators=(',',':'))+'\n')
    tmp.replace(path)


def saturated(matrix, rank):
    z=saturated_basis(matrix.T*matrix, rank)
    assert matrix*z==sp.zeros(matrix.rows,rank)
    assert gcd(*(int(z[list(I),:].det()) for I in combinations(range(5),rank)))==1
    return z


def inequalities(c):
    expected=[];ks=block_metrics(c.blocks)
    local=[None,arb(9)/8,arb(1),arb(1),arb(9)/8]
    for prefix in range(3):
        for tail in product(range(2),repeat=len(ks)-2):
            selected=[j for j in range(2) if j<prefix]+[j+2 for j,f in enumerate(tail) if f]
            rank=sum(c.blocks[j].rows for j in selected)
            if not 0<rank<5:continue
            rows=[j for j,x in enumerate(np.repeat(np.arange(len(ks)),c.ranks)) if x in selected]
            other=[j for j in range(5) if j not in rows]
            z=saturated(c.b[other,:],rank)
            K=sum((ks[j] for j in selected),sp.zeros(5))
            det=(z.T*c.b.T*K*c.b*z).det();assert det>0
            v=sum((c.ranks[j]*c.slopes[j] for j in selected),np.zeros(c.n,int))
            expected.append((v,(local[rank]/(ball(det)*c.scale**rank)).log()))
    gap=sp.Rational(3,4) if c.r==1 else sp.Rational(2,3) if c.omega else sp.Rational(1,2)
    expected.append((c.slopes[1]-c.slopes[0],ball(gap).log()))
    for du in range(2):
        B=c.b.inv().T if du else c.b
        for k,K in enumerate(c.blocks):
            if k==(0 if du else 1):continue
            rows=[j for j,x in enumerate(np.repeat(np.arange(len(ks)),c.ranks)) if x==k]
            z=saturated(B[[j for j in range(5) if j not in rows],:],len(rows))
            V=B[rows,:]*z
            g=V.T*(K.inv() if du else K)*V
            norm=min((v.T*g*v)[0] for raw in product(range(-3,4),repeat=len(rows)) if any(raw) for v in [sp.Matrix(raw)])
            expected.append(((1-2*du)*c.slopes[k],(arb(9)/(8*c.scale**(1-2*du)*ball(norm))).log()))
    assert len(expected)==len(c.bounds_poly)
    for (a,t),(b,s) in zip(expected,c.bounds_poly):
        assert tuple(a)==tuple(b) and arb(s)<t
    return coord_bounds(c)


def mirrors(c):
    n=c.t; units=c.units; poles=block_metrics(c.blocks)
    coords=sp.symbols('z:'+str(n)); zv=sp.Matrix(coords)
    def shift(v):return sp.eye(5)+sum((a*action(b) for a,b in zip(v,units)),sp.zeros(5))
    ref=shift(zv)*c.b;I=sp.eye(n);cuts=set()
    if c.omega:vertices=[(2,1),(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1)]
    else:vertices=list(product((-1,1),repeat=n))
    # Only permutation of this scaled finite vertex set matters here.
    vertices=set(vertices);coef=sp.Matrix([-17,-3][:n])
    for m in c.mirrors:
        U=sp.Matrix(m['U']);L=sp.Matrix(m['linear']);o=sp.Matrix(m['offset'])
        assert all(x.is_Integer for x in U) and abs(U.det())==1
        assert all(x.is_Integer for x in L) and I!=L and L*L==I and (I+L)*o==sp.zeros(n,1)
        target=shift(L*zv+o)*c.b
        for K in poles:
            diff=U.T*ref.T*K*ref*U-target.T*K*target
            assert all(x.expand()==0 for x in diff)
        if not any(o) and {tuple(L*sp.Matrix(v)) for v in vertices}==vertices:
            r=tuple(coef.T*(L-I))
            if any(r):cuts.add(r)
    assert {tuple(r) for r in c.shear_cuts}==cuts
    lim=sp.Rational(2,3) if c.omega else sp.Rational(1,2)
    cons=[(sp.Matrix(r),sp.Integer(0)) for r in cuts]
    for j in range(n):
        e=sp.eye(n)[:,j];cons.extend([(e,-lim),(-e,-lim)])
    for subset in combinations(cons,n):
        A=sp.Matrix.vstack(*(v.T for v,_ in subset))
        if A.det()==0:continue
        w=A.inv()*sp.Matrix([b for _,b in subset])
        if all(v.dot(w)>=b for v,b in cons):
            for j in range(n):
                assert Fraction(c.box[0,c.n+j])<=Fraction(w[j])<=Fraction(c.box[1,c.n+j])
    return len(c.mirrors)


def check_exit(c,spec,l,h,centers,pool):
    kind,*arg=spec
    if kind=='empty':assert np.any(l>h);return
    assert np.all(l<=h)
    if kind=='stable':
        a,b=c.bounds_poly[arg[0]]
        upper=sum((Fraction(int(v))*Fraction(h[j] if v>0 else l[j]) for j,v in enumerate(a)),Fraction(0))
        assert upper<=Fraction(b);return
    zz=[iv(a,b) for a,b in zip(l[c.n:],h[c.n:])]
    if kind=='symmetry':
        v=c.shear_cuts[arg[0]];assert sum(int(a)*b for a,b in zip(v,zz))<0;return
    if kind=='hexagon':
        a,b=[(2,-1),(-1,2),(1,1)][arg[0]];v=a*zz[0]+b*zz[1]
        assert v>1 or v< -1;return
    if kind=='order':
        high=max(sum(x*x for x in v)-(v[0]*v[1] if c.omega else 0) for v in
                 [tuple(map(Fraction,p)) for p in product(*zip(l[c.n:],h[c.n:]))])
        assert (arb(h[1])-arb(l[0])).exp()+arb(high.numerator)/high.denominator<1;return
    if kind=='D':
        assert true_dist(c,l,h,centers[arg[0]])<arb(51)/256;return
    assert kind=='short'
    slot,label,_=arg
    key=tuple(label);assert key in pool[slot]
    g=[iv(a,b) for a,b in zip(l[:c.n],h[:c.n])]
    q=arb(0)
    for coef,(slope,mon) in zip(label,c.active[slot]):
        if not coef:continue
        z=sum(int(v)*y for v,y in zip(slope,g)).exp()
        for a,y in zip(mon,zz):z*=y**int(a)
        q+=int(coef)*z
    scale=c.coefficients(slot%2,1+slot//2)[2]
    assert scale*q<=(arb(9)/8 if slot<2 else arb(1)),(slot,label,spec,scale*q)


def domain(job):
    i,j=job;ctx.prec=164;c=model(i,j);folder=OUT/'domain_audit'
    mfile=OUT/(name(i,j)+'.json.gz');z=read(mfile)
    assert z['i']==i and z['j']==j and z['name']==c.name
    assert np.array_equal(z['domain'],c.box)
    logs=inequalities(c);w=mirrors(c);centers=check_centers(c,c.marks)
    layer=tree(z['rows']);stack=[('',*c.box)];counts=Counter();patches=[];pool={}
    while stack:
        key,l,h=stack.pop()
        if key not in layer:
            for b,(x,y) in enumerate(split(c,l,h)):stack.append((key+str(b),x,y))
            continue
        row=layer[key];counts[row[0]]+=1
        if row[0]=='patch':
            assert np.array_equal(row[1:],(l,h));patches.append(key);continue
        if row[0]=='short' and not pool:
            mid=c.box.mean(0);pair=[c.direct(mid,du) for du in (0,1)]
            packet=sparse_packet(c,pair,3.0625,1.9)
            pool={s:{tuple(map(int,v)) for v in records[0]} for s,records in enumerate(packet)}
        check_exit(c,row,l,h,centers,pool)
    assert counts==z['tally']
    result=dict(i=i,j=j,chart=c.name,source_sha256=sha256(mfile.read_bytes()).hexdigest(),
                scale_edges=logs,centers=len(centers),mirrors=w,tally=dict(counts),patches=sorted(patches))
    save(folder/(name(i,j)+'.json'),result)
    return i,j,len(patches),w,dict(counts)


def structure(z,mode):
    assert z.get('basis','chebyshev')==mode
    rows={r[0]:r[1:] for r in z['records']};assert len(rows)==len(z['records'])
    modes={'enlarge':'e','refine':'r','direct':'d','contract':'c','polynomial_split':'01','box_split':'01','direct_split':'01'}
    terminal={'empty','stable','D','hexagon','order','symmetry','short','gradient','saddle','mean','mirror',
              'Newton_empty','ambient','polynomial_empty','polynomial_sign','polynomial_geometry'}
    stack=[''];seen=set();tally=Counter()
    while stack:
        k=stack.pop();assert k not in seen;seen.add(k)
        kind=rows[k][0];tally[kind]+=1
        if kind in modes:stack.extend(k+s for s in modes[kind]);continue
        assert kind in terminal,(z['i'],z['j'],z['head'],k,kind)
        if kind=='ambient':
            direction=z['directions'][rows[k][1]];assert direction['interval'][1]<0
    assert seen==set(rows) and tally==z['tally']
    return tally


def join(families):
    allis=saved(DATA/'four_isometries.json');allf=saved(DATA/'four_factors.json')
    catalogue={q['id']:q for q in missing(4)};out=[]
    for i in families:
        f=allf[i];reps=exact_charts(f,allis[i],catalogue[f['id']]);a=b=0;items=Counter();counts=[Counter(),Counter()]
        for j in reps:
            mfile=OUT/(name(i,j)+'.json.gz');manifest=read(mfile);d=saved(OUT/'domain_audit'/(name(i,j)+'.json'))
            assert sha256(mfile.read_bytes()).hexdigest()==d['source_sha256']
            jobs={p:(l,h) for p,k,*s in manifest['rows'] if k=='patch' for l,h in [s]}
            assert sorted(jobs)==d['patches'];items.update(d['tally'])
            for p in jobs:
                for it,(folder,mode) in enumerate([('models','chebyshev'),('bernstein','bernstein')]):
                    z=read(OUT/folder/name(i,j)/((p or 'root')+'.json.gz'))
                    assert (z['i'],z['j'],z['head'])==(i,j,p) and np.array_equal(z['box'],jobs[p]);t=structure(z,mode)
                    counts[it].update(t)
                    if it:a+=z['nodes']
                    else:b+=z['nodes']
        out.append(dict(family=i,id=f['id'],reps=reps,manifest=dict(items),nodes=[b,a],
                        chebyshev=dict(counts[0]),bernstein=dict(counts[1])))
    save(OUT/('joined_'+''.join(map(str,families))+'.json'),out)
    print([(z['id'],z['manifest'].get('patch',0),z['nodes']) for z in out],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['domains','join']);p.add_argument('families',nargs='*',type=int)
    p.add_argument('--jobs',type=int,default=1);a=p.parse_args();indices=a.families or list(range(8))
    if a.action=='join':join(indices)
    else:
        with ProcessPoolExecutor(a.jobs) as ex:
            for job in as_completed([ex.submit(domain,t) for t in charts(indices)]):print(job.result(),flush=True)
