"""Equal-spin charge comparison with an arbitrary finite spherical cover or Seifert cut."""

from itertools import combinations

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_nonspherical_inverse import surface_flux
from check_page_area import direct_quadrature, kappa_squared


def spherical_elimination():
    s, r, u, ell, T, d = sp.symbols("s r u ell T d")
    E, B = sp.symbols("E B")
    a = 2*s**2 - 2*E*s + B + 1
    b = 2 - 2*E*s + (B + 1)*s**2
    x = s + 1/s
    W = (B + 3)*x - 4*E
    assert sp.cancel(a + b - s*W) == 0
    assert sp.cancel((a + b - (s*a + b/s))/s -
                     (x - 2)*(B - 1 + 2*(E - x))) == 0

    # The determinant is the Sylvester determinant for the TWO separate
    # constraints. Neither squaring a necessary equation nor sampling slopes
    # establishes that the exceptional family is a proper algebraic set.
    f = (r*a-b).subs({E:3*u, B:3*u**2})
    g = u**3*(s**2 + r) - (1+r)*ell*s
    resultant = sp.resultant(f, g, s)
    fc = sp.Poly(f, s).all_coeffs()
    gc = sp.Poly(g, s).all_coeffs()
    sylvester = sp.Matrix([fc+[0], [0]+fc, gc+[0], [0]+gc])
    assert sp.expand(sylvester.det(method="domain-ge") - resultant) == 0
    assert sp.expand(resultant.subs(u, -u) - resultant) == 0
    p = 1 + d*(T**2 - 1)
    ell_T = 1 + d*(T**3 - 1)
    polynomial = sp.Poly(sum(c*p**(i//2)*ell_T**j
                             for (i,j), c in sp.Poly(resultant,u,ell).terms()),T)
    quotient, remainder = sp.div(polynomial, sp.Poly((T-1)**2,T))
    assert remainder.is_zero and quotient.degree() == 8
    lc = -9*d**4*r*((1+r)**2-4*d*r)
    assert sp.factor(quotient.LC()-lc) == 0
    zero_slope = sp.Poly(quotient.as_expr().subs(r,0),T)
    assert zero_slope.degree() == 6 and zero_slope.LC() == 6*d**3
    # At d=1 divisions used for genuine quotients are inapplicable.
    assert sp.factor(resultant.subs(r,1) - 4*(u**6-ell**2)*(3*u**2-1)**2) == 0

    # Test independent construction of the measured reference lists.
    for degree in (2,3,5,17):
        for slope in (0,sp.Rational(-1,3),sp.Rational(1,5),1):
            for t in (sp.Rational(5,4),sp.Rational(7,3)):
                U = sp.sqrt(p.subs({T:t, d:degree}))
                star = ell_T.subs({T:t,d:degree})
                vals = {u:U, r:slope, ell:star}
                direct = sp.resultant(f.subs(vals), g.subs(vals), s)
                from_poly = quotient.eval(t).subs({d:degree,r:slope})*(t-1)**2
                assert sp.simplify(direct-from_poly) == 0
    return quotient, (T,d,r)


def hyperbolic_identity():
    x,y,k = sp.symbols("x y k", nonzero=True)
    fields = (x,y,1/(x*y))
    total = sum(fields)
    delta_sq = k-total**2 + 4*sum(a*b for a,b in combinations(fields,2))
    diff = delta_sq*total - sp.prod(total-2*a for a in fields)
    assert sp.factor(diff-(total*k+8)) == 0
    w = [4/(k*a) for a in fields]
    j_formal = sp.prod(w) + sum(a*b for a,b in combinations(w,2))/2
    assert sp.factor(j_formal - 8*(total*k+8)/k**3) == 0
    # Squaring can give a zero polynomial on the wrong branch if lambda=+1.
    T = sp.symbols("T",positive=True)
    j = T**3 - 1 - 3*(T**2-1)/2
    left = j + 1 + 3*(T**2-1)/2
    assert sp.expand(left**2 - (T*T)**3) == 0
    assert sp.expand(left + T**3) == 2*T**3


def physical_checks():
    mp.mp.dps = 65
    largest_sphere = largest_hyperbolic = mp.mpf(0)
    fixtures = [(2,("2","2","2"),".94"), (3,("2","2.1","1.95"),".89"),
                (5,("1.9","2.05","2.1"),"1.09"), (7,("2.2","2","1.9"),"1")]
    for degree, values, ratio in fixtures:
        V = list(map(mp.mpf,values))
        s = mp.mpf(ratio)
        def product_on_cover(i,j):
            return 1+degree*(V[i]*V[j]-1)
        U = [mp.sqrt(product_on_cover(i,(i+1)%3)*product_on_cover(i,(i+2)%3)
                     /product_on_cover((i+1)%3,(i+2)%3)) for i in range(3)]
        E, B = sum(U), sum(a*b for a,b in combinations(U,2))
        c = 1/(E-s-1/s)
        a,b = c/s,c*s
        k = [3*c*u-1-a-b for u in U]
        assert min(a,b,1-a,1-b,kappa_squared(a,b,k)) > 0
        assert min(U)>max(s,1/s)
        physical = intrinsic_angular_charges(a,b,k,38)
        projected_spins = [-sum(physical[:,i])/degree for i in range(2)]
        _, page, _, _ = direct_quadrature(a,b,k,38)
        q = [V[i]*(V[(i+1)%3]+V[(i+2)%3])/2 -
             (V[(i+1)%3]*V[(i+2)%3]+1)/2 for i in range(3)]
        # The Page surface integral includes the regular angular primitives.
        sphere_q = [page[i]/degree for i in range(3)]
        weight = lambda t: 2*t*t-2*E*t+B+1
        first, second = weight(s), s*s*weight(1/s)
        measured = mp.fprod(V)-1-sum(q)
        from_integrals = (first*projected_spins[0]+second*projected_spins[1])/(first+second) - measured
        from_comparison = (mp.fprod(U)*(s*first+second/s)/(first+second)
                           -(1+degree*(mp.fprod(V)-1)))/degree
        error = max(abs(from_integrals-from_comparison),
                    *(abs(a-b) for a,b in zip(q,sphere_q)))
        largest_sphere = max(largest_sphere,error)
    for vals,delta,chi,e in [(("1","1"),"1","-0.5","0.25"),
                              (("1.2",".85"),".71","-1.5","0.5"),
                              ((".95","1.08"),"1.32","-1","1")]:
        fields = list(map(mp.mpf,vals)); fields.append(1/mp.fprod(fields))
        delta,chi,e = map(mp.mpf,(delta,chi,e))
        k = delta**2+sum(fields)**2-4*sum(a*b for a,b in combinations(fields,2))
        assert k<0
        A = 2*mp.pi*chi/k
        q,j = surface_flux(fields,delta,k,A,delta*A/e)
        lam = 4*e/chi**2
        factors = [1+lam*(a+b) for a,b in combinations(q,2)]
        j_formula = (-chi**3/(4*e**2))*(-mp.sqrt(mp.fprod(factors))-1-lam*sum(q))
        largest_hyperbolic = max(largest_hyperbolic,abs(j-j_formula))
    assert largest_sphere < mp.mpf("1e-37"), largest_sphere
    assert largest_hyperbolic < mp.mpf("1e-55"), largest_hyperbolic
    print("Covered-horizon electric and angular comparisons (four covers):",
          mp.nstr(largest_sphere,10))
    print("Hyperbolic angular comparison to the five-dimensional metric (three fixtures):",
          mp.nstr(largest_hyperbolic,10))


def high_degree_example():
    T = sp.Symbol("T")
    assert sp.Poly(T**9-2,T).is_irreducible
    w = T-1
    q = (T*T-1)/2
    j = T**3 - 1-3*q
    assert sp.factor(j-(3*w*w/2+w**3))==0
    assert sp.factor((1+3*w)*w**3-9*w**4/4-w**3*(1+3*w/4))==0
    assert sp.factor(2*j+3*q-(2*T**3-2-3*q))==0
    n,L,C = sp.symbols("N L C")
    v, u = L-C*n, C*(C+2)
    gravity = 3*v**2*(v-2)**2-2*u*n*(5*v**2+2*(2*C-3)*v+2*C**2)+3*u**2*n**2
    assert sp.degree(gravity,C)==4
    assert sp.factor(gravity.subs(C,0)-3*L**2*(L-2)**2)==0
    assert sp.factor(gravity.subs(L,2).diff(C).subs(C,0)+32*n)==0
    field = (L-C*n)**2-n*C*(C+2)/3
    assert sp.degree(field,C)==2 and field.subs(C,0)==L**2


if __name__=="__main__":
    spherical_elimination()
    hyperbolic_identity()
    high_degree_example()
    physical_checks()
    print("Sylvester identity, degree-eight bound, axis case, negative-root check, "
          "homogeneous index bounds and degree-nine reference passed.")
