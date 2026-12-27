"""A single physical electric Jacobian on a positive-electric STU cone."""
from fractions import Fraction
from itertools import combinations

import sympy as sp
from sympy.polys.rings import ring

from check_hopf_stu import gravitational_quartic


n, v, s, c, q = sp.symbols("n v s c q")
z, metric = sp.symbols("z metric")
delta = sp.Symbol("delta")
t, j = sp.symbols("t j")
charge = sp.Symbol("charge")
total = s+c
pair_sum = c*s+q
area = c*q-pair_sum**2


def measured_matrix():
    """Obtain the two-column matrix from the three independent physical rows."""
    a, b = (s+delta)/2, (s-delta)/2
    h = [a, b, c]
    centered = [2*(u-total/3) for u in h]
    eigenvalue = n*n+v
    shape = 3-8*total
    D = 3*n+2-v
    B = -3*v*v-4*n*n*v-n*n
    M = v*v-shape*n*n/3
    p = [a*z-D*metric/12, b*z-D*metric/12, -s*z+D*metric/6]
    assert sp.expand(b*p[0]-a*p[1]+(b-a)*D*metric/12)==0
    coupling = sum(pi*ci for pi,ci in zip(p,centered))
    maxwell = [
        M*pi+4*n*n*(ci*pi-coupling/3)+B*ci*metric/3
        for ci,pi in zip(centered,p)
    ]
    grav = (gravitational_quartic(v,eigenvalue,0,shape)
            -24*sum(ci**2 for ci in centered)*eigenvalue**2)*metric-8*B*coupling
    rows = [(maxwell[0]-maxwell[1])/delta, maxwell[2], grav]
    symmetric = [sp.rem(sp.cancel(row),delta**2-s**2+4*q,delta) for row in rows]
    assert all(delta not in row.free_symbols for row in symmetric)
    mat = sp.Matrix([[row.diff(var) for var in (z,metric)] for row in symmetric])
    assert sp.expand(mat[0,0]-(v*v+(8*s-1)*n*n))==0
    assert sp.expand(mat[0,1]+2*(v*v+n*n*v+n*n*(n+1)))==0
    return mat


def bezout_resultant(matrix):
    """Exact resultant over Z[n,s,c,q] using the six-dimensional Bezout matrix."""
    variables = (v,n,s,c,q)
    minors = [sp.Poly(matrix.extract([0,i],[0,1]).det(),*variables) for i in (1,2)]
    polynomials = [sp.Poly(6*minors[0].as_expr(),*variables,domain=sp.ZZ),
                   sp.Poly(minors[1].as_expr(),*variables,domain=sp.ZZ)]
    C, order, ab, third, product = ring("n,s,c,q",sp.ZZ)

    def coefficients(polynomial):
        values = [C.zero for _ in range(7)]
        for (i,*power),value in polynomial.terms():
            values[i][tuple(power)] = int(value)
        return values

    p, g = map(coefficients,polynomials)
    assert p[5]==-C.one and p[6]==C.zero and g[6]==C.one
    bezout = [[C.zero for col in range(6)] for row in range(6)]
    for i in range(1,7):
        for k in range(i):
            value = g[i]*p[k]-g[k]*p[i]
            for offset in range(i-k):
                bezout[i-1-offset][k+offset] += value
    previous = {():C.one}
    for length in range(1,7):
        current = {}
        for cols in combinations(range(6),length):
            current[cols] = sum(
                (-1)**(length-1-i)*previous[cols[:i]+cols[i+1:]]*bezout[length-1][col]
                for i,col in enumerate(cols)
            )
        previous = current
    result = -previous[tuple(range(6))]
    # Check the determinant sign against independent Sylvester elimination.
    for values in ((1,2,3,5),(3,4,1,2),(5,1,7,3)):
        sample = dict(zip((n,s,c,q),values))
        exact = sp.resultant(*(f.as_expr().subs(sample) for f in polynomials),v)
        assert result(*values)==exact

    positive = 2*s*n**2+(1-4*s)*n+(1-4*s)**2
    norm2 = 8*total**2/3-8*pair_sum
    phase = sp.resultant((t-(3-8*total)/3)**2-8*norm2/3,(1+3*t)**2-16*t*n*n,t)
    even = sp.expand(3*phase/256)
    factor = (2**40*3**5*order**18*(order+1)**2*C.from_expr(positive)
              *C.from_expr(even))
    quotient, remainder = divmod(result,factor)
    assert not remainder and len(result)==1894
    quartic = sp.Poly(quotient.as_expr(),n)
    assert quartic.degree()==4
    A0 = 4*c*c*s-(1-4*s)*pair_sum
    tests = [(0,q**4*(1-4*s)**2*A0), (1,2*c*q**3*s*(1-4*s)**2*(A0-q)),
             (4,-4*s**4*(c*c-c*s+q)**2*area)]
    for power,expected in tests:
        assert sp.factor(quartic.nth(power)-expected)==0

    x = sp.Symbol("x")
    scaled = sp.Poly(sp.cancel(quartic.as_expr().subs({q:s*s*x,c:s*t})/s**10),s)
    assert scaled.degree()==3
    assert sp.factor(scaled.LC()-64*x*x*(n*t+x)**2*(t*t+t+x))==0
    print("The exact six-row Bezout determinant has 1894 terms. Its two residual factors "
          "have degrees four and four. The second is cubic in the common charge scale.")
    return even,quartic.as_expr()


