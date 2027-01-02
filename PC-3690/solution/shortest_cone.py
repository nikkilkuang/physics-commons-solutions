"""Exact upper bounds for the systole product at a prescribed mark in a rank-five chart."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
import argparse,json

import numpy as np
import sympy as sp
from scipy.optimize import linprog

from cone_marks import chart, mark_list, vectors, orbits, canonical
from flat_support import DATA


def make(name,idx):
    p,a,iv,ray=chart(name);w=np.array(mark_list(name)[idx]);u=vectors(p.inv(),8,True)
    good=np.all(a@w==w,axis=1)|np.all(a@w==-w,axis=1)
    left=orbits(ray,a[good]);right=orbits(u,iv[good].transpose(0,2,1))
    rgroups=[ray[ids] for ids in left]
    qrows=[u[ids] for ids in right]
    def charge(g):
        return np.array([((r@g.T)**2).mean() for r in rgroups])
    vals=np.array([charge(g) for g in qrows])
    # Constraints from the marked shortest vector are valid for any real test vector.
    marked=[np.array(g[0]) for g in qrows]
    for it in range(30):
        test=np.array([charge(np.array([v])) for v in marked])
        bill=np.array([(int(w@v))**2 for v in marked])
        # Project the feasible measure onto the mark stabilizer.
        n=len(left);A=np.vstack([np.r_[np.ones(n),0.],np.column_stack([-vals,np.ones(len(qrows))]),np.column_stack([-test,np.zeros(len(test))])])
        b=np.r_[5.,np.zeros(len(qrows)),-bill]
        rs=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=b,bounds=(0,None),method='highs')
        if not rs.success:return dict(chart=name,index=idx,error=rs.message)
        M=sum(z*(g.T@g)/len(g) for z,g in zip(rs.x,rgroups))
        ev,U=np.linalg.eigh(M-np.outer(w,w))
        if ev[0]>=-1.e-7:break
        for e,t in zip(ev,U.T):
            if e>=-1.e-7:break
            v=np.rint(2000*t).astype(np.int64);v//=gcd(*map(int,v));marked.append(v)
    weights=-rs.ineqlin.marginals[1:1+len(qrows)]
    mul=[Q(max(0.,v)).limit_denominator(10**7) for v in weights]
    mul=[v/sum(mul) for v in mul]
    tests=[Q(max(0.,v)).limit_denominator(10**13) for v in -rs.ineqlin.marginals[1+len(qrows):]]
    # Average each retained mark test over the finite stabilizer. Its orbit
    # has fixed squared pairing with w and leaves a function constant on ray orbits.
    rows=[];cost=Q(0)
    for z,g in zip(mul,qrows):
        if z:rows.append((z,g,0))
    for z,v in zip(tests,marked):
        if z:
            orbit=np.array(sorted({canonical(x) for x in iv[good].transpose(0,2,1)@v}))
            assert np.all(abs(orbit@w)==abs(v@w))
            rows.append((z,orbit,1));cost+=z*int(v@w)**2
    co=[sum(z*Q(sum((int(dot)**2 for dot in g@r)),len(g)) for z,g,typ in rows) for r in ray]
    bound=5*max(co)-cost
    return dict(chart=name,index=idx,w=w.tolist(),minimum_reference=str((sp.Matrix(w).T*p*sp.Matrix(w))[0]),
                rows=[dict(weight=str(z),test=typ,vectors=g.tolist()) for z,g,typ in rows],
                upper=str(bound),upper_numeric=float(bound))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DATA/'shortest_cones.json');a=p.parse_args()
    rows=[make(n,j) for n in ('D5','A5plus2') for j in range(len(mark_list(n)))]
    a.out.write_text(json.dumps(rows,separators=(',',':'))+'\n')
    for r in rows:print({k:v for k,v in r.items() if k!='rows'},flush=True)
