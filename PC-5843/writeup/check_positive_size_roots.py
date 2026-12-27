"""Root location and conjugate tests for fixed STU horizon scalar ratios."""
import numpy as np
import sympy as sp

from check_fixed_moduli_strength import (
    A, J, n, e2, e3, determinant, spectral_polynomial, triples
)
from check_hopf_stu import polynomial_matrix


def symbolic_endpoints():
    ell = A*J
    r = (1-A)**2*(sp.Rational(1,6)-e2/2)
    h = (1-A)**3*(sp.Rational(1,36)-e2/8+3*e3/8)
    first = sp.Poly(determinant(ell-1,ell,1,1+2*A,r,h),A)
    assert first.nth(0)==first.nth(1)==0
    assert sp.factor(first.nth(2)-16*J**2*(e2**2-e3))==0
    j = sp.Symbol("j")
    jj = j*(j+1)
    at_one = determinant(jj-n*n,jj,n,3,0,0)
    multiplicities = (1,3,3,1)
    explicit = sp.prod(((j+s)**2-n**2)**m for s,m in zip((-1,0,1,2),multiplicities))
    assert sp.expand(at_one-explicit)==0
    print("Exact n=1 zero coefficient at A^2 is 16 J^2(e2^2-e3). "
          "At A=1 the four squared exponents have multiplicities 1,3,3,1.")


def counted_roots(poly):
    """Multiplicity at zero and one, and signed real counts on their complement."""
    result = [0]*5
    for f,m in poly.sqf_list()[1]:
        for index, point in [(1,0),(3,1)]:
            if f.eval(point)==0:
                result[index] += m
                f = f.exquo(sp.Poly(A-point,A))
        if f.degree()>0:
            for index, (lo,hi) in enumerate(((-sp.oo,0),(0,1),(1,sp.oo))):
                result[2*index] += m*int(f.count_roots(lo,hi))
    return result


def symmetric(size,t,j):
    jj = j*(j+1)
    g = size+(1-size)*np.array(t,dtype=float)
    b = np.sqrt(g)
    shape = 1+2*size
    matrix = np.zeros((8,8))
    matrix[0,0],matrix[7,7] = -1,2*size
    matrix[1:4,1:4] = np.diag(2*g-shape)-np.outer(b,b)
    matrix[4:7,4:7] = -np.outer(b,b)
    for i in range(3):
        for k in range(3):
            if k!=i:
                matrix[1+i,4+k] = matrix[4+k,1+i] = b[3-i-k]*np.sqrt(size*jj)
        matrix[0,1+i] = matrix[1+i,0] = b[i]*np.sqrt(size*jj)
        matrix[7,4+i] = matrix[4+i,7] = b[i]*np.sqrt(size*(jj-2))
    return size*jj*np.eye(8)-matrix


def check_counts():
    count = 0
    for t in triples+((sp.Rational(1,30),sp.Rational(11,30),sp.Rational(3,5)),):
        for j in [1,2,3,7]:
            at_one = np.linalg.eigvalsh(symmetric(1,t,j))
            shapes = [j-1,j,j,j,j+1,j+1,j+1,j+2]
            assert np.max(np.abs(at_one-np.array(shapes)**2))<3e-12
            for order in sorted({1,2,3,max(j-1,1),j,j+1,j+2,j+3}):
                P = spectral_polynomial(t,j,order)
                actual = counted_roots(P)
                zero = 2*int(order==1)
                below = sum(k>order for k in shapes)-zero
                equal = sum(k==order for k in shapes)
                beyond = 8-int(j==1)-zero-below-equal
                assert actual==[0,zero,below,equal,beyond],(t,j,order,actual)
                assert sum(actual)==P.degree()
                # Compare an independently assembled real matrix on each side
                # of the threshold with a rational polynomial at that point.
                for size in [sp.Rational(7,20),sp.Rational(17,10)]:
                    numeric = np.linalg.eigvalsh(symmetric(float(size),t,j))-order**2
                    expected_positive = sum(x>0 for x in numeric)
                    assert min(abs(numeric))>1e-8
                    g = [size+(1-size)*u for u in t]
                    ell = size*j*(j+1)
                    exact = sp.Matrix(polynomial_matrix(g,ell,0,1+2*size))
                    p = ((ell-order**2)*sp.eye(8)-exact).charpoly().as_poly()
                    positives = sum(mult*f.count_roots(0,sp.oo) for f,mult in p.sqf_list()[1])
                    assert expected_positive==positives
                count += 1
    print(count,"exact Sturm root distributions agree with both inertia endpoints "
          "and two independent interior matrix evaluations per case.")


def mixed_examples():
    j,order=40,41
    starts = [
        (11,[952376,1050432,1103868]),
        (17,[952376,1050320,1050634,1103866]),
        (11,[952376,1050211,1050421,1050634,1103866])
    ]
    for t,(prime,cells) in zip(triples,starts):
        poly=spectral_polynomial(t,j,order)
        factor=max([f for f,m in poly.factor_list()[1]],key=lambda x:x.degree())
        factor=factor.clear_denoms(convert=True)[1].primitive()[1]
        assert factor.degree()==len(cells)
        field_poly=sp.Poly(factor.as_expr(),A,modulus=prime)
        assert field_poly.degree()==factor.degree() and field_poly.is_irreducible
        for cell in cells:
            lo=sp.Rational(cell,10**6)
            hi=lo+sp.Rational(1,10**6)
            assert factor.eval(lo)*factor.eval(hi)<0
        # On the first interval only the highest positive exponent can cross.
        lo,hi=sp.Rational(952376,10**6),sp.Rational(952377,10**6)
        ell_min,ell_max=sp.sqrt(1640*lo),sp.sqrt(1640*hi)
        assert 39<ell_min<ell_max<40
        assert all(lo+(1-lo)*u>sp.Rational(97,100)**2 for u in t)
        assert -120<1640*lo-1681<1640*hi-1681<-119
        err=2*(1+2*hi)+6*hi/ell_min
        assert err<7
        assert (-3+2*sp.Rational(97,100))*40-7>-119
        assert sp.Rational(119**2,41**2)>3
        assert 83>err+6 and 3*sp.Rational(97,100)*39+40*lo>2*err+3
        print("j=40, n=41. Degree",factor.degree(),"irreducible at prime",prime,
              "primitive coefficients",factor.all_coeffs(),"; intervals from",cells)


if __name__=="__main__":
    symbolic_endpoints()
    check_counts()
    mixed_examples()
