"""Reconstruct all three-dimensional cover trees, congruences and numerical sign records."""
import argparse
import gzip
import json
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp

from binary_local_cover import DATA,MODELS,PRE,RADIUS,HEIGHT,TAU,representatives,setup
from cover_binary_minima import halves


def read(path):
    with gzip.open(path,'rt') as stream:return json.load(stream)


def chart_maps():
    data=json.loads((DATA/'binary_factors.json').read_text())
    maps=json.loads((DATA/'binary_chart_maps.json').read_text())
    checks=0
    for desc,row in zip(data,maps,strict=True):
        bs=list(map(sp.Matrix,desc['orbit']));r,s=desc['copies'],desc['scalar']
        K0=sp.Matrix(desc['K0']);K=sp.Matrix(desc['K'])
        # A basis for the full symmetric form space in the physical coordinates.
        basis=[]
        for i,j,block in [(0,0,K0),(s,s,K),(s+r,s+r,K),(s,s+r,K)]:
            m=sp.zeros(5);m[i:i+block.rows,j:j+block.cols]=block
            if i!=j:m+=m.T
            basis.append(m)
        def check(d,dst):
            g=sp.Matrix(d['physical']);u=sp.Matrix(d['integral']);rep=d['rep'];sg=d['sign']
            assert all(x.is_Integer for x in u) and abs(u.det())==1 and sg in (-1,1)
            assert g*bs[rep]*u==bs[dst]
            assert all(g.T*m*g==(sg if k==3 else 1)*m for k,m in enumerate(basis))
        for j,d in enumerate(row):
            check(d,j);checks+=1
            if d['reflection']:
                assert d['reflection']['rep']==d['rep'] and d['reflection']['sign']==-1
                check(d['reflection'],d['rep']);checks+=1
    return checks


def whole(rows,root='',special=False):
    # Check that every implicit fork has both children, and that clipped
    # parent/child transitions are consumed once on the proper edge.
    info={r[0]:r for r in rows};assert len(info)==len(rows)
    allowed=set()
    for p in info:
        assert p.startswith(root)
        allowed.update(p[:k] for k in range(len(root),len(p)+1))
    used=set()
    def visit(p):
        assert p in allowed and p not in used
        used.add(p)
        if p in info:
            k=info[p][1]
            if special and k=='use_direct':visit(p+'d')
            elif special and k=='direct_contract':visit(p+'c')
        else:
            visit(p+'0');visit(p+'1')
    visit(root)
    assert used==allowed
    return len(used)


def signed(v):
    k,a,b=v
    assert 0<=k<3 and a<=b and (a>0 or b<0)


def geom(v,neg):
    typ,*w=v
    if typ=='outside':assert w[0]>=0
    elif typ=='short':assert w[0] in (0,1) and any(w[1]) and w[2]<=TAU
    elif typ=='height':assert w[0]>=HEIGHT
    elif typ=='D':assert w[0]>=0 and 0<=w[1]<RADIUS
    elif typ=='negative':assert 0<=w[0]<len(neg)
    else:assert typ=='empty'


def inspect_patch(t,repairs):
    nodes=whole(t['records'],special=True)
    neg=t['negative']
    for lo,hi,item in neg:
        assert min(np.subtract(hi,lo))>=0 and item['negative_interval'][0]>0
        if 'directional' in item:assert item['directional']['interval'][1]<0
    kinds=Counter()
    for row in t['records']:
        path,k,*v=row;kinds[k]+=1
        if k=='open':
            center=repairs[path];lo,hi=center['region'];assert np.all(np.array(v[0])>=lo) and np.all(np.array(v[1])<=hi)
            assert center['certificate']['interval'][1]<0;continue
        if k in ('direct_contract','use_direct'):assert np.all(np.array(v[0])<=v[1])
        elif k in ('geometry','polynomial_clipped','direct_geometry','direct_clipped'):geom(v[0],neg)
        elif k in ('direct_gradient','direct_mean'):signed(v[0])
        elif k=='polynomial_sign':
            i,a,b,e=v;assert 0<=i<3 and e>=0 and a<=b and (a>e or b< -e)
        elif k=='retangent':assert v[0]>=HEIGHT
        elif k in ('transverse','restricted_negative'):assert v[-1]<0
        else:raise AssertionError((k,row))
    assert {r[0] for r in t['records'] if r[1]=='open'}==set(repairs)
    for m in t['models']:
        if m.get('annulus'):
            a=m['annulus'];assert a['outer_cutoffs']==[14,6.5] and 0<=a['outer']<=a['annular'] and m['tail']==min(a['annular'],a['coarse'])
        assert all(0<=q for q in m['error']) and max(m['n'])<=64
    return nodes,kinds


