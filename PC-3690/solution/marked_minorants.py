"""Fit nonnegative convex piecewise-linear minorants of the four heat residuals."""
import argparse
import json
from math import pi

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from marked_convex_heat import OUT, base, signed_jets
from marked_heat_trial import FOLDER, norms


def reference_samples(area, inflation, grid):
    raw=np.load(FOLDER/'charges.npz')
    templates=json.loads((FOLDER/'packets.json').read_text())
    result=[{} for _ in range(4)]
    for k,t in enumerate(templates):
        c=np.asarray(t['point'])
        z=np.r_[np.exp(np.r_[c[:4],-c[:4].sum()]),c[4:]]
        a,b=raw['offsets'][k:k+2]
        for slot,_,_,r,w in norms(z,z,raw['rows'][a:b]):
            p=1+slot//2
            pick=r<=(2*area if p==1 else area)
            rr=inflation*r[pick];ww=w[pick]/len(templates)
            for i in np.unique(np.floor(rr*grid).astype(int)):
                use=np.floor(rr*grid).astype(int)==i
                bin=result[slot].setdefault(int(i),[0.,0.])
                bin[0]+=ww[use].sum()
                bin[1]+=rr[use]@ww[use]
    return [[(float(m/w),float(w)) for i,(w,m) in sorted(s.items()) if m/w>=1.] for s in result]


def fit(obj,n,area,inflation,grid):
    measures=reference_samples(area,inflation,grid)
    na=2*(n+1)
    nv=na+2*sum(map(len,measures))
    objective=np.zeros(nv);sets=[];vals=[]
    offset=na
    for s,charges in enumerate(measures):
        p=1+s//2
        x=np.unique(np.r_[p*pi,np.arange(p*pi,55,.022),np.linspace(55,100,220),np.geomspace(101,2000,115)])
        m,phi,rhs=signed_jets(x,n,s,obj)
        objective[:na]=rhs
        mat=m[0];rad=phi[0]
        norm=np.maximum(1.e-9,np.max(np.abs(mat),axis=1))
        # Extra positive headroom for finite gaps between sampling points.
        required=.001/(1+x)+3.e-10*norm
        sets.append(sparse.hstack([sparse.csr_matrix(mat/norm[:,None]),sparse.csr_matrix((len(x),nv-na))]))
        vals.append((rad-required)/norm)
        end=2*area*inflation+.75 if p==1 else area*inflation+.45
        t=np.unique(np.r_[np.arange(1.,end,.018),[end],np.array([v for v,w in charges])])
        m,phi,_=signed_jets(p*pi*t,n,s,obj)
        factor=np.exp(-p*pi*t)/t**(p-1)
        normal=np.maximum(1.e-7,phi[0]*factor)
        M=m[0]*factor[:,None]/normal[:,None]
        f=phi[0]*factor/normal
        for r,w in charges:
            objective[offset]=w
            # Variables are the affine value at r and its nonnegative slope magnitude.
            extras=sparse.coo_matrix((np.r_[1/normal,(r-t)/normal],
                (np.tile(np.arange(len(t)),2),np.repeat([offset-na,offset+1-na],len(t)))),
                shape=(len(t),nv-na)).tocsr()
            sets.append(sparse.hstack([sparse.csr_matrix(M),extras]));vals.append(f-1.e-5)
            # Make the candidate nonpositive above the tested physical interval.
            v=sparse.coo_matrix(([1.,r-end],([0,0],[offset,offset+1])),shape=(1,nv))
            sets.append(v);vals.append(np.zeros(1))
            offset+=2
    assert offset==nv
    result=linprog(-objective,A_ub=sparse.vstack(sets,format='csr'),b_ub=np.concatenate(vals),
                 bounds=[(None,None)]*na+[(0,None)]*(nv-na),method='highs',
                 options=dict(primal_feasibility_tolerance=2.e-9,dual_feasibility_tolerance=2.e-9))
    if not result.success:
        print(obj,n,result.message,flush=True);return
    coeff=result.x[:na];offset=na
    lines=[]
    for s,charges in enumerate(measures):
        row=[]
        for r,w in charges:
            y,b=result.x[offset:offset+2];offset+=2
            row.append([r,w,float(y),float(b)])
        lines.append(row)
    z=dict(objective=obj,degree=n,area=area,inflation=inflation,grid=grid,
           coefficients=coeff.tolist(),constant=base(obj)+rhs@coeff,
           score=base(obj)-result.fun,lines=lines)
    target=OUT/'minorants'
    target.mkdir(exist_ok=True,parents=True)
    f=target/f'{obj}_{n}_c{area:.1f}_p{inflation:.2f}_g{grid}.json'
    f.write_text(json.dumps(z,indent=1)+'\n')
    print(f.name,z['constant'],z['score'],list(map(len,lines)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--degree',type=int,nargs='+',default=[7,11])
    p.add_argument('--objective',nargs='+',default=['Wilson','E3'])
    p.add_argument('--area',type=float,default=2.7)
    p.add_argument('--inflation',type=float,nargs='+',default=[1.07])
    p.add_argument('--grid',type=int,default=5)
    a=p.parse_args()
    for o in a.objective:
        for n in a.degree:
            for w in a.inflation:fit(o,n,a.area,w,a.grid)
