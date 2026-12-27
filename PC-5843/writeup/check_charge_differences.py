"""Equal angular momenta on a line of three fixed electric-charge differences."""
from fractions import Fraction
from itertools import combinations, product
from math import prod

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_page_area import direct_quadrature


def charge_eliminants():
    # Use B, H and Z as independent coefficient polynomials of their
    # indicated degrees. The check consequently includes coincident factors.
    x, w = sp.symbols("x w")
    a, p, q, y3, y2, y0 = sp.symbols("a p q y3 y2 y0")
    b0, h1, h0, z2, z1, z0, o2, o1, o0 = sp.symbols("b0 h1 h0 z2 z1 z0 o2 o1 o0")
    B = 3*a*x+b0
    H = 3*a**2*x**2+h1*x+h0
    Z = a**3*x**3+z2*x**2+z1*x+z0
    Zref = x**3+o2*x**2+o1*x+o0
    affine = y2*x+y0
    Y = y3*w+affine
    A = 2*q-(B+1)*p
    C = q*(B+1)-2*p
    B0 = 2*(p-q)*H
    residual = Z*(A*q-C*p)**2+(A*Y+B0*p)*(B0*q+C*Y)

    def split(expression):
        # Keep X factored while reducing in the quadratic extension.
        polynomial = sp.Poly(expression, w, domain="EX")
        assert polynomial.degree() <= 2
        even = sp.Poly(polynomial.nth(0)+polynomial.nth(2)*Zref, x)
        odd = sp.Poly(polynomial.nth(1), x)
        return even, odd

    P, Q = split(residual)
    assert (P.degree(), Q.degree()) == (5, 3)
    assert sp.factor(P.LC()-9*a*a*p*q*(4*a**3*p*q-y3*y3)) == 0
    assert sp.factor(Q.LC()+18*a*a*p*q*y3*y2) == 0
    # A second elimination uses the resultant rather than substituting w^2.
    for vals in ((2, 1, -2, 4, 1, 2), (-3, -2, 3, 1, 0, 0),
                 (1, 2, 2, 4, 0, 0), (2, 1, 0, 0, 3, 1)):
        concrete = dict(zip((a, p, q, y3, y2, y0), vals))
        concrete.update(dict(zip((b0,h1,h0,z2,z1,z0,o2,o1,o0), (1,3,-1,4,-3,2,6,9,4))))
        rr, zz = (expr.subs(concrete) for expr in (residual, Zref))
        norm = sp.resultant(w*w-zz, rr, w)
        PP, QQ = (poly.as_expr().subs(concrete) for poly in (P,Q))
        assert sp.expand(norm-PP**2+zz*QQ**2) == 0
        assert sp.degree(norm,x) <= 10
    p_axis, q_axis = split(-(B+1)*Y**2+2*p*H*Y-2*p*p*Z)
    assert (p_axis.degree(), q_axis.degree()) == (4, 2)
    assert sp.factor(p_axis.LC()+3*a*y3*y3) == 0
    v=sp.Symbol("v")
    assert sp.factor(p_axis.nth(3).subs({y3:0,y2:a*p*v})+
                     a**3*p**2*(3*v*v-6*v+2)) == 0
    assert all(3*t*t-6*t+2 for t in (1,2))
    eps,d,N,M,sig,c1,c2=sp.symbols("eps d N M sig c1 c2")
    ell=lambda n,c: d*n*w+d*(3+sig)*(eps-n)*x/2+c
    P2,Q2=split(ell(N,c1)*ell(M,c2)-Z)
    assert (P2.degree(),Q2.degree()) == (3,1)
    assert sp.factor(P2.LC()-d*d*N*M+a**3)==0
    assert sp.factor(Q2.LC()-d**2*(3+sig)*(eps*(N+M)-2*N*M)/2)==0
    # Negative radical of the Seifert angular flux. The coefficient multiplying
    # X in the affine term includes all three species and their common derivative.
    N,Lam,cap,lam=sp.symbols("N Lambda cap lambda")
    offsets=sp.symbols("h0:3")
    delta=sp.symbols("v0:3")
    observed=[(x-1)/2+h for h in offsets]
    inside=[eps*(t+s) for t,s in zip(observed,delta)]
    outer=N*(w-1-sum(observed))-Lam*(x-1)/2
    for curvature in (0,1):
        left=outer+curvature*cap*(1+lam*sum(inside))
        shift=curvature
        factors=[shift+(lam if curvature else 1)*(u+v) for u,v in combinations(inside,2)]
        factor=cap**2 if curvature else 4/d
        pc,qc=split(left**2-factor*sp.prod(factors))
        assert pc.degree()==3 and qc.degree()==1
        assert sp.factor(qc.LC()-N*(-3*N-Lam+curvature*3*eps*lam*cap))==0
        assert sp.factor(pc.LC()-N**2+factor*(eps*(lam if curvature else 1))**3)==0
    print("Radical coefficients (5,3), axis (4,2), two-torus (3,1) and both signed "
          "central equations checked. Four independent resultant norms agree.")


