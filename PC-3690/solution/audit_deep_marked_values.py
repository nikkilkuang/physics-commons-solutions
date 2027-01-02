"""Check the actual deep hulls by exact triangular norm bounds and direct gamma sums."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import ceil, floor, prod
import json

from flint import arb, ctx
import numpy as np

from audit_hessian_displacement import analytic
from check_deep_marked_values import inputs, MARKED, VERSIONS
from ewald import charges
from ambient import bounds

D = 2**15
K = 2**10


def plus(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[1],-a[0]


def times(a,b):
    corners=[x*y for x in a for y in b]
    return min(corners),max(corners)


def triangular(lo, hi):
    x = [(Q(float(a)),Q(float(b))) for a,b in zip(lo,hi,strict=True)]
    n = [[(Q(int(i==j)),)*2 for j in range(5)] for i in range(5)]
    pairs = list(combinations(range(5),2))
    for (i,j),t in zip(pairs,x[5:],strict=True):
        n[i][j] = t
    inv = [[(Q(int(i==j)),)*2 for j in range(5)] for i in range(5)]
    for j in range(1,5):
        for i in reversed(range(j)):
            s=(Q(0),Q(0))
            for k in range(i+1,j+1):
                s=plus(s,times(n[i][k],inv[k][j]))
            inv[i][j]=neg(s)
    for side, t in enumerate((n, list(zip(*inv)))):
        piv=[(1/b,1/a) if side else (a,b) for a,b in x[:5]]
        assert min(p[0] for p in piv)>Q(1,8)
        for r in (1,2):
            subs=list(combinations(range(5),r))
            w=[ceil(D*prod(piv[i][1] for i in ii)) for ii in subs]
            L=np.zeros((len(subs),len(subs)),np.int64)
            H=L.copy()
            for i,ii in enumerate(subs):
                for j,jj in enumerate(subs):
                    a=t[ii[0]][jj[0]]
                    if r==2:
                        a=plus(times(a,t[ii[1]][jj[1]]),
                               neg(times(t[ii[1]][jj[0]],t[ii[0]][jj[1]])))
                    L[i,j],H[i,j]=floor(D*a[0]),ceil(D*a[1])
            yield side,r,np.array(w,np.int64),L,H


def labels(m):
    vectors, blades, _ = charges(m,4.65,10.)
    grouped=[]
    for p, raw in enumerate((vectors,blades),1):
        assert abs(raw).max()<2**14 and np.all(np.any(raw!=0,axis=1))
        sign=np.sign(raw[np.arange(len(raw)),(raw!=0).argmax(1)])
        z=np.unique(raw*sign[:,None],axis=0)
        w=np.ones(len(z),np.int64)
        if p==2:
            idx={pair:k for k,pair in enumerate(combinations(range(5),2))}
            for a,b,c,d in combinations(range(5),4):
                assert np.all(z[:,idx[a,b]]*z[:,idx[c,d]]-z[:,idx[a,c]]*z[:,idx[b,d]]
                              +z[:,idx[a,d]]*z[:,idx[b,c]]==0)
            g=np.gcd.reduce(abs(z),axis=1)
            sigma=[sum(t for t in range(1,h+1) if h%t==0) for h in range(int(g.max())+1)]
            w=np.array(sigma,np.int64)[g]
        grouped.append((z,w))
    return grouped


@lru_cache(70000)
def source(sector, j):
    t=arb(j)/K
    if sector < 2:
        x=arb.pi()*t
        J=lambda a:x.gamma_upper(arb(a))/x**arb(a)
        v=J(0 if sector else 2.5)
        a,b=J(1),J(1.5)
        return v,b-a/4 if sector else a-b/4
    area=t.sqrt();x=2*arb.pi()*area
    nu=arb(4 if sector==3 else -1)
    return arb(0),2*x.gamma_upper(nu)/x**nu/area


def direct(lo,hi):
    mid=(lo+hi)/2;N=np.eye(5);N[np.triu_indices(5,1)]=mid[5:]
    raw=N.T@np.diag(mid[:5])@N
    sets=[labels(m) for m in (raw,np.linalg.inv(raw))]
    V=[arb(0),arb(0)];E=[arb(0),arb(0)];counts=[]
    for side,r,piv,L,H in triangular(lo,hi):
        z,w=sets[side][r-1]
        cap=z.shape[1]*int(abs(z).max())*max(int(abs(L).max()),int(abs(H).max()))
        assert cap<2**59
        pos,minus=np.maximum(0,z),np.minimum(0,z)
        a=pos@L.T+minus@H.T;b=pos@H.T+minus@L.T
        bound=np.maximum(abs(a),abs(b));denom=D**3//K
        assert int(bound.max())**2*int(piv.sum())+denom<2**62
        indices=((bound*bound)@piv+denom-1)//denom
        assert len(z)*int(w.max())<2**48
        masses=np.bincount(indices,weights=w).astype(np.int64)
        counts.append(int(masses.sum()))
        for j in np.flatnonzero(masses):
            for o in (0,1):
                a,b=source(2*(r-1)+(o^side),int(j))
                V[o]+=int(masses[j])*a
                E[o]+=int(masses[j])*b
    pi=arb.pi();z=arb(5).zeta();x4=pi*pi/90;x5=3*z/(4*pi*pi)
    return [dict(E3=bounds(analytic('E3')[0]+b/(x4*x5))[0],
                 Wilson=bounds(analytic('Wilson')[0]+z*(a+pi*b/(15*x4))/x5)[0])
            for a,b in zip(V,E)],counts


def check(obj):
    ids,boxes,h=inputs(obj);file=MARKED/f'deep_{obj}.json'
    doc=json.loads(file.read_text());assert doc['boxes']==ids and doc['forest_sha256']==h
    covered=[{} for _ in ids];result=[]
    for row in doc['tests']:
        group=row['ids'];key=row['suffix'];lo,hi=map(np.array,(row['lo'],row['hi']))
        assert np.all(lo<=hi) and len(set(group))==len(group)
        for i in group:
            assert key not in covered[i];covered[i][key]=[lo,hi]
        if not key:
            assert np.array_equal(lo,boxes[group,0].min(0)) and np.array_equal(hi,boxes[group,1].max(0))
        else:
            assert len(group)==1
        lower,counts=direct(lo,hi)
        assert all(arb(x[obj])>arb(VERSIONS[obj][1]) for x in lower),(obj,lo,hi,lower)
        result.append(dict(lower=lower,counts=counts))
    for i,leaves in enumerate(covered):
        todo=[('',*boxes[i])]
        while todo:
            key,l,h=todo.pop()
            if key in leaves:
                a,b=leaves.pop(key);assert np.all(a<=l) and np.all(b>=h)
                continue
            assert len(key)<20 and any(z.startswith(key) for z in leaves)
            j=int(np.argmax(h-l));m=(l[j]+h[j])/2
            a=h.copy();a[j]=m;b=l.copy();b[j]=m
            todo.extend([(key+'0',l,a),(key+'1',b,h)])
        assert not leaves
    out=dict(objective=obj,source_sha256=sha256(file.read_bytes()).hexdigest(),
             boxes=len(ids),hulls=len(result),checks=result,
             lower=min(z[obj] for r in result for z in r['lower']))
    (MARKED/f'deep_{obj}_audit.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(obj,out['boxes'],out['hulls'],out['lower'],flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('objectives',nargs='+',choices=tuple(VERSIONS))
    ctx.prec=148
    for obj in p.parse_args().objectives:check(obj)