def exchange_and_top_harmonic():
    """Check both ways the unmeasured repeated species could first split."""
    a, b = sp.symbols("a b")
    ell = n*n+v
    h = 2*a+b
    curv = 1-4*h
    phase = 1-8*a
    centered = 2*(a-h/3)
    shape = 3-8*h
    B = -3*v*v-4*n*n*v-n*n
    even_grav = gravitational_quartic(v,ell,0,shape)-144*centered**2*ell**2
    even_mag = v*v-shape*n*n/3-4*n*n*centered
    even_det = even_grav*even_mag+16*centered**2*B*B
    expected = -n**4*(phase-1)*(phase-shape)*(3*phase-shape)*(4*v+3*phase+1)
    assert sp.rem(sp.expand(even_det-expected),v*v-n*n*phase,v)==0
    # For n=1 on the first possible spherical branch.
    J = j*(j+1)
    ell = sp.Rational(2,3)
    A = ell/J
    a1 = sp.Rational(1,18)-A/6
    first = sp.factor(1-8*a1-(2*(ell-1)-ell/(j+1))**2)
    assert sp.factor(first-(j-1)*(j*j-5*j-8)/(9*j*(j+1)**2))==0
    assert a1.subs(j,1)==0 and sp.sqrt(57).is_integer is False
    # All flat orders on the first branch.
    a_flat = (1+3*t**2)/24
    assert sp.expand(1-8*a_flat-4*t*t-sp.Rational(2,3)+5*t*t)==0

    x = t*(2*n+t)*(2*n+1+t)/(8*(n+t)**2)
    a2 = x*(1-t)
    A = 1-4*x*(2-t)
    ell = (n+t)*(n+t-1)
    v2 = ell-n*n
    numerator = lambda expr: sp.factor(expr).as_numer_denom()[0]
    flat = sp.resultant(numerator(A),numerator(1-8*a2-(2*v2/n)**2),t)
    expected = n**10*(n+1)**2*(25*n*n+128*n+160)*(153*n*n+384*n+224)
    assert sp.cancel(flat/expected)==1
    sphere1 = numerator(((A*J-ell).subs(n,1)))
    sphere2 = numerator((1-8*a2-(2*v2-ell/(j+1))**2).subs(n,1))
    residual = sp.factor(sp.resultant(sphere1,sphere2,t)/(4*(j-1)*(j+1)**7))
    coeff, factors = sp.factor_list(residual)
    assert coeff==1 and sorted(sp.degree(f,j) for f,e in factors)==[5,7]
    assert all(e==1 and min(sp.Poly(f,j).all_coeffs())>0 for f,e in factors)
    assert sp.Poly(sp.gcd(sphere1.subs(j,1),sphere2.subs(j,1)),t).monic().as_expr()==t+2
    print("Exchange-even and exchange-odd coincidence, both flat obstructions and the "
          "two spherical highest-harmonic obstructions pass exactly.")


