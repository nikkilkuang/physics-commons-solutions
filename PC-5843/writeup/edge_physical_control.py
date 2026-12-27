from fractions import Fraction

import mpmath as mp
import sympy as sp
from sympy.polys.matrices import DomainMatrix

from check_fixed_moduli_strength import A,spectral_polynomial,triples
from check_nonlinear_stu_seed import nonlinear_equations,physical_rows
from stu_quadratic_exact import enclosure,full_rows


def control():
    t=triples[-1]
    n,j=41,40
    factor=max((p for p,m in spectral_polynomial(t,j,n).factor_list()[1]),key=lambda x:x.degree())
    field=sp.QQ.alg_field_from_poly(factor,"size",root_index=0)
    a=field.unit
    centered=[(field.one-a)*field.convert(u-sp.Rational(1,3))/2 for u in t]
    zero=[field.zero]*3
    basis=[[field.one if i==k else field.zero for i in range(3)] for k in range(3)]
    def rows(n,j,seed,correction):
        return full_rows(n,j,seed,correction,domain=field,spin=a,centered=centered)
    def solve(matrix,rhs):
        m=len(rhs)
        raw=DomainMatrix(matrix,(m,m),field).inv()*DomainMatrix([[v] for v in rhs],(m,1),field)
        return [row[0] for row in raw.to_list()]
    lin=list(map(list,zip(*(rows(n,j,e,zero)[1] for e in basis))))
    seed=[field.one,*solve([r[1:] for r in lin[1:]],[-r[0] for r in lin[1:]])]
    background,first,forcing=rows(n,j,seed,zero)
    assert background==first==zero and forcing!=zero
    higher=list(map(list,zip(*(rows(2*n,2*j,e,zero)[1] for e in basis))))
    correction=solve(higher,[-v for v in forcing])
    assert rows(n,j,seed,correction)==[zero,zero,zero]
    poly=factor.clear_denoms(convert=True)[1].primitive()[1]
    def evaluate(point):
        value=Fraction(0)
        for c in poly.all_coeffs():
            value=value*point+int(c)
        return value
    lo,hi=Fraction(952376,10**6),Fraction(952377,10**6)
    for _ in range(320):
        mid=(lo+hi)/2
        if evaluate(mid)*evaluate(lo)>0:
            lo=mid
        else:
            hi=mid
    mp.mp.dps=100
    def mpf(f):
        return mp.mpf(f.numerator)/f.denominator
    size=mpf((lo+hi)/2)
    c=[(1-size)*(mp.mpf(int(u.p))/int(u.q)-mp.mpf(1)/3)/2 for u in t]
    def values(elements):
        out=[]
        for v in elements:
            l,h=enclosure(v,lo,hi)
            assert h-l<Fraction(1,10**55)
            out.append(mpf((l+h)/2))
        return out
    exact_correction=values(correction+[-correction[1]-correction[2]])
    f,basis=physical_rows(size,c,n,j)
    x=mp.lu_solve(f[1:,1:],-f[1:,0])
    first=[mp.mpf(1),*list(basis*x)]
    assert mp.norm(f*mp.matrix([1,*x]))<mp.mpf("1e-80")
    assert max(abs(y-z) for y,z in zip(first,values(seed+[-seed[1]-seed[2]])))<mp.mpf("1e-55")
    empty=[mp.mpf(0)]*4
    base=nonlinear_equations(size,c,n,j,first,empty,0)
    def observed(second,step):
        plus=nonlinear_equations(size,c,n,j,first,second,step)
        minus=nonlinear_equations(size,c,n,j,first,second,-step)
        return (plus-minus)/(2*step),(plus+minus-2*base)/(2*step**2)
    first_row,source=observed(empty,mp.mpf("1e-25"))
    _,res=observed(exact_correction,mp.mpf("3e-26"))
    op,basis=physical_rows(size,c,2*n,2*j)
    solved=mp.lu_solve(op,-source)
    numerical=[solved[0],*list(basis*solved[1:,:])]
    discrepancy=max(abs(i-k) for i,k in zip(exact_correction,numerical))
    relative=mp.norm(res)/mp.norm(source)
    assert discrepancy<mp.mpf("1e-35") and relative<mp.mpf("1e-36")
    print("Order 82, highest degree 80, field-equation residuals identically zero in the quintic size field.")
    print("Unit seed correction, metric and three centered potentials:",[mp.nstr(x,17) for x in exact_correction])
    print("Independent coordinate evaluation, relative quadratic residual",mp.nstr(relative,5),
          "and maximum coefficient discrepancy",mp.nstr(discrepancy,5))


if __name__=="__main__":
    control()
