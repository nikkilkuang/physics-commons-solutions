"""Fixed horizon scalar ratios, the degree bound, and certified crossings."""
from itertools import permutations

import numpy as np
import sympy as sp

from check_hopf_stu import gravitational_quartic, polynomial_matrix


A, n, J, R, H = sp.symbols("A n J R H")
v = sp.Symbol("v")
e2, e3 = sp.symbols("e2 e3")
one = sp.S.One
triples = (
    (one/3,one/3,one/3),
    (one/4,one/4,one/2),
    (one/2,one/3,one/6),
)
cell_data = (
    (29,[234090,242512,251223,260234]),
    (43,[234140,242019,243632,250171,251768,260186]),
    (151,[234162,241445,242621,243654,250150,251193,252371,260165]),
)


def determinant(value,ell,order,shape,norm,cubic):
    matte = value**2-shape*order**2/3
    mix = value**2+(1-4*ell)*value-ell
    grav = gravitational_quartic(value,ell,0,shape)-24*norm*ell**2
    return grav*(matte**2-8*norm*order**4/3)+8*mix**2*(norm*matte-4*order**2*cubic)/3


def spectral_polynomial(t,degree,order):
    ell = A*degree*(degree+1)
    centered = [(1-A)*(u-one/3)/2 for u in t]
    return sp.Poly(determinant(ell-order**2,ell,order,1+2*A,
                               sum(x**2 for x in centered),sum(x**3 for x in centered)),A)


def universal_degree():
    ell = A*J
    D = sp.Poly(determinant(ell-n*n,ell,n,1+2*A,(1-A)**2*R,(1-A)**3*H),A)
    assert D.degree()==8 and sp.factor(D.LC()-J**6*(J-2)**2)==0
    dipole = sp.Poly(D.as_expr().subs(J,2),A)
    assert dipole.degree()==7
    tR = one/6-e2/2
    tH = one/36-e2/8+3*e3/8
    assert sp.factor(dipole.LC().subs({R:tR,H:tH})+576*n*n*(e2-e3))==0
    # The uncoupled gravitational part also survives the vanishing top symbol.
    gravity = sp.Poly(gravitational_quartic(2*A-n*n,2*A,0,1+2*A),A)
    assert gravity.degree()==3 and sp.factor(gravity.LC()+32*n*n/3)==0
    # The exchange-odd factor holds along the whole repeated-species ray.
    b = sp.Symbol("b")
    third = 1-2*b
    norm = (1-A)**2*(2*(b-one/3)**2+(third-one/3)**2)/4
    cubes = (1-A)**3*(2*(b-one/3)**3+(third-one/3)**3)/8
    odd = sp.Poly((ell-n*n)**2-(A+(1-A)*third)*n*n,A)
    repeated = sp.Poly(determinant(ell-n*n,ell,n,1+2*A,norm,cubes),A)
    quotient,remainder = sp.div(repeated,odd)
    assert remainder.is_zero and quotient.degree()==6
    # Direct physical ratios to the reference rotational parameters.
    z = sp.Symbol("z")
    qsum = z
    qpair = z*z*e2
    qprod = z**3*e3
    qdisc = 4*qprod*(1+qsum)-qpair**2
    assert sp.factor(qdisc.subs(z,(1-A)/A)
                     -(1-A)**3*(4*e3-(1-A)*e2**2)/A**4)==0
    print("For every scalar ray the size polynomial has top coefficient J^6(J-2)^2. "
          "At J=2 its seventh coefficient is -576 n^2(e2-e3). The repeated sector "
          "splits exactly into degrees six and two.")


