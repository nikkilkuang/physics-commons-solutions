"""Necessary conditions in the common coordinates of two rank-five perfect cones."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import json
from math import gcd
from time import perf_counter

import numpy as np
import sympy as sp
from flint import fmpz_mat
from scipy.optimize import linprog

from certify import all_vectors
from flat_support import DATA
from simultaneous_charts import FLOOR,lift


UP=np.triu_indices(5)
MULT=1+(UP[0]!=UP[1]).astype(int)
POW=2**22


@lru_cache(None)
def base(name):
    P=sp.Matrix(json.loads((DATA/'perfect_shells.json').read_text())[name]['matrix']).applyfunc(sp.Rational)
    g,d=lift(P)
    V=all_vectors(P*d,d);ns=set()
    for rows in combinations(V,4):
        R=np.stack(rows);z=[]
        for j in range(5):
            sub=np.delete(R,j,axis=1)
            z.append((-1)**j*int(fmpz_mat(sub.tolist()).det()))
        div=gcd(*z)
        if div:
            v=tuple(a//div for a in z);ns.add(max(v,tuple(-k for k in v)))
    inv=P.inv();ng,dd=lift(inv);test=all_vectors(inv*dd,12*dd)
    return g,d,V,np.array(sorted(ns),np.int64),test


def raw_mats(ray):
    return ray[:,:,None]*ray[:,None,:]


def packed(m):
    return m[...,UP[0],UP[1]]*MULT


def primal_setup(names,W):
    g,den,V,_,z=base(names[0]);T,d,U,M,_=base(names[1])
    R=raw_mats(V);N=raw_mats(M@W);nd=np.einsum('kij,ij->k',N,g)
    assert int(abs(M).max())*int(abs(W).max())*5<2**20 and nd.min()>0
    return R,N,nd,den,g,T,d,z


def directed_trace_rows(I,T,denQ):
    """Rationalized variational lower support for the reciprocal trace."""
    # The candidate inverse test is integer divided by POW.
    J=np.rint(I*POW).astype(np.int64)
    U=J.astype(float)/POW;Qm=T.astype(float)/denQ
    return U@Qm@U, float(25/FLOOR)-2*np.trace(U@Qm), J


def run_case(names,W,rounds):
    R,N,nd,den,g,T,d,z=primal_setup(names,W);Qrel=W.T@T@W
    R0=R[:,UP[0],UP[1]];N0=N[:,UP[0],UP[1]]*den/nd[:,None]
    P=g/den
    # Every simplex has trace one against P. Drop one redundant equality,
    # retaining fourteen coordinate equalities and both normalizations.
    n=len(R);k=len(N);A=np.zeros((16,n+k+1));A[0,:n]=1;A[1,n:n+k]=1
    A[2:,:n]=R0[:,1:].T;A[2:,n:n+k]=-N0[:,1:].T
    b=np.r_[1.,1.,np.zeros(14)]
    signs=packed(raw_mats(z));norms=signs@R0.T
    raw=[];kind=[];ids=set()
    def add(matrix,constant,label):
        v=packed(matrix)+constant*packed(P);size=max(1.,np.abs(v@R0.T).max())
        raw.append(v/size);kind.append((label,size))
    def add_z(i):
        if i not in ids:ids.add(i);add(raw_mats(z[[i]])[0],-float(FLOOR/5),['z',int(i)])
    for i in np.argsort(norms.mean(axis=1))[:16]:add_z(int(i))
    # The scalar reference with trace one is P^{-1}/5.
    M,t,J=directed_trace_rows(5*P,Qrel,d);add(M,t,['T',J.tolist()])
    eq=np.r_[np.zeros(n+k),-1.]
    it=0;result=None
    for it in range(rounds):
        L=np.stack(raw);vs=L@R0.T
        acc=np.zeros((len(L),n+k+1));acc[:,:n]=-vs;acc[:,-1]=1
        res=linprog(eq,A_ub=acc,b_ub=np.zeros(len(L)),A_eq=A,b_eq=b,
                    bounds=[(0,None)]*(n+k)+[(None,None)],method='highs')
        if not res.success:
            return dict(status='empty_hulls' if res.status==2 else 'error',diagnostic=res.message)
        val=float(res.x[-1]);x=np.einsum('k,kij->ij',res.x[:n],R)
        if val< -1.e-7:
            # Recover a certificate on both vertex sets. Only the sign check
            # on the integer coefficients, recorded separately, is authoritative.
            wt=-res.ineqlin.marginals
            # For a primal minimization: c-G^T v-E^T w>=0. Hence on R,
            # sum(wt L)+E^T w<=0. The shared-coordinate multiplier enters
            # with + on R and - on N.
            K=np.r_[0.,res.eqlin.marginals[2:]]
            scale=2**48
            weights=[(kind[i][0],int(np.rint(scale*wt[i]/kind[i][1]))) for i in range(len(kind)) if wt[i]>1.e-14]
            H=np.rint(scale*K).astype(np.int64)
            cert=dict(mult=weights,linear=H.tolist())
            return dict(status='excluded',margin=val,iterations=it+1,certificate=cert)
        e,U=np.linalg.eigh(x);I=(U/np.maximum(e,1.e-4))@U.T
        M,t,J=directed_trace_rows(I,Qrel,d)
        new=False
        lhs=norms@res.x[:n]
        for i in np.argsort(lhs)[:5]:
            if lhs[i]<float(FLOOR/5)-1.e-8 and i not in ids:add_z(int(i));new=True
        if np.sum(M*x)+t< -1.e-6:
            add(M,t,['T',J.tolist()]);new=True
        if not new:
            return dict(status='relaxed',iterations=it+1,margin=val,metric=x.tolist())
    return dict(status='limit',iterations=it+1,margin=val,metric=x.tolist())


def each(task):
    names,i,W,rounds=task
    W=np.array(W,np.int64)
    z=[]
    for n,t in [(names,W),(names[::-1],W.T)]:
        r=run_case(n,t,rounds);z.append(r)
        if r['status'] in ('excluded','empty_hulls'):break
    return i,z


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('pair',nargs=2);ap.add_argument('--start',type=int,default=0)
    ap.add_argument('--count',type=int);ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--rounds',type=int,default=32)
    opt=ap.parse_args();folder=DATA/'simultaneous';tag='_'.join(opt.pair)
    data=json.loads((folder/(tag+'_1521-1024.json')).read_text())
    d=folder/(tag+'_intersection');d.mkdir(exist_ok=True);ts=perf_counter()
    rows=data['survivors'];stop=len(rows) if opt.count is None else opt.start+opt.count
    work=[(opt.pair,i,row['basis'],opt.rounds) for i,row in enumerate(rows) if opt.start<=i<stop and not (d/f'{i}.json').exists()]
    with ProcessPoolExecutor(opt.jobs) as pool:
        for f in as_completed([pool.submit(each,t) for t in work]):
            i,z=f.result();dst=d/f'{i}.json';tmp=dst.with_suffix('.part');tmp.write_text(json.dumps(z,separators=(',',':'))+'\n');tmp.replace(dst)
    from collections import Counter
    print(tag,len(work),Counter(tuple(r['status'] for r in json.loads(f.read_text())) for f in d.glob('*.json')),perf_counter()-ts,flush=True)
