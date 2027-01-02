"""Audit complete chart trees and recompute selected box comparisons with direct Arb tangents."""
import argparse
import gzip
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb, arb_mat, ctx

from ambient import am, bounds, wedge
from binary_support import Chart
from box_charges import enumerate_box
from certify import PI, X4, X5, CFP, X2, XI2DER, vec_kernel, pl_kernel
from cover_higher_flats import families
from ewald import compound
from flat_support import DATA, Flat
from lines import ball

TARGET = (arb('68.831070127'), arb('26.231529092'))
RADII = (arb(5)/128, arb(6)/128)
BIN = DATA/'higher_covers'


def read(p):
    with gzip.open(p, 'rt') as f:return json.load(f)


def audit_tree(row, binary):
    leaves = row['leaves']
    counts = Counter(v[1] for v in leaves)
    if not leaves:
        assert any(a>b for a,b in zip(*row['box'])) and row['nodes']==0
        return counts
    codes = sorted(v[0] for v in leaves)
    assert sum(Fraction(1,2**len(c)) for c in codes)==1
    assert all(not h.startswith(l) for l,h in zip(codes,codes[1:]))
    assert row['nodes']==2*len(codes)-1
    for leaf in leaves:
        kind = leaf[1]
        if kind == 'stable':continue
        if kind == 'ball':
            assert 0<=leaf[2]<len(row['candidates'])
            assert arb(leaf[3]) < (min(RADII) if binary else min(RADII)**2)
            continue
        assert kind=='value'
        lower,j,dst = leaf[2:] if binary else leaf[3:]
        for k in range(2):
            assert arb(lower[k])>TARGET[k] or (0<=j<len(row['candidates']) and
                      arb(dst)<(RADII[k] if binary else RADII[k]**2))
    return counts


def box(row,model,code,binary):
    lo,hi=np.array(row['box'])
    a = np.array([np.sqrt(model.r+model.r**2/model.s)]*2+[np.sqrt(2*model.r)]) if binary else (
        np.sqrt(np.array(model.ranks[:-1])+np.array(model.ranks[:-1])**2/model.ranks[-1]))
    for side in code:
        j=np.argmax((hi-lo)*a)
        mid=(lo[j]+hi[j])/2
        (hi if side=='0' else lo)[j]=mid
    return lo,hi


def metric(model,z,du,binary):
    if binary:return model.metric(*z,du)
    mat,scale,_,_=model.raw[du]
    logs=[arb(w) for w in z]
    logs.append(-sum(x*r for x,r in zip(logs,model.ranks))/model.ranks[-1])
    return sum((am(m)*((1-2*du)*w).exp() for m,w in zip(mat,logs)),arb_mat(5,5))*scale


@lru_cache(maxsize=48000)
def tangent(slot,index):
    q=arb(index)/256
    if slot<2:
        a,b=vec_kernel(q,slot==1)
        va,da=a[:2];vb,db=b[:2]
    else:
        va=da=arb(0);vb,db,_=pl_kernel(q,slot==3)
    e=vb/(X4*X5);de=db/(X4*X5)
    w=arb(5).zeta()*(va/X5+PI*e/15);dw=arb(5).zeta()*(da/X5+PI*de/15)
    return [(e-de*q,de),(w-dw*q,dw)]


def direct_support(model,lo,hi,binary,packet_center=None,tangent_center=None):
    # Only complete distinct finite subsets are needed; the cutoff is a free choice.
    center=(lo+hi)/2
    use_original=packet_center is not None
    vc,rc=(9,4) if use_original else (10,4.5)
    packet_center=center if packet_center is None else packet_center
    tangent_center=center if tangent_center is None else tangent_center
    c1=(-arb(1)/5-CFP)/X5
    c3=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
    const=[c3,arb(5).zeta()*(c1+PI*c3/15)]
    matrices=[]
    for du in (0,1):
        h=metric(model,tangent_center,du,binary)
        u,lists=enumerate_box(metric(model,packet_center,du,binary),vc,rc)
        for rank,(qq,ww) in enumerate(lists,1):
            tr=u if rank==1 else compound(u)
            charges=qq@tr.T
            hm=h if rank==1 else wedge(h)
            d=hm.nrows()
            proposal=np.array([[float(hm[i,j].mid()) for j in range(d)] for i in range(d)])
            index=np.maximum(256 if rank==1 else 128, np.rint(256*((charges@proposal)*charges).sum(axis=1)).astype(int))
            tensor=[arb_mat(d,d),arb_mat(d,d)]
            for k in np.unique(index):
                if use_original and k>36*256:continue
                ids=(index==k)
                co=charges[ids];wt=ww[ids]
                assert int(abs(co).max())**2*int(wt.sum())<2**55
                mm=am((co.T*wt)@co);fac=int(wt.sum())
                for i,(intercept,slope) in enumerate(tangent(2*(rank-1)+du,int(k))):
                    const[i]+=fac*intercept;tensor[i]+=mm*slope
            matrices.append((du,rank,tensor))
    def at(z):
        v=list(const);hh=[metric(model,z,du,binary) for du in (0,1)]
        for du,rank,ts in matrices:
            m=hh[du] if rank==1 else wedge(hh[du])
            for o in (0,1):
                v[o]+=sum(m[i,j]*ts[o][i,j] for i in range(m.nrows()) for j in range(m.ncols()))
        return v
    low=[]
    if binary:
        # Direct evaluation at five rational shear nodes, followed by an exact
        # inverse of the five-by-five Bernstein collocation matrix.
        x=[sp.Rational(i,4) for i in range(5)]
        c=sp.Matrix([[comb(4,k)*s**k*(1-s)**(4-k) for k in range(5)] for s in x]).inv()
        conversion=arb_mat([[ball(t) for t in row] for row in c.tolist()])
        for w in product(*zip(lo[:2],hi[:2])):
            values=arb_mat([at([*w,arb(lo[2])+(arb(hi[2])-arb(lo[2]))*ball(s)]) for s in x])
            b=conversion*values
            low.extend([[b[i,o] for o in (0,1)] for i in range(5)])
    else:
        low=[at(z) for z in product(*zip(lo,hi))]
    return [min(bounds(v[o])[0] for v in low) for o in (0,1)]