def explicit_data(factors):
    """Test a known order-33 resonance by an independent polynomial norm."""
    relation = 691924509375*charge**4+64294134784825*charge**2-5159326816432
    midpoint = sp.Rational(1,15)
    high,low = midpoint+charge/12,midpoint-charge/12
    assert sp.Poly(relation,charge).is_irreducible
    for hs,primes,degrees in [
        ((high,low,midpoint),(5,11),[[8],[4,4]]),
        ((high,midpoint,low),(5,7),[[8],[8,8]]),
    ]:
        a,b,third = hs
        for expr,prime,degree_list in zip(factors,primes,degrees):
            poly = sp.Poly(expr.subs({s:a+b,c:third,q:a*b}),charge)
            reduced = poly.rem(sp.Poly(relation,charge)).as_expr()
            norm = sp.Poly(sp.resultant(relation,reduced,charge),n)
            irreducibles = sp.factor_list(norm.clear_denoms(convert=True)[1].primitive()[1])[1]
            assert sorted(f.degree() for f,e in irreducibles)==degree_list
            assert all(all(f(i)%prime!=0 for i in range(prime)) for f,e in irreducibles)
    # Check the unrestricted kernel at this same order without using a Jacobian.
    from check_hopf_stu import coupled_determinant
    A = sp.Rational(1,5)
    ell = A*71*72
    D = coupled_determinant(ell-33**2,ell,0,1+2*A,[charge/6,sp.S.Zero,-charge/6])
    assert sp.rem(sp.expand(D),relation,charge)==0
    for value in (sp.Rational(1,4),sp.Rational(3,10)):
        assert low.subs(charge,value)>0
    # The discriminant is a concave function of charge^2.
    h2 = high*midpoint+low*midpoint+high*low
    disc = sp.expand(high*low*midpoint-h2**2)
    assert sp.Poly(disc,charge).nth(4)<0
    assert all(disc.subs(charge,v)>0 for v in (sp.Rational(1,4),sp.Rational(3,10)))
    assert relation.subs(charge,sp.Rational(1,4))<0<relation.subs(charge,sp.Rational(3,10))
    # A rational negative-curvature control with no assumption on the spectrum.
    a,b,third = sp.Rational(1,10),sp.Rational(1,12),sp.Rational(1,13)
    data = {s:a+b,c:third,q:a*b}
    assert area.subs(data)>0 and 1-4*(a+b+third)==-sp.Rational(8,195)
    for expr in factors:
        raw = sp.Poly(expr.subs(data).subs(n,n+1),n).all_coeffs()
        assert min(raw)>0 or max(raw)<0
    print("All three single-pair tests rule out the unrestricted (n,j)=(33,71) "
          "resonance and every higher order at its algebraic charge datum, using "
          "residues modulo 5, 7 and 11. The hyperbolic control has A=-8/195.")


def physical_minors_at_resonance():
    # Direct Hessian densities of the governing field equations in toric log
    # coordinates, before projection on the rank-constrained amplitude plane.
    from stu_quadratic_exact import full_rows, solve, field, e, enclosure
    one, zero = field.one, field.zero
    order, degree = 33, 71
    basis = [[one if i==k else zero for i in range(3)] for k in range(3)]
    raw = [full_rows(order,degree,vector,[zero]*3)[1] for vector in basis]
    rows = list(map(list,zip(*raw)))
    p = solve([row[1:] for row in rows[1:]],[-row[0] for row in rows[1:]])
    ps = [*p,-sum(p)]
    assert all(row[0]+row[1]*ps[0]+row[2]*ps[1]==zero for row in rows)
    hs = [one/15+e/12,one/15,one/15-e/12]
    L = one*degree*(degree+1)/5
    d = order*(order+1)-L
    D = (order+1)*(order+2)-L
    lo,hi = Fraction(1,4),Fraction(3,10)
    for _ in range(110):
        mid = (lo+hi)/2
        if 691924509375*mid**4+64294134784825*mid**2<5159326816432:
            lo=mid
        else:
            hi=mid
    intervals = [(-40,-39),(-81,-80),(-41,-40)]
    for (i,k),(left,right) in zip(combinations(range(3),2),intervals):
        minor = d*(hs[k]*ps[i]-hs[i]*ps[k]+(hs[k]-hs[i])*D/12)
        lower,upper = enclosure(minor,lo,hi)
        assert left<lower<=upper<right
    print("Direct fixed-complex field equations enclose the three first electric "
          "minor coefficients in (-40,-39), (-81,-80), (-41,-40).")


if __name__=="__main__":
    reduced = measured_matrix()
    determinants = bezout_resultant(reduced)
    exchange_and_top_harmonic()
    explicit_data(determinants)
    physical_minors_at_resonance()
