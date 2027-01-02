"""Check complete Plücker multisets against an independent Gauss enumeration."""
from collections import Counter
import json
from math import isqrt
from time import perf_counter
import numpy as np
import sympy as sp
from flint import arb
from ambient import am
from box_charges import enumerate_box
from certify import all_vectors
from ewald import compound
from interval_value import exact_q,integer_planes
from planespace import DATA,models
from plane_sums import Flat,derivative
from optimize import value_grad,FRAME
from scipy.linalg import block_diag

def canonical(a):
    t=tuple(map(int,a))
    return t if next(x for x in t if x)>0 else tuple(-x for x in t)

def run(c,f,vcut,rcut):
    mat=am(c)/f
    u,terms=enumerate_box(mat,vcut,rcut)
    ci=np.array(c,np.int64);p=sp.Matrix(compound(ci))
    nd=int((rcut*f)**2);nv=int(vcut*f)
    v0=all_vectors(c,min(int(c[i,i]) for i in range(5)))
    amin=int(exact_q(v0,c).min())
    v=all_vectors(c,max(nv,(4*nd+amin**2)//(4*amin),isqrt(4*nd//3)))
    gp=integer_planes(v,ci,nd)
    expected=Counter()
    for q in gp:expected[canonical(q[:10])]+=int(q[10])
    got=Counter()
    qp=terms[1][0]@compound(u).T
    for q,w,n in zip(qp,terms[1][1],exact_q(qp,p)):
        if n<=nd:got[canonical(q)]+=6*int(w)
    assert got==expected
    vv=terms[0][0]@u.T
    assert {canonical(q) for q in vv[exact_q(vv,c)<=nv]}=={canonical(q) for q in v[exact_q(v,c)<=nv]}
    return len(got),sum(got.values())//6

if __name__=='__main__':
    out=[]
    for c,f in [(sp.eye(5),1),(sp.diag(1,2,4,7,9),4),
                (sp.eye(5)+sp.ones(5),2),
                (sp.Matrix([[4,1,0,2,0],[1,3,1,0,0],[0,1,3,1,0],[2,0,1,6,2],[0,0,0,2,5]]),4)]:
        p,n=run(c,f,8,4)
        out.append(dict(gram=c.tolist().__str__(),scale=f,charges=p,all_sublattices=n))
    rs=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==2]
    for idx,x,y in [(0,.13,-.05),(11,-.4,.16),(35,-.35,.27)]:
        flat=Flat(models(rs[idx]))
        z=(x,x,y,y)
        pp=flat.packet(z,13,6)
        g=derivative(flat.table,pp,z)
        d=[]
        for oi,ob in enumerate(['E3','Wilson']):
            def score(x,y):
                h=flat.metric((x,x,y,y))
                return value_grad(np.array([[float(h[i,j].mid()) for j in range(5)] for i in range(5)]),ob,6.5,15)[0]
            step=1e-5
            guess=[(score(x+step,y)-score(x-step,y))/(2*step),(score(x,y+step)-score(x,y-step))/(2*step)]
            d.append(dict(objective=ob,finite_difference=guess,interval=g[oi,:2].tolist()))
            assert all(l-2e-6<=v<=h+2e-6 for v,(l,h) in zip(guess,g[oi,:2]))
        out.append(dict(index=idx,point=[x,y],gradient=d))
    (DATA/'plane_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Plücker and gradient cross-checks completed')
