"""Enumerate nearby A-extension shapes for the rank-five comparison (numerical proposals)."""
from functools import lru_cache
from itertools import product
import numpy as np
from scipy.linalg import eigvalsh

from distance_search import PAIRS,SYMS,ellipsoid


@lru_cache(1)
def classes():
    # At the even integral scale of determinant 162 the Gram matrix is w w^t modulo 3.
    # Diagonals are even, so after fixing w every coordinate step is 3 in the SYMS basis.
    rows=[]
    for w in product((-1,0,1),repeat=5):
        if not any(w) or next(v for v in w if v)<0:continue
        g=np.outer(w,w)
        rows.append([2 if v else 0 for v in w]+[int(g[i,j]) for i,j in PAIRS[5:]])
    return np.array(rows,np.int64)


def around(H,r):
    out=[]
    for d,m in enumerate((H,np.linalg.inv(H))):
        S=162.**.2*m
        C=np.linalg.inv(np.linalg.cholesky(S));phi=(C@SYMS@C.T).reshape(15,25)
        R=np.linalg.cholesky(phi@phi.T).T
        coords=np.r_[np.diag(S)/2,[S[i,j] for i,j in PAIRS[5:]]]
        cut=np.expm1(np.sqrt(.8)*r)/np.sqrt(.8)
        for w in classes():
            zs=ellipsoid(R,(coords-w)/3,cut/3+1.e-9)
            for z in zs:
                A=np.tensordot(3*z+w,SYMS,axes=1)
                if round(np.linalg.det(A))!=162 or np.linalg.eigvalsh(A)[0]<=0:continue
                l=eigvalsh(A,S);rr=np.linalg.norm(np.log(l))
                if rr<=r:
                    A0=A/162.**.2
                    out.append(dict(dual=d,gram=A.tolist(),dist=float(rr),H=np.linalg.inv(A0) if d else A0))
    return out


if __name__=='__main__':
    import json
    from flat_support import DATA
    from dual_peak import integral_match
    import sympy as sp
    from time import perf_counter
    z=json.loads((DATA/'geometry_survey_913690_6000.json').read_text());t=perf_counter()
    for e in z['retained']:
        c=around(np.array(e['H']),.55)
        print(e['seed'],len(c),min(x['dist'] for x in c),{integral_match(sp.Matrix(x['gram']))['lattice'] for x in c},flush=True)
    print(perf_counter()-t)