def binary(allow_partial):
    fine=json.loads((DATA/'three_fine_leaves.json').read_text()) if (DATA/'three_fine_leaves.json').exists() else []
    linked={r['patch']:{p:r for p in r['paths']} for r in fine};seen=set()
    counts=Counter();models=Counter();num=patches=full=nodes=rn=0;missing=[]
    for i,j in representatives():
        root=read(PRE/f'chart_{i}_{j}.json.gz')
        _,lo,hi=setup(i,j)
        assert root['family']==i and root['chart']==j and np.array_equal([lo,hi],root['box'])
        if not root['leaves']:assert np.any(lo>hi);continue
        num+=whole(root['leaves'])
        for code,k,*v in root['leaves']:
            counts[k]+=1
            if k!='patch':geom([k,*v],[]);continue
            patches+=1;low,high=lo.copy(),hi.copy()
            c=setup(i,j)[0]
            for b in code:low,high=halves(c,low,high)[int(b)]
            assert np.array_equal(v,[low,high])
            path=MODELS/f'patch_{i}_{j}_{code}.json.gz'
            if not path.exists():missing.append(path.name);continue
            t=read(path);assert [t['family'],t['chart'],t['code']]==[i,j,code]
            assert np.array_equal([t['lo'],t['hi']],v)
            if path.name in linked:seen.add(path.name)
            n,m=inspect_patch(t,linked.get(path.name,{}));nodes+=n;models.update(m);full+=1;rn+=len(t['models'])
    assert patches==879 and (allow_partial or not missing) and seen==set(linked)
    return dict(representatives=len(representatives()),pre_nodes=num,pre_leaves=dict(counts),
                patches=full,pending=missing,polynomial_models=rn,nodes=nodes,records=dict(models),
                repaired_leaves=sum(len(v) for v in linked.values()))


def flats(allow_partial):
    path=DATA/'flat_minima_fast';counts=Counter();n=0;pending=[];trees=0
    for i,seq in product(range(8,16),product('01',repeat=5)):
        p=''.join(seq);fn=path/f'flat_{i:02d}_{p}.json.gz'
        if not fn.exists():pending.append(fn.name);continue
        t=read(fn);assert t['index']==i and t['prefix']==p
        assert t['short'] and t['fast_traces'] and t['systole']==69/64 and t['ball_radius']==RADIUS
        nn=whole(t['leaves'],p);assert nn==t['nodes'];trees+=1;n+=nn
        for _,k,*v in t['leaves']:
            counts[k]+=1
            if k in ('gradient','mean'):signed(v[0])
            elif k in ('transverse_trace','restricted_negative'):assert v[-1]<0
            elif k in ('D','Newton_D'):assert v[0]>=0 and 0<=v[1]<RADIUS**2
            elif k=='short':assert v[0] in (0,1) and any(v[1]) and v[2]<=t['systole']
            elif k=='Newton_negative':assert t['hessians'][v[0]]['negative_interval'][0]>0
            elif k=='sublattice':assert v[0]>=0
            else:assert k in ('Newton_empty','systole')
    assert allow_partial or not pending
    return dict(trees=trees,nodes=n,leaves=dict(counts),pending=pending)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--partial',action='store_true');a=p.parse_args()
    result=dict(map_checks=chart_maps(),binary=binary(a.partial),rational=flats(a.partial))
    sample=json.loads((DATA/'three_samples.json').read_text())
    result['checks']=dict(tensor=sample['tensor_identities'],gamma_points=sum(z.get('gamma_points',0) for z in sample['binary']),
                          ambient_gamma_points=sum(z['patches'] for z in sample['binary']),ambient_flat_points=sum(z['points'] for z in sample['flats']))
    print({k:({i:c for i,c in v.items() if i!='pending'} if isinstance(v,dict) else v) for k,v in result.items()})
    if not a.partial:(DATA/'three_minima_census.json').write_text(json.dumps(result,indent=2)+'\n')
