"""Algebra for the minimal and STU reconstruction theorems."""
from itertools import permutations
from math import factorial

import sympy as sp


def check_zero(value):
    assert sp.factor(value) == 0, value


def horizon_level_geometry():
    lam, delta, lapse_radial = sp.symbols("lambda Delta f_lambda", positive=True)
    shift = sp.Matrix(sp.symbols("h1 h2 h3"))
    angular = sp.Matrix(sp.symbols("f1 f2 f3"))
    # In a gamma-orthonormal angular coframe, coordinates are (v,lambda,y).
    metric = sp.eye(5)
    metric[0, 0] = -(lam*delta)**2
    metric[1, 1] = 0
    metric[0, 1] = metric[1, 0] = 1
    metric[0, 2:] = lam*shift.T
    metric[2:, 0] = lam*shift
    dlapse = sp.Matrix([0, lapse_radial, *angular])
    adjusted = angular-lam*lapse_radial*shift
    check_zero(dlapse.dot(metric.inv()*dlapse)
               - (lam*delta*lapse_radial)**2-adjusted.dot(adjusted))

    # Ricci in three dimensions computed from Koszul, independently of the
    # principal-radius formula quoted in the proof.
    radii = a, b, c = sp.symbols("a b c", positive=True)
    def bracket(i, j, k):
        return sp.LeviCivita(i, j, k)*radii[k]**2/(a*b*c)
    def connection(i, j, k):
        return (bracket(i, j, k)-bracket(j, k, i)+bracket(k, i, j))/2
    def curvature(i, j, k, l):
        return sum(connection(j, k, m)*connection(i, m, l)
                   - connection(i, k, m)*connection(j, m, l)
                   - bracket(i, j, m)*connection(m, k, l) for m in range(3))
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        ricci = sum(curvature(m, i, i, m) for m in range(3))
        check_zero(ricci - (radii[i]**4-(radii[j]**2-radii[k]**2)**2)
                   /(2*(a*b*c)**2))

    v0, slope, r, ell = sp.symbols("v0 kappa r ell", positive=True)
    v = v0+slope*r**2/4
    inverse_lapse = ell**2*(8*(v-1)+7*r*v.diff(r)+r**2*v.diff(r, 2))/(24*r**2)
    check_zero(inverse_lapse-ell**2*((v0-1)/(3*r**2)+slope/4))
    x = sp.Symbol("x", positive=True)
    check_zero((v0+slope*x).subs(x, -(v0-1)/(3*slope))-(2*v0+1)/3)
    # Check (38) on the model directly in an arbitrary interval of positive lapse.
    lapse = 1/(ell**2*((v0-1)/(12*x)+slope/4))
    radial_metric_inverse = x*(v0+slope*x)
    w = radial_metric_inverse*lapse.diff(x)**2/lapse
    volume_squared = x**2*radial_metric_inverse
    d_squared = volume_squared/lapse**3
    check_zero((2*x/lapse.diff(x))**2-4*lapse**2*d_squared/w)
    print("Gaussian-null speed, the three orbit Ricci eigenvalues, "
          "radial volume and scale identities: exact.")


def helicity():
    real, imag = sp.symbols("P Q", real=True)
    # Matrix of Re[(P+iQ) dz1 wedge dz2] in complex orientation.
    dz1, dz2 = sp.Matrix([1, sp.I, 0, 0]), sp.Matrix([0, 0, 1, sp.I])
    theta = ((real+sp.I*imag)*(dz1*dz2.T-dz2*dz1.T)).applyfunc(sp.re)
    square = sum(sp.LeviCivita(*perm)*theta[perm[0], perm[1]]*theta[perm[2], perm[3]]
                 for perm in permutations(range(4)))/4
    check_zero(square-2*(real**2+imag**2))

    # Check the angular Fourier weight and boundary helicity directly from a
    # primitive of z1^p z2^q dz1 wedge dz2 on the unit sphere.
    p, q = sp.symbols("p q", nonnegative=True, integer=True)
    x, y = sp.symbols("z1 z2", nonzero=True)
    check_zero(sp.diff(x**(p+1)*y**q/(p+1), x)-x**p*y**q)
    coeff = x**p*y**q
    check_zero(x*coeff.diff(x)+y*coeff.diff(y)+2*coeff-(p+q+2)*coeff)
    u, phi, psi = sp.symbols("u phi psi", real=True)
    angle = (p+1)*phi+(q+1)*psi
    # On |z|=1 take |z1|^2=u. Common scalar amplitude is omitted from the
    # three coefficients; it squares when taking one-form wedge derivative.
    r2 = sp.sqrt(1-u)
    form = [sp.cos(angle)*r2.diff(u), 0, -r2*sp.sin(angle)]
    coords = (u, phi, psi)
    density = sum(sp.LeviCivita(i, j, k)*form[i]*sp.diff(form[k], coords[j])
                  for i, j, k in permutations(range(3)))
    assert sp.trigsimp(density-(p+1)/2) == 0
    # Compare the two integrals with powers tested on different coordinate slices.
    s = sp.Symbol("s", nonnegative=True)
    for i, j in [(0, 0), (2, 1), (1, 5), (4, 3)]:
        angular_primitive = 2*sp.integrate(u**(i+1)*(1-u)**j, (u, 0, 1))/(i+1)
        volume = 2*sp.integrate(sp.integrate(u**i*s**j, (s, 0, 1-u)), (u, 0, 1))
        target = sp.Rational(2*factorial(i)*factorial(j), factorial(i+j+2))
        assert angular_primitive == volume == target
    print("Holomorphic two-form square and four independent bulk/boundary "
          "monomial integrals: exact.")


