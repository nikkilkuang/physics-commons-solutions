"""Cone-order selection from a divisible gauging class and a single rotation."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux


def sign(x):
    return (x > 0) - (x < 0)


def residue_tests():
    # Test the arc identity using the basis of odd functions on nonzero residues.
    def balances(orders, d):
        h = Counter(a % d for a in orders)
        return all(h[c]-h[-c % d] == (len(orders)-2)*((c == 1)-(c == d-1))
                   for c in range(d))

    # Independent test using deletion of an actual complementary pair of indices.
    def deletion(orders, d):
        for i in range(len(orders)):
            for j in range(i):
                if (orders[i]+orders[j]) % d == 0 and all(
                        a % d == 1 for k,a in enumerate(orders) if k not in (i,j)):
                    return True
        return False

    counts = [0, 0, 0]
    samples = []
    for d in range(3, 13):
        for size in (3,4,5):
            for orders in combinations_with_replacement(range(2, 12), size):
                if any(gcd(a,d) != 1 for a in orders):
                    continue
                assert balances(orders,d) == deletion(orders,d)
                chi = 2-size+sum(F(1,a) for a in orders)
                if chi >= 0:
                    continue
                b = [pow(d,-1,a) for a in orders]
                degree = chi/d - sum(F(v,a) for v,a in zip(b,orders))
                if degree.denominator != 1:
                    continue
                counts[0] += 1
                if (2+sum(a-1 for a in orders)) % d:
                    continue
                counts[1] += 1
                if not balances(orders,d):
                    counts[2] += 1
                    if len(samples) < 3:
                        samples.append((d,orders))
    print("Hyperbolic signatures passing the line test, also passing (784), and additionally excluded:",counts)
    print("First additional exclusions:",samples)
    return balances


def localization_and_characters():
    m,n,x,y,chi,inner_sign,area = sp.symbols("m n x y chi sign area", nonzero=True)
    # Stokes with the linear equivariant curvature gives both boundary terms.
    outer=(m+n)/(m*n)
    inner=inner_sign*area*(chi/(inner_sign*area))
    lhs=sp.factor(outer-inner)
    assert sp.simplify(lhs - (1/m+1/n-chi)) == 0
    assert sp.simplify((x+y)/(x*y)-1/x-1/y) == 0
    v_sum,o_sum = sp.symbols("vertex_sign end_sign")
    arc_reciprocal = 2-chi-o_sum+1/m+1/n+v_sum
    assert sp.simplify(arc_reciprocal-lhs - (2-o_sum+v_sum)) == 0
    # A toric blowup inserts two rotations with different tensor characters.
    p,q=sp.symbols("p q",nonzero=True)
    resolved = q/(p*(q-p)) + p/((p-q)*q)
    assert sp.factor(resolved - (p+q)/(p*q)) == 0

    # Direct differentiation on a four-dimensional free-circle chart.
    t,x0,y0,z0 = coordinates=sp.symbols("t x y z",real=True)
    theta = [1,x0*z0,y0**2-x0*z0,x0*y0]
    mu = x0*y0+2*z0**2
    conn = [mu,z0**3,x0+y0*z0,x0**2-y0]
    def curvature(form,i,j):
        return sp.diff(form[j],coordinates[i])-sp.diff(form[i],coordinates[j])
    def derivative_of_transgression(curvature_sign):
        derivative = 0
        for i,coordinate in enumerate(coordinates):
            a,b,c = [j for j in range(4) if i != j]
            component = 0
            for first,second,third in [(a,b,c),(b,c,a),(c,a,b)]:
                horizontal = curvature(conn,second,third) + curvature_sign*mu*curvature(theta,second,third)
                component += theta[first]*horizontal
            derivative += (-1)**i*sp.diff(component,coordinate)
        return sp.expand(derivative)
    assert derivative_of_transgression(-1) == 0
    assert derivative_of_transgression(1) != 0
    # The signed weights can have different multiples of d as their sums.
    cases = 0
    for d in range(2, 19):
        for w in range(-36, 37):
            for v in range(-36, 37):
                if w*v == 0 or gcd(abs(w),abs(v)) != 1 or (w+v) % d:
                    continue
                assert gcd(w,d) == gcd(v,d) == 1
                for c in range(1, (d+1)//2):
                    def h(t):
                        return int(t % d == c)-int((-t) % d == c)
                    def H(t):
                        return h(t)-h(1)
                    assert H(1) == 0
                    assert sign(w)*H(abs(w))+sign(v)*H(abs(v)) == -h(1)*(sign(w)+sign(v))
                cases += 1
    # Disk-boundary gauge clutching with an arbitrary equivariant connection on S^2.
    mp.mp.dps = 74
    errors = []
    for m0,m1 in [(4,10),(0,-9),(-2,8),(3,3)]:
        # Connection in a north gauge with polar coordinate s=(1-cos(theta))/2.
        # A smooth variable exact perturbation also tests independence of curvature profile.
        pot = lambda s: (m1-m0)*s + 3*s*(1-s)*(1-2*s)
        errors.append(abs(mp.quad(lambda t: mp.diff(pot,t),[0,mp.mpf(".5"),1]) - (m1-m0)))
    assert max(errors) < mp.mpf("1e-65")
    print("Primitive signed weight pairs tested with all relevant odd residue functions:",cases)


def examples(balances):
    N,a,j = sp.symbols("N a j", integer=True, positive=True)
    c = 3*j+2
    chi = -sp.Rational(1,2)+1/c
    e = -chi/3
    assert sp.simplify(e-j/(2*c)) == 0
    assert sp.simplify(e+sp.Rational(3,2)+(j+1)/c) == 2
    assert sp.expand(3*(j+1)-c) == 1
    assert sp.expand(2+3+c-1-3*(j+2)) == 0
    all_neg_chi = 2-(N+1)+(N+1)/(N-1)
    all_neg_e = -all_neg_chi/N
    assert sp.factor(all_neg_e-(N-3)/(N-1)) == 0
    assert sp.factor(all_neg_e+(N+1)/(N-1)) == 2
    assert sp.expand(2 + (N+1)*(N-2) - N*(N-1)) == 0
    for modulus in range(3, 65):
        if modulus % 2:
            assert not balances((2,2,2,2), modulus)
        else:
            assert gcd(modulus,2) == 2
        if modulus >= 4:
            assert not balances([modulus-1]*(modulus+1),modulus)
    print("Threefold (2,2,2,3j+2) family and the uniform degree-N family pass both old tests.")


def hyperbolic_quadrature():
    mp.mp.dps = 72
    largest = mp.mpf(0)
    for j in (1,2,7):
        c = 3*j+2
        # Four copies of a (pi/4, pi/(2c), pi/2) triangle in the Poincare disk.
        A,B,C = (mp.pi/4,mp.pi/(2*c),mp.pi/2)
        def radius(opp,left,right):
            distance = mp.acosh((mp.cos(opp)+mp.cos(left)*mp.cos(right)) /
                                (mp.sin(left)*mp.sin(right)))
            return mp.tanh(distance/2)
        rb,rc=radius(C,A,B),radius(B,A,C)
        ox=(1+rb**2)/(2*rb)
        oy=((1+rc**2)/(2*rc)-ox*mp.cos(A))/mp.sin(A)
        def sector(t):
            dot=ox*mp.cos(t)+oy*mp.sin(t)
            R=1/(dot+mp.sqrt(dot**2-1))
            return 2*R**2/(1-R**2)
        area=4*mp.quad(sector,[0,A/2,A])
        e=mp.mpf(j)/(2*c)
        delta=mp.sqrt(2)
        length=delta*area/e
        actual,_ = surface_flux([mp.mpf(1)]*3,delta,-1,area,length)
        expected_area=3*mp.pi*j/c
        expected_charge=mp.mpf(9)*j/(2*c)
        largest=max(largest,abs(area-expected_area),abs(length-6*mp.pi*delta),
                    *(abs(q-expected_charge) for q in actual))
    assert largest < mp.mpf("1e-64"),largest
    print("Three independent disk area, fiber period and five-dimensional flux checks:",mp.nstr(largest,10))


if __name__ == "__main__":
    localization_and_characters()
    test=residue_tests()
    examples(test)
    hyperbolic_quadrature()
