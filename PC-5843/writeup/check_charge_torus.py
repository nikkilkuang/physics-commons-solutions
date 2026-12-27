"""Test the angular field-degree criterion, the torus period lattices and the fixed-charge examples."""
from fractions import Fraction
from math import gcd

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges, klr_observables
from check_page_area import kappa_squared


def line_fields():
    x, z, level, a, b, m, n = sp.symbols("x z L a b m n", nonzero=True)
    # Eliminate the degree-two angular projection before imposing any geometry.
    projected = m*x+n*z/x
    eliminated = sp.Poly(sp.cancel(x**2*(projected**2+a*projected+b)), x)
    assert eliminated.degree() == 4
    assert sp.cancel(eliminated.nth(0)/eliminated.nth(4)-(n*z/m)**2) == 0
    assert sp.cancel(eliminated.nth(1)-eliminated.nth(3)*n*z/m) == 0
    quartic = x**4+a*x**3+b*x**2+level*a*x+level**2
    assert sp.cancel(quartic/x**2-((x+level/x)**2+a*(x+level/x)+b-2*level)) == 0
    # An irreducible quartic with positive roots and a genuinely quadratic projection.
    reciprocal = sp.Poly(x**4-8*x**3+16*x**2-8*x+1, x)
    assert reciprocal.is_irreducible
    image = sp.resultant(reciprocal.as_expr(), x**2-level*x+1, x)
    assert sp.factor(image-(level**2-8*level+14)**2) == 0
    # A nonunit scaling L is possible in the projection.
    scaled = sp.Poly(x**4-2*x**3+2*x**2-4*x+4, x)
    assert scaled.is_irreducible
    assert scaled.nth(1) in [2*scaled.nth(3), -2*scaled.nth(3)]  # L=2 is possible
    # A square constant alone is insufficient, even allowing a negative value of L.
    other = sp.Poly(x**4-2*x**3+4*x**2-6*x+4, x)
    assert other.is_irreducible and not any(other.nth(1)==c*other.nth(3) for c in (-2, 2))
    for degree in (3, 5, 11):
        assert sp.Poly(x**degree-2, x).is_irreducible


def conic_and_lattices():
    # Enumerate actual covering lattices and independent outer unimodular markings.
    # Coordinates of the image of the cover generators are the rows of A.
    x = sp.Symbol("x")
    z = sp.Rational(7, 3)
    generic_labels = 0
    inherited_axes = 0
    markings = (((1,0),(0,1)), ((0,1),(1,0)), ((1,-2),(0,1)),
                ((1,1),(1,2)), ((-2,1),(3,-2)), ((-1,0),(0,1)))
    for d in range(1, 17):
        for twist in range(d):
            if gcd(twist, d) != 1:
                continue
            # Lh has basis ((1/d,twist/d),(0,1)).
            # Cover unit axes in that basis are (d,-twist),(0,1).
            for r0,r1 in markings:
                assert abs(r0[0]*r1[1]-r0[1]*r1[0])==1
                u,v=(d*r0[i]-twist*r1[i] for i in range(2))
                w,y=r1
                assert abs(u*y-v*w)==d and gcd(u,v)==gcd(w,y)==1
                high=u*w
                low=v*y
                if high or low:
                    generic_labels += 1
                    continue
                assert d==1 and {abs(u),abs(v)}=={0,1}
                inherited_axes += 1
    a,b,c,e,f,g,h=sp.symbols("a b c e f g h")
    poly=sp.Poly(sp.cancel(x**2*((a*x+b*z/x+c)*(e*x+f*z/x+g)-h)), x)
    assert poly.all_coeffs()==[a*e, a*g+c*e, a*f*z+b*e*z+c*g-h, (b*g+c*f)*z, b*f*z*z]
    # Check both electric specializations and the sign of the odd-degree term.
    t=sp.Symbol("t")
    offsets=sp.symbols("d0:3")
    for sign in (1,-1):
        factors=[1+sign*(2*t+c) for c in offsets]
        diff=sp.Poly(sp.prod(factors)-(1+2*t)**3,t)
        assert diff.nth(3)==8*(sign-1)
    return generic_labels,inherited_axes


def independent_examples():
    mp.mp.dps=70
    T=mp.root(2,11)
    assert Fraction(21,20)**11 < 2 < Fraction(11,10)**11
    assert Fraction(1,8000)>Fraction(1,125000)
    answer=[]
    for degree in (3,5):
        s=1+mp.root(2,degree)/1000
        C=1+3*(T*T-1)/2
        D=T**3
        w=T-1
        q,original=klr_observables([w]*3, s)
        assert abs(original[0]+C-D*s)<mp.mpf('1e-67')
        assert abs(original[1]+C-D/s)<mp.mpf('1e-67')
        c=1/(3*T-s-1/s)
        # Original and unified papers exchange the angular labels.
        a,b=c/s,c*s
        area_sq=w**3*(1+3*w/4)-D*(s-1)**2/s
        derived=kappa_squared(a,b,[mp.mpf(0)]*3)/(36*a*a*b*b)
        assert area_sq>0 and min(a,b)>0 and max(a,b)<1
        assert abs(derived-area_sq)<mp.mpf('1e-68')
        errs=[]
        for order in (20,32):
            pieces=intrinsic_angular_charges(a,b,[mp.mpf(0)]*3,order)
            errs.append(max(abs(sum(pieces[:,j])+original[j]) for j in (0,1)))
        assert max(errs)<mp.mpf('1e-55')
        answer.append((degree, q[0], original[0], original[1], area_sq, max(errs)))
    return answer


if __name__=="__main__":
    line_fields()
    changed, aligned = conic_and_lattices()
    print("Line elimination, the exceptional quartic test and both conic identities passed.")
    print("Free finite-cover lattices in six outer markings:", changed+aligned,
          "with", aligned, "axis-aligned markings, all of degree one.")
    for degree,q,j1,j2,area2,error in independent_examples():
        print("Spin extension degree",degree,"q, j1, j2, normalized area squared:",
              *(mp.nstr(value,14) for value in (q,j1,j2,area2)),
              "maximum direct horizon angular-integral discrepancy:",mp.nstr(error,8))