def shifted_charges():
    x=sp.Symbol("x")
    h,i,j,r,s=sp.symbols("h i j r s")
    original=[h,i,j]
    shifted=[h+r,i+s,j-r-s]
    pair_polynomial=lambda t: sp.prod(x+u+v for u,v in combinations(t,2))
    variance=sum(t*t for t in shifted)-sum(t*t for t in original)
    gap=sp.prod(shifted)-sp.prod(original)
    difference=sp.Poly(pair_polynomial(shifted)-pair_polynomial(original),x)
    assert difference.degree()==1
    assert sp.factor(difference.nth(1)+variance/2)==0
    assert sp.factor(difference.nth(0)+sum(original)*variance/2+gap)==0
    a,b=sp.symbols("a b",positive=True)
    cost=(a*a+b*b+(a+b)**2)/(2*(a+b))
    assert sp.factor(cost-3*(a+b)/4-(a-b)**2/(4*(a+b)))==0
    examined=0
    by_kind=set()
    # Enumerate the integral shifts independently of the spread inequality.
    # Translating and sorting the reference gives (0,u/12,v/12).
    for u in range(19):
        for v in range(u,19):
            ref=(0,Fraction(u,12),Fraction(v,12))
            for m,n in product(range(-4,5),repeat=2):
                move=(m,n,-m-n)
                new=tuple(t+e for t,e in zip(ref,move))
                if sum(t*t for t in ref)!=sum(t*t for t in new):
                    continue
                diff=prod(new)-prod(ref)
                if sorted(new)!=sorted(ref):
                    assert max(ref)-min(ref)==Fraction(3,2)
                    assert abs(diff)==Fraction(1,2)
                    by_kind.add(diff)
                examined+=1
    assert by_kind=={Fraction(1,2),-Fraction(1,2)}
    # A rational example outside the threshold, and offsets passing all these
    # scalar identities arbitrarily close to the threshold from above.
    h=(Fraction(-1),Fraction(2),Fraction(2))
    h_new=(0,0,3)
    assert sum(h_new)==sum(h) and sum(t*t for t in h_new)==sum(t*t for t in h)
    assert prod(h_new)-prod(h)==4
    t=sp.Symbol("t")
    skew=(t*t-2)/(2*(t*t+2))
    spin=2*t/(t*t+2)
    assert sp.factor(spin**2+2*skew**2-sp.Rational(1,2))==0
    assert sp.factor(2*(sp.Rational(1,2)+skew)*(sp.Rational(1,2)-skew)-spin**2)==0
    print(examined,"integral equal-variance moves on the spread-3/2 grid checked. "
          "The endpoint residues are +/-1/2; the rational conic beyond it is exact.")


def reference_examples():
    x=sp.Symbol("x")
    offsets=[sp.Rational(0),sp.Rational(1,4),sp.Rational(1,2)]
    Z=sp.prod(x+u+v for u,v in combinations(offsets,2))
    mp.mp.dps=77
    worst=mp.mpf(0)
    for degree in (6,11):
        assert sp.Poly(x**degree-2,x).is_irreducible
        norm=sp.resultant(x**degree-2,Z,x)
        # Determinant of multiplication by Z on 1,x,...,x^(d-1).
        matrix=sp.zeros(degree)
        for column in range(degree):
            poly=sp.Poly(sp.rem(Z*x**column,x**degree-2,x),x)
            matrix[:,column]=sp.Matrix([poly.nth(j) for j in range(degree)])
        assert matrix.det()==norm
        norm_factors=sp.prod((-1)**degree*((-r)**degree-2)
                             for r in (sp.Rational(1,4),sp.Rational(1,2),sp.Rational(3,4)))
        assert norm==norm_factors
        if degree==6:
            assert norm<0
        else:
            p,q=norm.as_numer_denom()
            assert sp.factorint(q)=={2:55} and p%2==1
        X=mp.root(2,degree)
        q=[(X-1)/2+t for t in (0,mp.mpf(1)/4,mp.mpf(1)/2)]
        root=mp.sqrt(mp.fprod(1+u+v for u,v in combinations(q,2)))
        j=root-1-sum(q)
        area2=sum(u*v for u,v in combinations(q,2))-2*j
        U=[root/(1+sum(q)-t) for t in q]
        a=1/(sum(U)-2)
        k=[3*a*t-1-2*a for t in U]
        assert min(q)>0 and j>0 and min(U)>1 and area2>0
        for order in (18,30):
            area,flux,_,_=direct_quadrature(a,a,k,order)
            currents=intrinsic_angular_charges(a,a,k,order+3)
            worst=max(worst,abs(area**2-area2),*(abs(v-u) for v,u in zip(q,flux)),
                      *(abs(sum(currents[:,i])+j) for i in (0,1)))
        print("degree",degree,"j =",mp.nstr(j,17),"squared normalized area =",mp.nstr(area2,17))
    assert worst<mp.mpf("1e-65")
    print("Two five-dimensional charge and area integrations at two orders each. "
          "Maximum absolute discrepancy",mp.nstr(worst,9))


if __name__=="__main__":
    charge_eliminants()
    shifted_charges()
    reference_examples()
