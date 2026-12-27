"""Determine the conics supporting infinitely many homogeneous STU cone modes."""

from math import isqrt

import sympy as sp

from check_hopf_stu import gravitational_quartic

a, n, ell, t, x, r, h, R = sp.symbols('a n L t x r h R')
S = 1+2*a
v = ell-n**2
M = v*v-S*n*n/3
B = v*v+(1-4*ell)*v-ell
Q = gravitational_quartic(v, ell, 0, S)
det = sp.Poly((Q-24*r*ell**2)*(M*M-8*r*n**4/3)
              +sp.Rational(8,3)*B*B*(r*M-4*n*n*h), ell)
product = S**3/27-2*S*r/3+8*h/3
kappa2 = (1-a)**3*(1+3*a)/3+96*h-12*r*(1-a*a)-36*r*r


def near_zero_checks():
    assert sp.factor(det.as_expr().subs(n,0)-ell**6*(ell-2*a)**2) == 0
    terms = sp.Poly(det.as_expr(), ell,n).terms()
    assert all(sum(powers)>=6 for powers, _ in terms)
    b = sp.symbols('b')
    for L0, lowest, coefficient in [(0,6,-4*product),(2*a,2,-576*a**4*product)]:
        poly=sp.Poly(det.as_expr().subs(ell,L0+b*n**2), n)
        assert all(poly.nth(k)==0 for k in range(lowest))
        assert sp.factor(poly.nth(lowest)-coefficient)==0
    print("The zero-order determinant and both tangencies for t=0 agree identically.")


def constant_remainder(d,e):
    D, E = sp.Rational(1,2)+d, sp.Rational(1,2)+e
    L0 = n*n+t*n-a*(D*E+sp.Rational(1,4))
    W = a*(D+E)**2
    if W==0:
        return sp.Poly(det.as_expr().subs(ell,L0), n)
    # Horner multiplication in the free rank-two module with
    # basis (1,Z), L=L0+Z and Z²=W(Z+L0+a/4).
    base=sp.QQ.poly_ring(n,t,a,r,h)
    l0=base.from_sympy(L0)
    u=base.from_sympy(W)
    w=base.from_sympy(W*(L0+a/4))
    c0=c1=base.zero
    for co in det.all_coeffs():
        c0,c1=base.from_sympy(co)+l0*c0+w*c1,c0+(l0+u)*c1
    return sp.Poly(base.to_sympy(c0), n)


def three_rows(pair):
    k=6 if pair==(0,-1) else 2
    poly=constant_remainder(*pair)
    eqs=[]
    for power in range(k,k+3):
        coeff=sp.Poly(sp.cancel(poly.nth(power)/(t if power%2 else 1)),t)
        assert all(i%2==0 for (i,),_ in coeff.terms())
        eqs.append(sp.expand(sum(co*x**(i//2) for (i,),co in coeff.terms())).subs(r**2,R))
    return eqs


def conic_elimination():
    # The last column gives the value forced for the auxiliary R minus r².
    expected={
        (1,-2):(100663296*a**10,(14*a*a+11*a+2-3*a*x)/12,-a*a*x*(3*x-20*a-7)/24),
        (0,1):(-37748736*a**10,(2*a*a+11*a+2-15*a*x)/12,-21*a*a*x*(x-1)/8),
        (0,-2):(2359296*a**10,(11*a*a+11*a+2-6*a*x)/12,-3*a*a*x*(5*x-13*a-7)/32),
    }
    for pair,(jacobian,r_value,gap) in expected.items():
        raw=three_rows(pair)
        mat,rhs=sp.linear_eq_to_matrix(raw,(h,R,r))
        assert sp.factor(mat.det()-jacobian)==0
        solution=[sp.factor(z) for z in mat.inv()*rhs]
        assert sp.factor(solution[2]-r_value)==0
        assert sp.factor(solution[1]-solution[2]**2-gap)==0
    eqs=three_rows((0,-1))
    mat,rhs=sp.linear_eq_to_matrix(eqs,(h,R,r))
    jacobian=-sp.Rational(32768,3)*(x-1)**3*(x-S)
    assert sp.factor(mat.det()-jacobian)==0
    rr=(3*x-S)**2/24
    hh=(3*x-S)**3/288
    assert all(sp.factor(z)==0 for z in mat*sp.Matrix([hh,rr**2,rr])-rhs)
    assert sp.factor(eqs[0].subs({x:1,R:r*r})+16*kappa2/9)==0
    first,second=map(sp.expand,[z.subs(x,S) for z in eqs[:2]])
    eliminate=first.coeff(R)*second-second.coeff(R)*first
    assert sp.factor(eliminate+2048*a*(3*a+2)*product)==0
    # Compare the other cases with the strict physical bound on r.
    limit=(1-a)**2/6
    for pair,necessary,excess in [
        ((1,-2),(20*a+7)/3,2*a*(1-a)/3),
        ((0,1),1,0),
        ((0,-2),(13*a+7)/5,11*a*(1-a)/20),
    ]:
        assert sp.factor(expected[pair][1].subs(x,necessary)-limit-excess)==0
    print("The four conic coefficient systems, both singular cases, and all three charge-bound exclusions hold over the rationals.")


def even_multiplicity_and_pell():
    # Divide out the odd equation before testing the surviving conic.
    X=t*t
    rr=(3*X-S)**2/24
    even=(Q-24*r*ell**2)*(v*v-(2*S/3-X)*n*n)+sp.Rational(8,3)*r*B*B
    line=even.subs({ell:n*n+t*n,r:rr},simultaneous=True)
    target=-n**4*(X-1)*(X-S)*(3*X-S)*(4*t*n+3*X+1)
    assert sp.factor(line-target)==0
    equal=Q.subs({a:(3*X-1)/2,ell:n*n+t*n},simultaneous=True)
    assert sp.factor(equal-3*n*n*X*(X-1)*(4*n*t+3*X+1))==0
    xi,yi=13,5
    pairs=[]
    for _ in range(4):
        assert xi%20==13 and yi%2==1 and xi*xi-5*yi*yi==44
        order,degree=(xi+7)//20,(yi-1)//2
        assert degree*(degree+1)==20*order*order-14*order
        pairs.append((order,degree))
        xi,yi=161*xi+360*yi,72*xi+161*yi
    direct=[]
    for order in range(1,2000):
        target=1+4*(20*order*order-14*order)
        k=isqrt(target)
        if k*k==target:
            direct.append((order,(k-1)//2))
    assert all(p in direct for p in pairs if p[0]<2000)
    print("The exchange-even restriction has no conic component at regular unequal repeated charge.")
    print("Negative-sign Pell subsequence at (259):",pairs)
    print("Independent enumeration below order 2000:",direct)


if __name__=='__main__':
    near_zero_checks()
    conic_elimination()
    even_multiplicity_and_pell()
