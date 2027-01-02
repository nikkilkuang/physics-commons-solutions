"""The A-extension/A-extension relative charts at high squared-systole product."""
import argparse
import json
from fractions import Fraction as F
from itertools import combinations,permutations,product
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb,ctx
from numba import njit

from ambient import bounds
from certify import all_vectors,lattices
from flat_support import DATA
from lines import ball
from relative_charts import matches,trace_cap


@njit(cache=True)
def signed_candidates(base,m,signs,maxsum):
    out=[]
    for i in range(len(base)):
        ii=base[i];G=m[ii,:][:,ii]
        for j in range(len(signs)):
            S=signs[j];ds=np.empty(15,np.int64);d=0
            incident=np.zeros(6,np.int64)
            for a in range(5):
                ds[d]=G[a,a];incident[0]+=ds[d];incident[a+1]+=ds[d];d+=1
            for a in range(5):
                for b in range(a+1,5):
                    ds[d]=G[a,a]+G[b,b]-2*S[a]*S[b]*G[a,b]
                    incident[a+1]+=ds[d];incident[b+1]+=ds[d];d+=1
            if ds.sum()<=maxsum and incident[0]==incident.min():out.append((i,j,ds))
    return out


@njit(cache=True)
def position(ds,act):
    best=ds.copy()
    for r in range(len(act)):
        for j in range(15):
            v=ds[act[r,j]]
            if v>best[j]:break
            if v<best[j]:
                for k in range(15):best[k]=ds[act[r,k]]
                break
    return best


def run(th):
    label='A5plus2'
    q=sp.Matrix(json.loads((DATA/'perfect_shells.json').read_text())[label]['matrix']).applyfunc(sp.Rational)
    den=int(sp.ilcm(1,*[v.q for v in q]));g=np.array(q*den,np.int64)
    cap=trace_cap(F(q.det()),F(q.det()),th)
    maxsum=int(F(cap)*8*den);rad=maxsum//3
    if rad<5*den:return [],[0,0]
    V=all_vectors(q*den,rad-4*den)
    assert int(abs(V).max())<100 and 5*5*int(abs(V).max())**2*int(abs(g).max())<2**44
    w=((V@g)*V).sum(axis=1);ord=np.argsort(w,kind='stable');V=V[ord];w=w[ord];m=V@g@V.T
    initial=np.array(matches(w,V,(V%2)@np.array([1,2,4,8,16]),rad),dtype=np.int64).reshape(-1,5)
    signs=np.array([u+(1,) for u in product((-1,1),repeat=4)],np.int64)
    pairs=list(combinations(range(6),2))
    act=np.array([[pairs.index(tuple(sorted((pu[i],pu[j])))) for i,j in pairs] for pu in permutations(range(6))],np.int64)
    # The first five entries in ds are pairs (0,i), followed by the ten remaining pairs.
    final=signed_candidates(initial,m,signs,maxsum)
    raw={};L=lattices();Y0=L[label].T*L['A5']/3
    assert abs(Y0.det())==2
    for i,j,d in final:
        key=tuple(position(d,act))
        if key in raw:continue
        y=sp.Matrix((V[initial[i]]*signs[j,:,None]).T)
        W=y*Y0.inv()
        assert abs(W.det())==1 and all(v.is_Integer for v in W)
        X=W*L[label].T;T=X.T*q*X
        num=np.array(T*den,dtype=np.int64)
        assert int(np.trace(num))*2==3*sum(map(int,d))
        roots=T.charpoly().as_poly().intervals(eps=sp.Rational(1,2**56))
        vals=[(ball(a).union(ball(b))/12).sqrt() for (a,b),c in roots if a>0 for _ in range(c)]
        assert len(vals)==5
        sr=sum(vals,arb(0));up=25/sr**2
        raw[key]=dict(matrix=num.tolist(),den=den,columns=np.array(X.T,int).tolist(),W=np.array(W,int).tolist(),
                      singular_trace=bounds(sr),product_upper=bounds(up)[1],ruled=bool(up<ball(sp.Rational(th))))
    return list(raw.values()),[len(initial),len(final)]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--product',default='1.9');p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=176
    rows,counts=run(F(a.product))
    if a.out:a.out.write_text(json.dumps(dict(product=a.product,counts=counts,rows=rows),separators=(',',':'))+'\n')
    print(counts,len(rows),sum(not v['ruled'] for v in rows),sorted([round(r['product_upper'],6) for r in rows if not r['ruled']],reverse=True),flush=True)