def references(model,data,leaf,binary):
    if not binary:
        pc=box(data,model,leaf[2],False)
        return (np.zeros(model.dim) if not leaf[2] else (pc[0]+pc[1])/2,
                np.mean(box(data,model,leaf[0],False),axis=0))
    from binary_support import tangent as make_tangent,low_bound,ball_test
    target=np.array([68.831070127,26.231529092])
    pw=1e10;supp=None;packet=None
    for depth in range(len(leaf[0])+1):
        lo,hi=box(data,model,leaf[0][:depth],True)
        ctr=(lo+hi)/2
        rad=ball_test(model,lo,hi)[1]
        enabled=rad<np.array([5/128,6/128])
        low=low_bound(model,supp,lo,hi) if supp is not None else np.full(2,-1e80)
        if not (enabled|(low>target)).all():
            width=max((hi-lo)*np.array([np.sqrt(model.r+model.r**2/model.s)]*2+[np.sqrt(2*model.r)]))
            if packet is None or (width<=.65 and pw>1.) or (width<=.13 and pw>.35):
                pc=ctr;packet=model.packet(ctr);pw=width
            tc=ctr;supp=make_tangent(model,packet,ctr)
        if depth==len(leaf[0]):return pc,tc


def main(samples,seed,only=None,output=None):
    rows=json.loads((DATA/'binary_factors.json').read_text())
    flats=families();split=json.loads((DATA/'split_classes.json').read_text())
    catalogue=json.loads((DATA/'strata_catalogue.json').read_text())
    dim={r['id']:r['dim'] for r in catalogue}
    counts=Counter();tags=Counter();covered=set(split);checked=[]
    paths=sorted(BIN.glob('flat_*.json.gz'))+sorted(BIN.glob('binary_*.json.gz'))
    allindices={r['id']:set(range(len(r['orbit']))) for r in rows};present={}
    rng=np.random.default_rng(seed)
    for path in paths:
        data=read(path);name=data['id'];binary=path.name.startswith('binary_')
        local=audit_tree(data,binary);counts.update(local)
        tags[(dim[name],'binary' if binary else 'flat')]+=sum(local.values())
        nums=[int(v) for v in path.name.split('.')[0].split('_')[1:]]
        if binary:present.setdefault(name,set()).add(nums[1])
        else:covered.add(name)
        if samples and local['value'] and (not only or path.name in only):
            # Prefer cells away from D so a fresh packet at a different center suffices.
            idx=[i for i,v in enumerate(data['leaves']) if v[1]=='value' and
                 all(z>float(t)+.02 for z,t in zip(v[2] if binary else v[3],TARGET))]
            if not idx:continue
            model=Chart(rows[nums[0]],nums[1]) if binary else Flat(flats[nums[0]])
            for k in rng.choice(idx,min(samples,len(idx)),replace=False):
                leaf=data['leaves'][int(k)]
                lo,hi=box(data,model,leaf[0],binary)
                vals=direct_support(model,lo,hi,binary)
                reused=False
                if not all(arb(z)>t for z,t in zip(vals,TARGET)):
                    pc,tc=references(model,data,leaf,binary)
                    vals=direct_support(model,lo,hi,binary,pc,tc);reused=True
                assert all(arb(z)>t for z,t in zip(vals,TARGET)),(path,leaf[0],vals)
                checked.append([path.name,leaf[0],vals,reused])
    assert present==allindices
    covered.update(present)
    assert all(n in covered for n,d in dim.items() if d==3)
    print('tagged trees',dict(tags),'criteria',dict(counts),flush=True)
    print('coverage',[(d,sum(k in covered for k in dim if dim[k]==d),sum(v==d for v in dim.values())) for d in (3,4)],flush=True)
    result=dict(tree_counts={str(k):v for k,v in tags.items()},criteria=dict(counts),direct=checked,seed=seed,
                covered_3d=sorted(n for n in covered if dim[n]==3),covered_4d=sorted(n for n in covered if dim[n]==4))
    (output or DATA/f'higher_comparison_check_{samples}.json').write_text(json.dumps(result,indent=2)+'\n')
    print('alternate box bounds',len(checked),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--samples',type=int,default=1);p.add_argument('--seed',type=int,default=1742)
    p.add_argument('--only',nargs='+');p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=150;main(a.samples,a.seed,a.only,a.out)