def cclp_levels():
    rho, scale, c, lapse_inf, delta = sp.symbols("rho s c f_inf Delta2", positive=True)
    f = 3*scale*lapse_inf*rho/(3*scale*rho+delta)
    radius = c*delta/(3*scale*(lapse_inf-c))
    check_zero(f.subs(rho, radius)-c)
    t, a1, a2, fraction = sp.symbols("t a1 a2 u", positive=True)
    radial = [fraction*t**a1, (1-fraction)*t**a2]
    # Compute the Jacobian of (|z1|^2, |z2|^2) off both axes.
    jac = sp.Matrix(radial).jacobian([t, fraction]).det()
    check_zero(jac+t**(a1+a2-1)*(a1*fraction+a2*(1-fraction)))
    print("Unequal-spin lapse graphs and holomorphic angular-coordinate Jacobian: exact.")


def horizon_phase():
    x, v0, slope, ell = sp.symbols("x v0 k ell", positive=True)
    v = v0+slope*x
    radial = (x/v)**(1/(2*v0))
    check_zero(radial.diff(x)/radial-1/(2*x*v))
    f = 1/(ell**2*((v0-1)/(12*x)+slope/4))
    degree = sp.Symbol("m", nonnegative=True, integer=True)
    order = 1+(degree+2)/(2*v0)
    amplitude = f*radial**(degree+2)
    rate = sp.factor(f*amplitude.diff(x)/(f.diff(x)*amplitude))
    check_zero(rate.subs(x, 0)-order)
    # Computation from the homogeneous horizon metric in a regular coframe.
    delta = sp.Symbol("Delta", positive=True)
    shift = -3*delta/(ell*(delta**2-3/ell**2))
    g33 = delta**2/(delta**2-3/ell**2)**2
    check_zero(shift**2/g33-9/ell**2)
    speed = -shift/(g33*(delta**2+9/ell**2))
    example_speed = speed.subs({ell:1, delta:sp.sqrt(15)})
    check_zero(((2+2)*example_speed/2)**2-sp.Rational(3, 5))
    assert order.subs({degree:2, v0:2}) == 2
    # Direct real differentiation of the mode in an angle regular at zero:
    # f^-nu times the leading tensor coefficient acquires a logarithmic phase.
    t = sp.Symbol("s", real=True)
    amplitude_in_frame = sp.cos(2*example_speed*t)
    check_zero(amplitude_in_frame.diff(t, 2)+sp.Rational(3, 5)*amplitude_in_frame)
    print("Horizon dilation, equal-spin complex radius, and integer-order mode "
          "with squared phase frequency 3/5: exact.")


def stu_fields():
    r, T = sp.symbols("rho T", positive=True)
    eta, a, b, c1, c2 = sp.symbols("eta a b K1 K2", real=True)
    charges = sp.Matrix([c1, c2, -c1-c2])
    d1 = (a+b+(a-b)*eta)/2
    d2 = 1-(a+b)/2-3*(a-b)*eta/2
    y = 12*r+d2
    u = sp.Matrix([12*r/(y+k) for k in charges])
    ell12 = sp.Matrix([T+c1,-T-c2,0])/T
    ell13 = sp.Matrix([T+c1,0,-T+c1+c2])/T
    for ell in [ell12,ell13]:
        shell_product = ell.dot(u).subs(r, (T-d2)/12)
        check_zero(shell_product)
        check_zero(shell_product.diff(eta))
    basis = sp.Matrix.hstack(ell12,ell13,sp.ones(3,1))
    check_zero(sp.limit(basis.det(),T,sp.oo)-3)
    for k in charges:
        c = (2-a-b-k)/6
        # Model potential after the growing part cancels at infinity.
        sigma_coefficient = (1-d1)/2-(d2+k)/6
        dphi_coefficient = ((a-b)*(1-eta**2)/4
                            - ((a-b)*(1-eta**2)/4+(2-a-b-k)*eta/6))
        check_zero(sigma_coefficient-c)
        check_zero(sigma_coefficient*eta+dphi_coefficient)
    # Coarea powers in (51) account for the induced angular metric, level
    # volume, and the normal speed, respectively.
    assert sp.simplify(r**-2*r**sp.Rational(3,2)/sp.sqrt(r)-1/r) == 0
    # A radial cutoff times a 1/T tangential potential. Use the two horizontal
    # directions with inverse weights 1/r and the vertical one with 1/r^2.
    L = sp.diag(r**2,1/r,1/r,1/r**2)
    cutoff_term = (1/T**2)**2*L[0,0]*L[1,1]
    angular_term = (1/T)**2*L[1,1]*L[2,2]
    volume = r
    assert sp.integrate(volume*cutoff_term,(r,T/2,T)) == 7/(24*T)
    angular_energy = sp.integrate(volume*angular_term,(r,T/2,T))
    assert sp.simplify(angular_energy-sp.log(2)/T**2) == 0
    print("STU electric cancellation on moving angular graphs, two recovered "
          "field differences, axis gauge, inner coarea and outer shell orders: exact.")


if __name__ == "__main__":
    horizon_level_geometry()
    helicity()
    cclp_levels()
    horizon_phase()
    stu_fields()
