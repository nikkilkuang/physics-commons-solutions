"""Independent integral corner bounds and direct Fourier cubature for D projections."""
import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import numpy as np
import sympy as sy
from flint import arb,ctx

from ambient import bounds
from certify import integer_multiple,lattices
from check_rank_one_torus import Audit,integer_transform,marks
from lines import ball
from rank_one_shapes import OUT


def cube_bounds(A,N,shifts):
    C=np.asarray(A.adjugate(),np.int64)
    indices=np.indices((N,)*4,dtype=np.int32).reshape(4,-1).T
    w=((2*indices+1+N)%(2*N))-N
    assert 16*(3*N+1)**2*int(abs(C).max())<2**58
    unit=np.eye(4,dtype=np.int32)
    bestw=w.copy();best=((w@C)*w).sum(axis=1)
    for u in [*unit,*(-unit)]:
        y=w+u*(2*N)
        d=((y@C)*y).sum(axis=1);choose=d<best
        bestw[choose]=y[choose];best[choose]=d[choose]
    V=bestw@C;corner=best.copy()
    for signs in product((-1,1),repeat=3):
        e=np.array((1,)+signs,np.int64)
        corner=np.maximum(corner,best+2*abs(V@e)+int(e@C@e))
    out=None
    for x in shifts:
        translated=(indices-np.asarray(x))%N
        z=corner[np.ravel_multi_index(translated.T,(N,)*4)].reshape((N,)*4)
        out=z if out is None else np.minimum(out,z)
    return out


def references(index,shape,packet,N):
    row=shape['marks'][0];base=lattices()[row['name']]
    ref=integer_multiple((base.T*base).inv())
    B=sy.Matrix(row['basis']);U=sy.Matrix(row['reduction'])*sy.Matrix(row['congruence']).inv()
    V=B*sy.diag(1,U)
    C=V.T*ref*V
    G=sy.Matrix(packet['gram'])
    assert abs(V.det())==1
    assert integer_multiple(C[1:,1:]-C[1:,:1]*C[:1,1:]/C[0,0])==G
    q0=ball(C[0,0])/ball(ref.det()).root(5)
    orig=C[:1,1:]/C[0,0]
    xx=orig*N
    assert all(t.is_Integer for t in xx)
    shifts=[]
    for T in packet['automorphisms']:
        U=sy.Matrix(T)
        assert abs(U.det())==1 and U.T*G*U==G
        rv=tuple(int(t)%N for t in xx*U)
        if rv not in shifts:shifts.append(rv)
    return q0,shifts


def run(file):
    ctx.prec=144;P=json.loads(file.read_text());i=P['shape'];N=P['N'];K=P['K']
    packet=json.loads((OUT/f'packet_{i}.json').read_text())
    shape=json.loads((OUT/'shapes.json').read_text())[i]
    marks(packet,shape);q0,shifts=references(i,shape,packet,N)
    assert sorted(shifts)==sorted(map(tuple,P['centers']))
    audit=Audit(packet,Fraction(0),N,K)
    upper=cube_bounds(audit.A,N,shifts)
    factor=1/(ball(audit.A.det())**(arb(3)/4)*(2*N)**2)
    rows=[];lo=Fraction(39,32)
    for v in P['cells']:
        l,h=Fraction(v['l']),Fraction(v['h'])
        assert l==lo and h>l;lo=h
        a,b=ball(l)/q0,ball(h)/q0
        def const(x):return x+1/x+4*(x**(arb(1)/4)+x**(-arb(1)/4))
        fixed=max(const(a).upper(),const(b).upper())
        coef=q0**(arb(5)/4)*(b+b.root(4))
        margin=ball(Fraction(P['jlimit']))-fixed
        cut=int((margin/(coef*factor)).lower().floor().unique_fmpz())-1
        assert fixed+cut*coef*factor<ball(Fraction(341,32))
        assert cut==v['threshold'] and str(Fraction(P['jlimit']))=='341/32'
        mask=upper<=cut
        out=[]
        for const0,c in audit.polynomials(l,h,False):
            grid,den,error=integer_transform(c,audit.frequency,N,K,audit.waves)
            # Every one of the 16 corners of every non-distance cube.
            at=np.zeros((N,)*4,dtype=bool)
            for e in product((0,1),repeat=4):
                at|=np.roll(~mask,e,axis=(0,1,2,3))
            smallest=arb(int(grid[at].min()))/den-error
            curvature=arb(0)
            for axis in range(4):
                curvature+=sum((z*int(k)**2 for z,k in zip(c,audit.frequency[:,axis])),arb(0))
            out.append(bounds(const0+smallest-PI2(N)*curvature)[0])
        rows.append(dict(low=out,distance_count=int(mask.sum())))
    assert lo==Fraction(11313,8000)
    M=np.min([c['low'] for c in rows],axis=0).tolist()
    samples=[audit.sample(Fraction(5,4),[Fraction(0)]*4),
             audit.sample(Fraction(11,8),list(map(Fraction,['1/9','-2/7','3/11','1/2'])))]
    result=dict(source=file.name,minimum=M,cells=rows,samples=samples)
    (OUT/('audit_'+file.name)).write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(i,len(rows),M,flush=True)


def PI2(N):
    return arb.pi()**2/(2*N**2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:run(f)
