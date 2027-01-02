"""Check flat domains by exact rational algebra and replay their weakest derivative leaves."""
import argparse
from collections import Counter
from itertools import combinations
import json
from math import gcd

import numpy as np
import sympy as sy
from flint import arb, ctx

from flat_support import DATA, saturated_basis
from four_flat_cover import DEN, OUT, chart, read, split
from four_flat_jets import PAIRS, feasible_point, jet, mean_value, subset, toward_mirror
from four_flat_local import master
from lines import ball


def joined_rank(ms):
    return sy.Matrix.hstack(*(m.reshape(25, 1) for m in ms)).rank()


def domains():
    cat = {r['id']: r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim'] == 4}
    projectors = json.loads((DATA/'split_classes.json').read_text())
    split_count = 0
    for name in cat.keys() & projectors.keys():
        p = sy.Matrix(projectors[name]['projector'])
        assert p*p == p and 0 < p.rank() < 5 and all(t.is_Integer for t in p)
        assert all(p.T*sy.Matrix(m) == sy.Matrix(m)*p for m in cat[name]['forms'])
        split_count += 1
    assert split_count == 21 and len(cat) == 37
    answer = []
    symmetries = json.loads((OUT/'symmetries.json').read_text())
    for i in range(8):
        c = chart(i)
        name = c.f.id
        assert name not in projectors and symmetries[i]['name'] == name
        m, n = [r[0] for r in c.f.raw]
        g, h = sum(m, sy.zeros(5)), sum(n, sy.zeros(5))
        assert g.is_positive_definite and h.is_positive_definite
        assert joined_rank(m+list(map(sy.Matrix,cat[name]['forms']))) == joined_rank(m) == 5
        scalar = (g*h)[0, 0]
        assert g*h == scalar*sy.eye(5)
        for j, mat in enumerate(m):
            assert mat.T == mat and mat.rank() == 1 and n[j] == scalar*g.inv()*mat*g.inv()
            for k, mat2 in enumerate(m):
                assert mat*g.inv()*mat2 == (mat if j == k else sy.zeros(5))
        sym = symmetries[i]['group']
        mirrors = set()
        inequalities = {(tuple(map(int,row)), int(rhs)) for row, rhs in zip(c.A,c.rhs)}
        required = {(tuple([1]*5),0), (tuple([-1]*5),0)}
        for row in sym:
            p,U = row['perm'], sy.Matrix(row['U'])
            assert sorted(p) == list(range(5)) and U.det() == 1 and all(t.is_Integer for t in U)
            assert all(U.T*m[p[j]]*U == m[j] for j in range(5))
            changed = [k for k in range(5) if p[k] != k]
            if changed:
                a = [0]*5
                a[changed[0]], a[p[changed[0]]] = -1,1
                required.add((tuple(a),0))
            if len(changed)==2:
                mirrors.add(tuple(changed))
                # The augmented group fixes only the hyperplane of equal coefficients.
                transform = [U.T*t*U-t for t in m]
                assert joined_rank(transform)==1
        assert mirrors==set(c.mirrors)
        nsections=0
        for side, raw in enumerate((m,n)):
            gram=sum(raw,sy.zeros(5))
            sc=ball(gram.det())**(-arb(1)/5)
            for k in range(1,5):
                for ids in combinations(range(5), k):
                    face=sum((raw[j] for j in range(5) if j not in ids),sy.zeros(5))
                    basis=saturated_basis(face,k)
                    minors=[int(basis[list(js),:].det()) for js in combinations(range(5),k)]
                    assert gcd(*minors)==1 and face*basis==sy.zeros(5,k)
                    base=ball((basis.T*gram*basis).det())*sc**k
                    floor=arb(9)/8 if k in (1,4) else arb(1)
                    lower=DEN*(floor/base).log()
                    a=tuple((1-2*side)*int(j in ids) for j in range(5))
                    value=next((v for x,v in zip(c.A[::-1],c.rhs[::-1]) if tuple(x)==a),None)
                    # Duplicate pure-section or mirror rows can have different bounds.
                    v=int(lower.lower().floor().unique_fmpz())
                    assert (a,v) in inequalities and arb(v)<=lower
                    required.add((a,v))
                    if k==1:
                        assert (-c.box[1,ids[0]] if side else c.box[0,ids[0]])==v
                    nsections+=1
        assert inequalities == required
        targets=sy.eye(5)
        for j in range(4):targets[j+1,j]=-1
        targets[:,4]=sy.Matrix([0,0,0,1,1])
        dt=targets.T*targets
        for d in c.f.dmetrics:
            M,U=sy.Matrix(d['matrix']),sy.Matrix(d['basis'])
            assert abs(U.det())==1 and U.T*M*U==(4*dt.inv() if d['dual'] else dt)
            Pinv=g.inv()
            factors=[sy.trace(Pinv*mm*Pinv*M) for mm in m]
            assert M==sum((x*mm for x,mm in zip(factors,m)),sy.zeros(5))
            for x,(l,u) in zip(factors,d['parameter']):
                val=(ball(x)*(ball(g.det())/ball(M.det())).root(5)).log()
                assert arb(l)<=val and val<=arb(u)
        answer.append(dict(id=name, signed_permutations=len(sym), mirrors=len(mirrors),
                           sections=nsections, centers=len(c.f.dmetrics)))
    return dict(split=split_count, nonsplit_flats=answer, other=sorted(cat.keys()-projectors.keys()-{a['id'] for a in answer}))


def weakest(i):
    selected={}
    for src in sorted((OUT/f'flat_{i}').glob('*.json.gz')):
        patch=read(src)
        for path,kind,*row in patch['records']:
            if kind in ('mean','gradient','mirror'):
                value=min(map(abs, row[1]))
            elif kind in ('scale_curvature','shear_curvature','indefinite'):
                value=-row[1]
            else:continue
            if kind not in selected or value<selected[kind][0]:
                selected[kind]=(value,src,path,row)
    return selected


def threshold(kind,row,z,point,lo,hi,pack):
    j=row[0]
    if kind=='mean' or kind=='indefinite':
        r=mean_value(jet(pack,point,point),z,lo,hi,point)
        if r is None:return -1.
        return min(map(abs,r[2])) if r[0]=='mean' else -r[2]
    a,b=z[{'gradient':0,'mirror':1,'scale_curvature':1,'shear_curvature':2}[kind],j]
    return max(a,-b) if kind in ('gradient','mirror') else -b


def check_weakest(i):
    c=chart(i);tested=[]
    for kind,(old,src,path,row) in sorted(weakest(i).items()):
        p=read(src);l,h=np.asarray(p['box'],dtype=np.int64)
        for t in path:
            l,h,why=c.geometry(l,h)
            assert why is None
            l,h=split(l,h)[int(t)]
        l,h,why=c.geometry(l,h)
        assert why is None
        if kind=='mirror':
            a,b=map(int,PAIRS[row[0]])
            assert (a,b) in c.mirrors
            l,h=toward_mirror(l,h,a,b)
        # Re-enumerate the charges of the tested box at larger cutoffs.
        cut=(15,6.5)
        data=c.charges(l,h,*cut)
        pack=subset(data,l,h,*cut)
        stack=[(l,h,0)];margins=[];counts=Counter()
        # For a mirror, maintain a common sign on the entire path to the wall.
        sign=np.sign(row[1][0]) if kind=='mirror' else 0
        while stack:
            lo,hi,depth=stack.pop()
            if lo.sum()>0 or hi.sum()<0:continue
            point=feasible_point(lo,hi);z=jet(pack,lo,hi)
            delta=threshold(kind,row,z,point,lo,hi,pack)
            if kind=='mirror':
                x,y=z[1,row[0]];delta=x if sign>0 else -y
            if delta>0:
                margins.append(float(delta));counts[depth]+=1;continue
            assert depth<20,(i,kind,path,depth)
            stack.extend((a,b,depth+1) for a,b in split(lo,hi))
        tested.append(dict(family=i,kind=kind,head=p['head'],path=path,original=old,
                           cut=cut,directed_min=min(margins),pieces=len(margins),depth=dict(counts)))
        print(i,kind,len(margins),min(margins),flush=True)
    return tested


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('action',choices=('domains','weakest'))
    arg.add_argument('indices',nargs='*',type=int)
    a=arg.parse_args();ctx.prec=160
    data=domains() if a.action=='domains' else [v for i in a.indices or range(8) for v in check_weakest(i)]
    suffix='_'+''.join(map(str,a.indices)) if a.indices else ''
    (OUT/(a.action+suffix+'.json')).write_text(json.dumps(data,indent=1)+'\n')
    if a.action=='domains':print(data)
