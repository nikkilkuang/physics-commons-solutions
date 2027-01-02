"""Exact support-function verification of the reciprocal-cone exclusions."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product,combinations
from math import gcd
import json

import numpy as np
import sympy as sp
from flint import fmpz_mat

from chart_intersection import base,POW
from check_simultaneous_charts import FOLDER,LIMIT,PAIRS,std_gram
from certify import lattices


def primitive(v):
    m=int(sp.ilcm(1,*[sp.denom(t) for t in v]));a=tuple(map(int,m*sp.Matrix(v)));g=gcd(*a)
    if not g:return a
    r=tuple(i//g for i in a);return max(r,tuple(-i for i in r))


@lru_cache(None)
def geometry(name):
    B=lattices()[name]
    if name=='D5':
        directions=[]
        for i,j in PAIRS:
            for s in (-1,1):directions.append(sp.eye(5)[:,i]+s*sp.eye(5)[:,j])
        rows=[primitive(B.inv()*w) for w in directions]
        normals=set()
        for v in product((-1,0,1),repeat=5):
            if not any(v):continue
            x=sp.Matrix(v);rs=[w for w in directions if w.dot(x)==0]
            if len(rs)>=4 and sp.Matrix.hstack(*rs).rank()==4:normals.add(primitive(B.T*x))
    else:
        dirs=[]
        for i,j in combinations(range(6),2):
            v=sp.zeros(6,1);v[i]=v[j]=1;dirs.append(v)
        rows=[primitive((B.T*B).inv()*B.T*(3*w-sp.ones(6,1))) for w in dirs]
        normals=set()
        for c in combinations(dirs,4):
            M=sp.Matrix.hstack(sp.ones(6,1),*c).T
            null=M.nullspace()
            if len(null)==1:normals.add(primitive(B.T*null[0]))
    G=std_gram(name)
    assert all((sp.Matrix(v).T*G*sp.Matrix(v))[0]==1 for v in rows)
    return G,sp.Matrix(rows),sp.Matrix(sorted(normals))


def maxima(A,V,dens=None):
    # flint dot products are exact; the two maximizations may have different denominators.
    scale=int(sp.ilcm(1,*[sp.denom(q) for q in A]))
    M=fmpz_mat([list(map(int,r)) for r in (A*scale).tolist()]);N=fmpz_mat([list(map(int,r)) for r in V.tolist()])
    Y=N*M;ans=[]
    for j in range(N.nrows()):
        v=sum(int(Y[j,i])*int(N[j,i]) for i in range(5))
        ans.append(Q(v,scale)/(1 if dens is None else dens[j]))
    return max(ans)


def verify(names,W,c):
    P,V,_=geometry(names[0]);Qm,_,N=geometry(names[1])
    W=sp.Matrix(W);R=W.T*Qm*W;N=N*W
    native=base(names[0])[-1]
    expr=sp.zeros(5);wtotal=0
    for label,w in c['mult']:
        assert type(w)==int and w>=0
        if label[0]=='z':
            v=sp.Matrix(list(map(int,native[label[1]])));assert v!=sp.zeros(5,1)
            lhs=v*v.T-sp.Rational(LIMIT/5)*P
        else:
            assert label[0]=='T';J=sp.Matrix(label[1])/POW;assert J==J.T
            lhs=J*R*J+(sp.Rational(25/LIMIT)-2*(J*R).trace())*P
        expr+=w*lhs;wtotal+=w
    K=sp.zeros(5)
    # The primary solver stores row-major upper-triangular coefficients.
    for v,(i,j) in zip(c['linear'],[(i,j) for i in range(5) for j in range(i,5)],strict=True):
        K[i,j]=K[j,i]=sp.Rational(v,1 if i==j else 2)
    den=[Q((N[j,:]*P*N[j,:].T)[0]) for j in range(N.rows)]
    high=maxima(expr+K,V)+maxima(-K,N,den)
    return high/max(1,wtotal)


def report(names):
    f='_'.join(names);z=json.loads((FOLDER/(f+'_1521-1024.json')).read_text())
    out={};failed=[];all_bounds=[]
    for i,row in enumerate(z['survivors']):
        records=json.loads((FOLDER/(f+'_intersection')/f'{i}.json').read_text())
        for rev,r in enumerate(records):
            if r['status']!='excluded':continue
            U=row['basis'];betas=verify(names[::-1] if rev else names,np.array(U).T if rev else U,r['certificate'])
            if betas>=0:failed.append([i,str(betas)]);break
            out[str(i)]=dict(reverse=rev,upper=str(betas));all_bounds.append(betas)
    return dict(pair=names,total=len(z['survivors']),excluded=len(out),largest_upper=str(max(all_bounds)),records=out,failed=failed)


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('pair',nargs=2);o=ap.parse_args();z=report(o.pair)
    (FOLDER/('_'.join(o.pair)+'_intersection_audit.json')).write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(z['pair'],z['excluded'],len(z['failed']),float(Q(z['largest_upper'])),flush=True)
