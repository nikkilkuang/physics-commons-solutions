"""Exact rational binary factors and integral orbits for the other three-dimensional loci."""
import json
from itertools import product
from functools import reduce
from math import gcd

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import hermite_normal_form

from lines import DATA
from flat_support import saturated_basis
from certify import integer_multiple


def remaining():
    flats={r['id'] for r in json.loads((DATA/'higher_flats.json').read_text())}
    split=json.loads((DATA/'split_classes.json').read_text())
    return [r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==3
            and r['id'] not in flats and r['id'] not in split]


def projectors(row):
    c=sp.Matrix(row['base']);fs=[sp.Matrix(a) for a in row['forms']]
    a=[c.inv()*f for f in fs];n=len(a)
    def lin(v):return sum((t*m for t,m in zip(v,a)),sp.zeros(5))
    comm=sp.Matrix.hstack(*(sp.Matrix.vstack(*((v*w-w*v).reshape(25,1) for w in a)) for v in a))
    null=comm.nullspace();assert len(null)==2
    z=next(v for w in null if len((v:=lin(w)).eigenvals())==2)
    for v in z.eigenvals():
        other=next(t for t in z.eigenvals() if t!=v)
        p=(z-other*sp.eye(5))/(v-other);s=p.rank()
        if all(m*p==sp.trace(m*p)*p/s for m in a):break
    else:raise ArithmeticError('scalar summand')
    assert s in (1,3);r=(5-s)//2;E=sp.eye(5)-p
    b=sp.Matrix.hstack(*E.columnspace());rows=list(b.T.rref()[1])
    bi=b[rows,:].inv()
    trials=[m for m in a]
    for weights in product(range(-2,3),repeat=n):
        trials.append(lin(weights))
    for m in trials:
        op=E*m
        spec=(bi*(op*b)[rows,:]).eigenvals()
        if len(spec)==2 and all(val.is_Rational and mult==r for val,mult in spec.items()):
            u,w=spec.keys();p1=(op-w*E)/(u-w);p2=E-p1
            assert p1**2==p1 and p2**2==p2 and p1*p2==sp.zeros(5)
            break
    else:raise ArithmeticError('two rational copies')
    def integral_image(proj,n):
        k=sp.eye(5)-proj
        # the kernel of k^t k is im(proj); rows for saturated_basis are symmetric.
        return saturated_basis(k.T*k,n)
    bs=integral_image(p,s);b1=integral_image(p1,r)
    b2=next(v for m in a if (v:=p2*m*b1).rank()==r)
    b2=integer_multiple(b2)
    k0=integer_multiple(bs.T*c*bs);kr=integer_multiple(b1.T*c*b1)
    q=sp.Matrix.hstack(bs,b1,b2)
    coeff=[]
    for f in fs:
        v=q.T*f*q;af=v[0,0]/k0[0,0];x=v[s,s]/kr[0,0];y=v[s,s+r]/kr[0,0];z=v[s+r,s+r]/kr[0,0]
        assert v==sp.diag(af*k0,sp.kronecker_product(sp.Matrix([[x,y],[y,z]]),kr))
        coeff.append([af,x,y,z])
    assert sp.Matrix(coeff).rank()==4 and q.det()!=0
    lattice=integer_multiple(q.inv())
    return s,r,k0,kr,lattice


def orbit(s,r,lattice):
    I=sp.eye(s)
    gens=[sp.diag(I,sp.kronecker_product(g,sp.eye(r))) for g in
          (sp.Matrix([[0,-1],[1,0]]),sp.Matrix([[1,1],[0,1]]))]
    assert all(z.is_Integer for z in lattice)
    first=hermite_normal_form(sp.Matrix([[int(x) for x in row] for row in lattice.tolist()]))
    mats=[first];seen={tuple(first):0}
    transitions=[]
    for h in mats:
        edges=[]
        for g in gens:
            v=hermite_normal_form(g*h)
            if tuple(v) not in seen:
                seen[tuple(v)]=len(mats);mats.append(v)
            edges.append(seen[tuple(v)])
        transitions.append(edges)
        if len(mats)>20000:raise ArithmeticError(('orbit size',len(mats)))
    return mats,transitions


def entries(m):return [[int(x) for x in row] for row in m.tolist()]


if __name__=='__main__':
    data=[]
    for row in remaining():
        s,r,k0,kr,lattice=projectors(row);mats,edges=orbit(s,r,lattice)
        data.append(dict(id=row['id'],scalar=s,copies=r,K0=entries(k0),K=entries(kr),
                         lattice=entries(lattice),orbit=list(map(entries,mats)),transitions=edges))
        print(row['id'],s,r,lattice.det(),len(mats),flush=True)
    (DATA/'binary_factors.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
