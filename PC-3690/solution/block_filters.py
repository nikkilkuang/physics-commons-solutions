"""Directed reduced-flag and primitive-vector tests for five-dimensional block charts."""
from itertools import product

import numpy as np
import sympy as sp
from flint import arb
from numba import njit

from ambient import bounds
from block_support import exp_upper
from flat_support import STABLE
from kernel_table import down, up
from lines import ball
from reduce_search import match_d

B2LOW=bounds(STABLE**2)[0]


def lengths(lo,hi):
    low=np.hstack([lo[:4],-sum(hi[:4])]);high=np.hstack([hi[:4],-sum(lo[:4])])
    # Covers l4 arithmetic even if called outside the exact dyadic grid.
    low[-1]=np.nextafter(low[-1]-2.**-42,-np.inf);high[-1]=np.nextafter(high[-1]+2.**-42,np.inf)
    return low,high


def kz_proposals(blocks):
    samples=[]
    for group in blocks:
        for j,k in enumerate(group[:-1]):
            active=group[j:]
            for v in product((-1,0,1),repeat=len(active)):
                if not any(v[1:]) or next(x for x in reversed(v) if x)!=1:continue
                a=np.zeros(5,np.int64);a[active]=v;samples.append((k,a))
    samples.sort(key=lambda qa:(np.count_nonzero(qa[1]),-np.flatnonzero(qa[1])[-1]))
    return np.array([i for i,_ in samples],dtype=np.int64),np.array([v for _,v in samples],dtype=np.int64).reshape(-1,5)


@njit(cache=True)
def affine_intervals(pairs,slo,shi,vec,dual):
    l=vec.copy();h=vec.copy()
    if dual:
        # N^{-t}v by forward substitution.
        for j in range(5):
            for k in range(len(pairs)):
                a,b=pairs[k]
                if b!=j:continue
                u,z=slo[k],shi[k]
                y0=min(u*l[a],u*h[a],z*l[a],z*h[a])
                y1=max(u*l[a],u*h[a],z*l[a],z*h[a])
                l[b]=down(l[b]-up(y1));h[b]=up(h[b]-down(y0))
    else:
        for k in range(len(pairs)):
            a,b=pairs[k];x=vec[b]
            if x!=0:
                l[a]=down(l[a]+down(x*(slo[k] if x>0 else shi[k])))
                h[a]=up(h[a]+up(x*(shi[k] if x>0 else slo[k])))
    return l,h


@njit(cache=True)
def kz_test(pairs,slo,shi,ids,samples,exp_ratio):
    for n in range(len(ids)):
        k=ids[n];l,h=affine_intervals(pairs,slo,shi,samples[n].astype(np.float64),False)
        z=0.
        for j in range(k,5):
            w=max(abs(l[j]),abs(h[j]))
            z=up(z+up(exp_ratio[k,j]*up(w*w)))
        if z<1:return n
    return -1


@njit(cache=True)
def short_test(pairs,slo,shi,candidates,du,scale):
    for i in range(len(candidates)):
        l,h=affine_intervals(pairs,slo,shi,candidates[i],du)
        z=0.
        for j in range(5):
            w=max(abs(l[j]),abs(h[j]))
            z=up(z+up(scale[j]*up(w*w)))
        if z<=B2LOW:return i
    return -1


def quick(model,lo,hi,vectors):
    from flat_support import outside_poly
    j=outside_poly(model.pm,model.pb,lo[:4],hi[:4])
    if j>=0:return ['flag',int(j)]
    amin,amax=lengths(lo,hi)
    ids,samples=model.kzs
    ratios=np.ones((5,5))
    for k in set(ids):
        for q in range(k+1,5):
            ratios[k,q]=exp_upper(np.nextafter(amax[q]-amin[k],np.inf))
    j=kz_test(model.pairs,lo[4:],hi[4:],ids,samples,ratios)
    if j>=0:return ['reduced',int(j)]
    for du,raw in enumerate(vectors):
        e=[exp_upper(x) for x in (amax if not du else -amin)]
        scales=np.nextafter(np.array(e)*bounds(model.grams[du][1])[1],np.inf)
        j=short_test(model.pairs,lo[4:],hi[4:],raw,du,scales)
        if j>=0:return ['vector',du,list(map(int,raw[j]))]
    return None


def find_center(model,mid,seen):
    for dual in (False,True):
        h=model.metric(mid,dual);scale=4.**(-.2)
        m=np.rint(h/scale).astype(int);key=(dual,tuple(m.ravel()))
        if key in seen:continue
        if np.max(abs(h/scale-m))>.27:continue
        seen.add(key)
        if abs(np.linalg.det(m)-4)>1.e-6:continue
        raw=sp.Matrix(m)
        if raw.det()!=4 or not raw.is_positive_definite:continue
        u,_=match_d(np.array(raw,float)*scale,False)
        if u is None:continue
        target=sp.eye(5)
        for j in range(4):target[j+1,j]=-1
        target[:,4]=sp.Matrix([0,0,0,1,1])
        u=sp.Matrix(u)
        assert abs(u.det())==1 and u.T*raw*u==target.T*target
        exact=raw.inv() if dual else raw
        k=model.b.inv().T*exact*model.b.inv()
        lower,d=k.LDLdecomposition(hermitian=False)
        n=lower.T
        allowed=set(map(tuple,model.pairs))
        if any(n[i,j]!=0 and (i,j) not in allowed for i in range(5) for j in range(i+1,5)):continue
        factor=1/ball(exact.det()).root(5)/model.scal
        w=[list(bounds((factor*ball(d[i,i])).log())) for i in range(5)]
        return dict(dual=int(dual),matrix=m.tolist(),basis=[[int(x) for x in r] for r in u.tolist()],
                    shear=[str(n[i,j]) for i,j in model.pairs],inverse=[[str(x) for x in r] for r in n.inv().tolist()],
                    logs=w)
    return None


def proximity(model,lo,hi,point):
    low,high=lengths(lo,hi)
    w=[arb(t).union(arb(z)) for t,z in point['logs']]
    radial=sum(abs(arb(a).union(arb(b))-q).upper()**2 for a,b,q in zip(low,high,w)).sqrt()
    if radial>arb(6)/128:return 1.e10
    ni=point.get('_inverse')
    if ni is None:
        ni=[[ball(sp.Rational(a)) for a in row] for row in point['inverse']]
        point['_inverse']=ni
    dx=[arb(l).union(arb(h))-ball(sp.Rational(s)) for l,h,s in zip(lo[4:],hi[4:],point['shear'])]
    eta2=arb(0)
    for i in range(5):
        for j in range(i+1,5):
            x=sum((v*ni[b][j] for v,(a,b) in zip(dx,model.pairs) if a==i),arb(0))
            eta2+=(w[i]-w[j]).exp()*abs(x).upper()**2
    eta=eta2.sqrt()
    if not eta<arb(1)/2:return 1.e10
    return bounds(radial+arb(2).sqrt()*eta/(1-eta))[1]