def sharpness_controls():
    for t,(prime,starts) in zip(triples,cell_data):
        D = spectral_polynomial(t,80,40).clear_denoms(convert=True)[1].primitive()[1]
        factors = sp.factor_list(D)[1]
        full = max((p for p,_ in factors),key=lambda x:x.degree())
        assert full.degree()==len(starts)
        reduced = sp.Poly(full.as_expr(),A,modulus=prime)
        assert reduced.degree()==full.degree()
        # Rabin's finite field irreducibility test with the Euclidean algorithm.
        reduced = reduced.monic()
        variable = sp.Poly(A,A,modulus=prime)
        frobenius = variable
        for k in range(1,reduced.degree()+1):
            frobenius = (frobenius**prime).rem(reduced)
            if any(k==reduced.degree()//p for p in sp.factorint(reduced.degree())):
                assert sp.gcd(frobenius-variable,reduced).degree()==0
        assert frobenius==variable
        for lo in starts:
            a = sp.Rational(lo,10**6)
            b = sp.Rational(lo+1,10**6)
            assert full.eval(a)*full.eval(b)<0
        # Check all six/eight original signed-frequency blocks using an
        # independent integer-polynomial determinant from the angular matrix.
        for size in (sp.Rational(7,30),sp.Rational(1,4)):
            ell = 6480*size
            g = [size+(1-size)*u for u in t]
            mat = sp.Matrix(polynomial_matrix(g,ell,0,1+2*size))
            value = ell-1600
            actual = (value*sp.eye(8)-mat).det()
            assert actual==spectral_polynomial(t,80,40).eval(size)
        e2_value = sum(t[i]*t[k] for i in range(3) for k in range(i))
        e3_value = sp.prod(t)
        assert 4*e3_value>e2_value**2
    # These rational inequalities control the least root for all three fixtures.
    Alo,Ahi = sp.Rational(234,1000),sp.Rational(235,1000)
    assert Alo+(1-Alo)/6>(one*3/5)**2 and Ahi+(1-Ahi)/2<(one*4/5)**2
    assert 38**2<6480*Alo<6480*Ahi<40**2
    assert -84<6480*Alo-1600 and 6480*Ahi-1600<-77
    shape = 1+2*Ahi
    err = 2*shape+2*Ahi*(one*12/5)/38
    assert err<3
    assert (-one*12/5+2*3*one/5)*40-3>-77
    assert one*77**2/40**2>shape and 81>err+2*shape
    assert (one*9/5)*38+80*Alo>2*err+shape
    print("At n=40, j=80, the degree 4, 6 and 8 physical factors are irreducible "
          "modulo 29, 43 and 151. All 18 isolated roots pass exact rational signs. "
          "The least root in each row passes the nonlinear spectral gap inequalities.")


def root_intervals(t,size,degree):
    """Certify every integer floor of sqrt(L-v) by rational Sturm intervals."""
    g = [size+(1-size)*u for u in t]
    ell = size*degree*(degree+1)
    matrix = sp.Matrix(polynomial_matrix(g,ell,0,1+2*size))
    spectral = matrix.charpoly(v).as_poly()
    intervals = sp.intervals(spectral,eps=one/100000)
    floors = []
    for (lo,hi),multiplicity in intervals:
        lower_floor = sp.floor(sp.sqrt(ell-hi))
        upper_floor = sp.floor(sp.sqrt(ell-lo))
        assert lower_floor==upper_floor
        assert spectral.eval(ell-lower_floor**2)!=0
        floors.extend([int(lower_floor)]*multiplicity)
    assert len(floors)==8
    # Independent floating point diagonalization of the real symmetric form.
    size_f = float(size)
    ell_f = float(ell)
    b = np.sqrt(np.asarray(g,dtype=float))
    sym = np.zeros((8,8))
    sym[0,0],sym[-1,-1] = -1,2*size_f
    sym[1:4,1:4] = np.diag(2*b*b-(1+2*size_f))-np.outer(b,b)
    sym[4:7,4:7] = -np.outer(b,b)
    for i in range(3):
        sym[0,i+1]=sym[i+1,0]=b[i]*np.sqrt(ell_f)
        sym[-1,i+4]=sym[i+4,-1]=b[i]*np.sqrt(ell_f-2*size_f)
    for i,k,l in permutations(range(3)):
        sym[i+1,k+4]=sym[k+4,i+1]=b[l]*np.sqrt(ell_f)
    numerical = np.floor(np.sqrt(ell_f-np.linalg.eigvalsh(sym))).astype(int)
    assert sorted(floors)==sorted(numerical.tolist())
    return sorted(floors)


def crossing_counts():
    for degree,expected in [(80,(16,128)),(160,(32,256)),(320,(64,512))]:
        lo = root_intervals(triples[-1],one*4/25,degree)
        hi = root_intervals(triples[-1],one*9/25,degree)
        answer = (hi[-1]-lo[-1],sum(hi)-sum(lo))
        assert answer==expected
        print("Sphere degree",degree,"has",answer[0],"least-branch crossings and",
              answer[1],"total crossings counted with spectral multiplicity.")
    # On [4/25,9/25], all matrix-derivative and product gap estimates used
    # for these finite examples hold uniformly.
    ell_min = sp.sqrt(80*81*4*one/25)
    assert ell_min>32
    assert one*8+6*sp.sqrt(80*81)<80*81
    size = one*4/25
    for u,lb in zip(triples[-1],[one*75/100,one*66/100,one*54/100]):
        assert size+(1-size)*u>lb**2
    assert one*2*(1+2*9*one/25)+2*(9*one/25)*3/32<4
    assert (one*9/5-4*one/32)**2/(1+3*one/32+4*one/32**2)>1+18*one/25


if __name__=="__main__":
    universal_degree()
    sharpness_controls()
    crossing_counts()
