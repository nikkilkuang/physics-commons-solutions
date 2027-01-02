"""Exact equivalences between reduced charts from binary units and scalar-block isometries."""
import argparse,json
from functools import lru_cache
from itertools import permutations,product
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from flat_support import DATA


@lru_cache(None)
def aut(raw):
    K=sp.Matrix(raw)
    if K.rows==1:return [sp.eye(1),-sp.eye(1)]
    assert K.rows==2
    return [g for e in product(range(-1,2),repeat=4) if abs((g:=sp.Matrix(2,2,e)).det())==1 and g.T*K*g==K]


def transforms(row):
    blocks=list(map(sp.Matrix,row['blocks']));units=list(map(sp.Matrix,row['units']))
    perms=[p for p in permutations(range(2,len(blocks))) if all(blocks[i]==blocks[j] for i,j in enumerate(p,2))]
    r=blocks[0].rows
    C=sp.Matrix.hstack(*(u.reshape(r*r,1) for u in units))
    for A,B in product(aut(tuple(map(tuple,blocks[0].tolist()))),repeat=2):
        M=[]
        for x in units:
            coeff=list(sp.linsolve((C,(A.inv()*x*B).reshape(r*r,1))))
            if coeff:M.append(sp.Matrix(coeff[0]))
        if len(M)!=len(units):continue
        N=sp.Matrix.hstack(*M)
        if abs(N.det())!=1 or not all(c.is_Integer for c in N):continue
        Q=sp.Matrix(len(units),len(units),lambda i,j:(units[i].inv()*units[j]).trace()/r)
        assert N.T*Q*N==Q
        for perm in perms:
            for tail in product(*[aut(tuple(map(tuple,K.tolist()))) for K in blocks[2:]]):
                perm5=list(range(2*r))
                for j in perm:
                    start=sum(k.rows for k in blocks[:j]);perm5+=list(range(start,start+blocks[j].rows))
                g=sp.diag(A,B,*tail)[:,perm5]
                assert abs(g.det())==1
                yield g,perm,N


def records(dim):
    tag='four' if dim==4 else 'five'
    rows=json.loads((DATA/(tag+'_factors.json')).read_text());res=[]
    for row in rows:
        orb=list(map(sp.Matrix,row['orbit']));keys={tuple(b):i for i,b in enumerate(orb)};done={}
        gs=list(transforms(row))
        for i,b in enumerate(orb):
            if i in done:continue
            for g,perm,N in gs:
                hb=hermite_normal_form(g*b);j=keys.get(tuple(hb))
                if j is None or j in done:continue
                tr=(g*b).inv()*orb[j]
                assert abs(tr.det())==1 and all(c.is_Integer for c in tr) and g*b*tr==orb[j]
                done[j]=dict(representative=i,physical=g.tolist(),integral=tr.tolist(),permutation=perm,shear=N.tolist())
        assert set(done)==set(range(len(orb)))
        res.append([done[j] for j in range(len(orb))])
    (DATA/(tag+'_isometries.json')).write_text(json.dumps(res,separators=(',',':'),default=int)+'\n')
    return res


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,choices=[4,5],default=4);a=p.parse_args()
    for i,r in enumerate(records(a.dim)):print(i,len(r),sorted({z['representative'] for z in r}),flush=True)
