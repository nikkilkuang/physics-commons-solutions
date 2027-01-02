"""Enumerate the simultaneous perfect references for a putative rank-five minimum."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb, ctx, fmpz_mat
from numba import njit

from ambient import bounds
from certify import all_vectors, lattices
from flat_support import DATA
from lines import ball
from relative_charts import actions, canonical, determinant, trace_cap
from relative_extension import position


FLOOR = Fraction(39, 32)**2
PAIRS6 = list(combinations(range(6), 2))


def lift(m):
    den = int(sp.ilcm(1, *[sp.denom(x) for x in m]))
    return np.array(m*den, dtype=np.int64), den


def lines_action(name, base, vectors):
    """Target Euclidean signed permutations, acting on unoriented integral vectors."""
    n = base.rows
    mat = np.array(base, dtype=np.int64)
    w = vectors@mat.T
    def key(v):
        k = np.flatnonzero(v)[0]
        return tuple((v if v[k]>0 else -v).tolist())
    ids = {key(v):k for k,v in enumerate(w)}
    assert len(ids)==len(vectors)
    signs = list(product((1,-1),repeat=4)) if name=='D5' else [()]
    out=[]
    for perm in permutations(range(n)):
        for s in signs:
            ws=w[:,perm]
            if s: ws=ws*np.array((1,)+s)
            out.append([ids[key(v)] for v in ws])
    return np.array(out,np.int32)


def candidate_sets(V, norm, action, trace_limit):
    """The next ray is least in the orbit under the pointwise stabilizer of the prefix."""
    count=[0]*6
    parity = (V%2)@np.array([1,2,4,8,16], np.int64)
    by_parity=[np.flatnonzero(parity==k) for k in range(32)]
    def visit(prefix,group,used,p):
        depth=len(prefix);count[depth]+=1
        lo=prefix[-1]+1 if prefix else 0
        cap=(trace_limit-used)//(5-depth)
        hi=int(np.searchsorted(norm,cap,side='right'))
        if depth==4:
            vv=by_parity[p];choices=vv[np.searchsorted(vv,lo):np.searchsorted(vv,hi)]
        else:
            choices=range(lo,hi)
        if group.shape[0]>1:
            least=np.min(group[:,lo:hi],axis=0)
        for k in choices:
            if group.shape[0]>1 and least[k-lo]<k:continue
            seq=prefix+[int(k)]
            if depth==4:
                if abs(determinant(V[seq]))==2:
                    count[5]+=1
                    yield seq
                continue
            reps=group if group.shape[0]==1 else group[group[:,k]==k]
            yield from visit(seq,reps,used+int(norm[k]),p^int(parity[k]))
    return visit([],action,0,0),count


@lru_cache(None)
def nuclear(poly,den):
    x=sp.Symbol('x');p=sp.Poly.from_list(list(reversed(poly)),gens=x)
    cuts=p.intervals(eps=sp.Rational(1,2**55))
    roots=[(ball(a).union(ball(b))/den).sqrt() for (a,b),c in cuts for _ in range(c)]
    assert len(roots)==5 and all(v>0 for v in roots)
    z=sum(roots,arb(0))
    return [bounds(z),bounds(25/z**2)]


@njit(cache=True)
def extension_keys(G,maxsum,perm,signs):
    ans=[]
    for t in range(len(signs)):
        s=signs[t];ds=np.empty(15,np.int64);inc=np.zeros(6,np.int64)
        k=0
        for i in range(5):
            ds[k]=G[i,i];inc[0]+=ds[k];inc[i+1]+=ds[k];k+=1
        for i in range(5):
            for j in range(i+1,5):
                ds[k]=G[i,i]+G[j,j]-2*s[i]*s[j]*G[i,j]
                inc[i+1]+=ds[k];inc[j+1]+=ds[k];k+=1
        if ds.sum()<=maxsum and inc[0]==inc.min():
            ans.append((t,position(ds,perm)))
    return ans


def census(source,target,threshold):
    shells=json.loads((DATA/'perfect_shells.json').read_text())
    P,Q=[sp.Matrix(shells[k]['matrix']).applyfunc(sp.Rational) for k in (source,target)]
    ip,dp=lift(P);g,dq=lift(Q)
    B=lattices()
    cap=trace_cap(Fraction(P.det()),Fraction(Q.det()),threshold)
    if source=='D5':
        trace_limit=int(Fraction(cap)*2*dq)
        template=B['D5'].T
        axis,perm,signs=actions()
    else:
        maxsum=int(Fraction(cap)*8*dq)
        trace_limit=maxsum//3
        template=B['A5plus2'].T*B['A5']/3
        perm=np.array([[PAIRS6.index(tuple(sorted((t[i],t[j])))) for i,j in PAIRS6] for t in permutations(range(6))],np.int64)
        signs=np.array([v+(1,) for v in product((-1,1),repeat=4)],np.int64)
    assert abs(template.det())==2
    tnum,td=lift(template.inv());assert td==2
    V=all_vectors(Q*dq,trace_limit-4*dq)
    norm=((V@g)*V).sum(axis=1)
    order=np.lexsort(tuple(V[:,i] for i in reversed(range(5)))+(norm,))
    V=V[order];norm=norm[order]
    assert int(np.max(abs(V)))<32 and int(np.max(abs(g)))<128
    A=lines_action(target,B[target],V)
    print('rays, actions, trace cap',source,target,len(V),len(A),trace_limit,flush=True)
    sets,counts=candidate_sets(V,norm,A,trace_limit)
    keys=set();kept=[];freq={}
    for ind in sets:
        cols=V[ind]
        if source=='D5':
            R=cols@g@cols.T
            arr=R[axis[:,0],axis[:,1]]
            group=[(cols,canonical(arr,perm,signs))]
        else:
            group=[(cols*signs[k,:,None],key) for k,key in extension_keys(cols@g@cols.T,maxsum,perm,signs)]
        for vectors,key in group:
            key=tuple(map(int,key))
            if key in keys:continue
            keys.add(key)
            w=vectors.T@tnum;assert not np.any(w%td);w=w//td
            assert abs(determinant(w))==1 and max(abs(w).flat)<256
            check=ip@w.T@g@w
            assert 625*int(abs(ip).max())*int(abs(w).max())**2*int(abs(g).max())<2**56
            poly=tuple(map(int,fmpz_mat(check.tolist()).charpoly().coeffs()))
            sr,pu=nuclear(poly,dp*dq)
            freq[poly]=freq.get(poly,0)+1
            if Fraction(pu[1])<threshold:continue
            kept.append(dict(key=key,basis=w.tolist(),singular_trace=sr,product_bound=pu))
    print('sets, types, spectra, kept',counts,len(keys),len(freq),len(kept),flush=True)
    return dict(pair=[source,target],threshold=str(threshold),trace_cap=cap,numerator_limit=trace_limit,
                rays=len(V),actions=len(A),augmentation_counts=counts,raw_types=len(keys),spectra=len(freq),
                survivors=sorted(kept,key=lambda x:x['key']))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source',choices=['D5','A5plus2']);ap.add_argument('target',choices=['D5','A5plus2'])
    ap.add_argument('--threshold',default=str(FLOOR));opt=ap.parse_args();ctx.prec=164
    out=DATA/'simultaneous';out.mkdir(exist_ok=True)
    ts=perf_counter();r=census(opt.source,opt.target,Fraction(opt.threshold));r['seconds']=perf_counter()-ts
    dest=out/('_'.join(r['pair'])+'_'+r['threshold'].replace('/','-')+'.json')
    dest.write_text(json.dumps(r,separators=(',',':'))+'\n')
