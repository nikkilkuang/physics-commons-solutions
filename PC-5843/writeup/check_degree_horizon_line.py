"""Uniform homogeneous angular degree bound and a regular degree-36 STU example."""
from fractions import Fraction
from itertools import combinations
from math import prod

import mpmath as mp
import sympy as sp
from sympy.polys.rings import ring

from check_angular_charge_transfer import intrinsic_angular_charges
from check_hopf_stu import coupled_determinant, polynomial_matrix
from check_page_area import direct_quadrature


def determinant_norms():
    R,X,W=ring("X,W",sp.QQ)
    offsets=[R.zero,R.one/4,R.one/2]
    pairs=[X+u+v for u,v in combinations(offsets,2)]
    products=[a*b for a,b in combinations(pairs,2)]
    H=sum(products)
    den=H-2*W
    Z=prod(pairs)
    constant=polynomial_matrix([0,0,0],0,0,0)
    degrees=[]
    largest=mp.mpf(0)
    for ell,n in ((0,1),(0,2),(1,1),(1,3),(2,1),(5,2),(3,6)):
        angular=ell*(ell+1)*W
        v=angular-n*n*den
        matrix=polynomial_matrix(products,angular,R.zero,H)
        # Multiply all eight rows by den. The constant entries in the polynomial
        # representation must be multiplied as well.
        entries=[[v*int(i==j)-matrix[i][j]-(den-1)*constant[i][j]
                  for j in range(8)] for i in range(8)]
        assert all(2*i+3*j<=4 for row in entries for entry in row for i,j in entry)
        minors={():R.one}
        for size in range(1,9):
            row=size-1
            for cols in combinations(range(8),size):
                minors[cols]=sum(((-1)**(row+k)*entries[row][col]*minors[cols[:k]+cols[k+1:]]
                                 for k,col in enumerate(cols)),R.zero)
        full=minors[tuple(range(8))]
        even,odd=R.zero,R.zero
        for (i,j),coeff in full.items():
            term=coeff*X**i*Z**(j//2)
            if j%2: odd+=term
            else: even+=term
        norm=even*even-Z*odd*odd
        if (ell,n)==(0,1):
            assert norm==R.zero
            continue
        assert norm and norm.degree(X)<=32
        degrees.append(norm.degree(X))
        for pm in (-1,1):
            x=mp.mpf(3)
            pair=[x+t for t in (mp.mpf(1)/4,mp.mpf(1)/2,mp.mpf(3)/4)]
            w=pm*mp.sqrt(mp.fprod(pair))
            U=[w/t for t in pair]
            scale=1/(sum(U)-2)
            g=[u*scale for u in U]
            ang=scale*ell*(ell+1)
            centered=[(gi-sum(g)/3)/2 for gi in g]
            phys=coupled_determinant(ang-n*n,ang,mp.mpf(0),sum(g),centered)
            density=sum(a*b for a,b in combinations(pair,2))-2*w
            formal=sum(mp.mpf(int(coef.numerator))/int(coef.denominator)*x**i*w**j
                       for (i,j),coef in full.items())
            largest=max(largest,abs(formal/density**8-phys)/(1+abs(phys)))
            if pm<0:
                assert abs(phys)>mp.mpf('0.01')
    assert max(degrees)==32 and largest<mp.mpf("1e-60")
    print("Six nonradial or higher-order norms have degrees",degrees,
          "; the order-one constant has zero norm. Independent physical pencil error",
          mp.nstr(largest,9))


def irreducibility_certificate():
    x=sp.Symbol("x")
    f=64*(x**18+sp.Rational(1,4))**2-(4*x+1)*(4*x+2)*(4*x+3)
    f=sp.Poly(f,x,domain=sp.ZZ)
    assert f.degree()==36 and f.eval(1)<0<f.eval(2)
    prime=23
    reduced=sp.Poly(f,x,modulus=prime).monic()
    assert reduced.degree()==36 and reduced.is_irreducible

    # Independent coefficient-list Frobenius check. All coefficients are
    # represented in ascending powers, and remainder polynomials are trimmed.
    modulus=[int(c)%prime for c in reversed(reduced.all_coeffs())]
    def trim(poly):
        while poly and poly[-1]==0: poly.pop()
        return poly
    def remainder(poly, divisor):
        poly=trim(poly.copy())
        inverse=pow(divisor[-1],-1,prime)
        while len(poly)>=len(divisor):
            c=poly[-1]*inverse
            shift=len(poly)-len(divisor)
            for i,a in enumerate(divisor):
                poly[shift+i]=(poly[shift+i]-c*a)%prime
            trim(poly)
        return poly
    def multiply(left,right):
        coefficients=[0]*(len(left)+len(right)-1)
        for i,a in enumerate(left):
            for j,b in enumerate(right):
                coefficients[i+j]+=a*b
        return remainder([i%prime for i in coefficients],modulus)
    def power(poly, exponent):
        acc=[1]
        while exponent:
            if exponent%2:
                acc=multiply(acc,poly)
            exponent//=2
            poly=multiply(poly,poly)
        return acc
    residues=[]
    base=[0,1]
    for j in range(1,37):
        base=power(base,prime)
        if j in (12,18):
            difference=base.copy()+[0]*max(0,2-len(base))
            difference[1]=(difference[1]-1)%prime
            a,b=modulus,trim(difference)
            while b:
                a,b=b,remainder(a,b)
            assert len(a)==1
            residues.append(a[0])
    assert base==[0,1]
    print("Modulo 23, Frobenius at 36 returns X, and Euclidean final nonzero "
          "constants at 12 and 18 are",residues)
    return f


def physical_measurements(f):
    # Exact rational isolation. The positive polynomial X^18+1/4 is used
    # before squaring, so neither endpoint can test the wrong sign.
    def evaluate(x):
        return 64*(x**18+Fraction(1,4))**2-(4*x+1)*(4*x+2)*(4*x+3)
    lo,hi=Fraction(1),Fraction(2)
    for step in range(240):
        mid=(lo+hi)/2
        if evaluate(mid)>0: hi=mid
        else: lo=mid
    assert hi-lo==Fraction(1,2**240)
    assert f.eval(sp.Rational(lo))<0<f.eval(sp.Rational(hi))
    num=lambda f: mp.mpf(f.numerator)/f.denominator
    x=(num(lo)+num(hi))/2
    q=[(x-1)/2+t for t in (0,mp.mpf(1)/4,mp.mpf(1)/2)]
    D=x**18+mp.mpf(1)/4
    j=D-1-sum(q)
    area2=sum(a*b for a,b in combinations(q,2))-2*j
    U=[D/(1+sum(q)-a) for a in q]
    t=1/(sum(U)-2)
    k=[3*t*u-1-2*t for u in U]
    assert min(U)>1 and min(q)>0 and j>0 and area2>0
    worst=mp.mpf(0)
    for count in (19,31):
        volume,flux,_,_=direct_quadrature(t,t,k,count)
        ang=intrinsic_angular_charges(t,t,k,count+3)
        worst=max(worst,abs(volume**2-area2),*(abs(a-b) for a,b in zip(q,flux)),
                  *(abs(j+sum(ang[:,i])) for i in range(2)))
    assert worst<mp.mpf("1e-68")
    print("The degree-36 root in (1,2) is isolated to 2^-240. "
          "x =",mp.nstr(x,17),"j =",mp.nstr(j,17),"area squared =",mp.nstr(area2,17))
    print("Independent Page, angular and area integrals, maximum discrepancy",mp.nstr(worst,9))


if __name__=="__main__":
    mp.mp.dps=85
    determinant_norms()
    physical_measurements(irreducibility_certificate())
