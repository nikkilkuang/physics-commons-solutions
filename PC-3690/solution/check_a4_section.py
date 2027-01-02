"""Rational bounds and an independent block-matrix check on the minimal A4 section."""
from fractions import Fraction as Q
from itertools import combinations, product
import json
from pathlib import Path
import numpy as np
import sympy as sp

from flat_support import DATA


def catalogue_sections():
    from cone_marks import chart
    report=json.loads((DATA/'minimal_faces'/'atlas_check_10.json').read_text())
    target={tuple(z) for z in np.eye(4,dtype=int)}
    simple=np.eye(4,dtype=int)
    target.update(tuple(simple[i]-simple[j]) for i,j in combinations(range(4),2))
    standard=target|{tuple(-np.array(t)) for t in target}
    out=[]
    for name,mask,n,r in report['deficient']:
        assert (n,r)==(10,4)
        _,_,_,directions=chart(name)
        selected=directions[[i for i in range(len(directions)) if (mask>>i)&1]]
        found=False
        for ix in combinations(range(n),4):
            old=sp.Matrix(selected[list(ix)].tolist())
            if old.rank()!=4:continue
            _,pivot=old.rref()
            Q=sp.Matrix(selected.tolist())[:,list(pivot)]*old[:,list(pivot)].inv()
            if Q*old!=sp.Matrix(selected.tolist()):continue
            for signs in product((1,-1),repeat=3):
                D=sp.diag(1,*signs)
                forms={tuple(row) for row in (Q*D).tolist()}
                if len(forms)==10 and forms|{tuple(-x for x in row) for row in forms}==standard:
                    found=True
                    out.append(dict(type=name,mask=mask,basis=(D*old).tolist(),coordinates=(Q*D).tolist()))
                    break
            if found:break
        assert found
    return json.loads(json.dumps(out,default=int))


def verify():
    a=Q(39,32);qlo=Q(281,200);b=Q(11313,8000)
    assert qlo**4<Q(16,5)*a and b**4<4
    assert Q(4,5)*(a-Q(8,5)/qlo)>Q(1,16)
    l=Q(37,40);h=Q(15,16)
    assert (qlo/l)**5>8 and (b/h)**5<8
    var=5*(Q(2,5)-Q(1,4))*(Q(3,4)-Q(2,5))
    assert var==Q(21,80)
    base=4*(l+1/l)+l**4+l**-4-10
    shear=Q(5,2)*(h+h**4)*var/2
    assert base+shear<Q(19,25)

    A=sp.eye(4).col_join(-sp.ones(1,4))
    M=A.T*A/2
    assert M.det()==sp.Rational(5,16)
    for w in [sp.eye(4)[:,i] for i in range(4)]+[-sp.ones(4,1)]:
        assert (w.T*M.inv()*w)[0]==sp.Rational(8,5)
    d=sp.Matrix([1,1,0,0,0]);B=A.row_join(d)
    assert abs(B.det())==2 and sum(d)==2
    z=d-sp.ones(5,1)*sp.Rational(2,5)
    assert (d-z).dot(d-z)==sp.Rational(4,5)
    x0=z[:4,:];assert A*x0==z
    U=sp.eye(5);U[:4,4]=x0
    assert B.T*B/2==U.T*sp.diag(M,sp.Rational(2,5))*U

    rng=np.random.default_rng(369048)
    max_error=0.;trials=0
    for n in [2,3]:
        for _ in range(64):
            t=np.full(5,n/5.)
            p=rng.normal(size=5);p-=p.mean()
            p*=rng.uniform(0,.14)/max(abs(p).max(),1.e-15);t+=p
            q=rng.uniform(float(qlo),float(b));q0=8.**.2
            k=np.array([1.]*n+[0.]*(5-n));x=(t-k)[:4];xc=(np.full(5,n/5.)-k)[:4]
            def gram(s,v):
                D=np.zeros((5,5));D[:4,:4]=s*np.array(M,float);D[4,4]=16/(5*s**4)
                N=np.eye(5);N[:4,4]=v;return N.T@D@N
            H=gram(q,x);C=gram(q0,xc)
            actual=np.trace(np.linalg.solve(H,C))+np.trace(np.linalg.solve(C,H))-10
            u=q/q0
            other=4*(u+1/u)+u**4+u**-4-10+5/4*(u+u**4)*np.sum(p*p)
            max_error=max(max_error,abs(actual-other));trials+=1
    assert max_error<2.e-13
    return dict(q_lower=str(qlo),phase_lower='1/4',physical_squared_displacement=str(var/2),
                shape_upper=str(base+shear),shape_upper_decimal=float(base+shear),
                tested_blocks=trials,maximum_block_error=max_error,deficient_sections=catalogue_sections())


if __name__=='__main__':
    out=verify()
    (DATA/'minimal_faces'/'a4_section.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
