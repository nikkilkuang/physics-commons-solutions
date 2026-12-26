"""Exact sign certificate for the second-order rigid-rotation comparison."""

from itertools import product
from math import comb

import sympy as sp


def zero(expression):
    assert sp.cancel(expression) == 0


def bernstein_coefficients(polynomial, *variables):
    poly = sp.Poly(polynomial, *variables)
    degrees = poly.degree_list()
    result = []
    for index in product(*(range(n+1) for n in degrees)):
        value = 0
        for powers, coefficient in poly.terms():
            term = coefficient
            for i, j, n in zip(index, powers, degrees):
                if j > i:
                    term = 0
                    break
                term *= sp.Rational(comb(i,j),comb(n,j))
            value += term
        result.append(value)
    return degrees, result


def check():
    c, z, t, ell = sp.symbols("c z t ell", real=True)
    d, b, Y = c+z, 1-2*c, t+z
    H, V, K, S2, dh, dv = sp.symbols("H V K S2 dh dv")
    gamma = -2*d/b+(Y-2*c)/d
    S = 6*K+S2
    mh = S-H       # the source paper's m_2
    kh = -V-H      # the source paper's k_2
    # Equations (8) and (10) of Bradley and Fodor in dot=r*d/dr form.
    # B^2 (in that paper) = b; r B B' = c-t; r nu' = d/b.
    eq8 = -dv + (H-mh)*d/b-H-mh
    eq10 = (2*d*(-dv-dh-mh)-2*H*(c-t-b)
            + mh-4*kh-5*H-12*K)
    rhs_h = gamma*H + 2*V/d + d/b*S + (S-12*K)/(2*d)
    rhs_v = 2*d/b*H-(1+d/b)*S
    zero(eq8.subs({dh:rhs_h,dv:rhs_v}))
    zero(eq10.subs({dh:rhs_h,dv:rhs_v}))

    dc, dz = t-c, 2*z-Y*d/b
    dK = ell*S2/3-4*K
    def dot(f):
        return sp.diff(f,c)*dc+sp.diff(f,z)*dz+sp.diff(f,K)*dK
    # Continue the vacuum expressions with the enclosed mass m(r), so hstar
    # contains c=m/r. The coefficient in the differential system contains d.
    hstar, vstar = (1+1/c)*K,K
    fh = rhs_h.subs({H:hstar,V:vstar})-dot(hstar)
    fv = rhs_v.subs({H:hstar,V:vstar})-dot(vstar)
    hK = (Y*(c**2+2*c+z)+z*(2*c-(1+2*c)*z))/(c**2*d)
    zero(fh - hK*K-S2*(d/b+1/(2*d)-(1+1/c)*ell/3))
    zero(fv - 2*z*K/c+(1+d/b+ell/3)*S2)

    alpha = sp.Rational(12,5)
    barrier = alpha*d/b
    riccati = (4+barrier)*Y/b-barrier*(barrier+3)
    zero(dot(barrier)-riccati-((alpha-4)*Y+2*alpha*(d+z))/b
         -alpha*(alpha-2)*d**2/b**2)
    k = b/(2*d)
    coop = 2/d+k*gamma-2*k*k*d/b-dot(k)
    zero(2*d*d*coop-(4*c**2-11*c*z-3*z*z+6*z+t*(2-3*c+z)))
    qa = b/(24*c**2*d)*(c**2+2*c+z+(1+2*c)*(c-z)*z/Y)
    qb = (1+1/c-k)/3
    qc = d/b+1/(2*d)+k*(1+d/b)
    zero(((fh-k*fv)/S2).subs(K,S2*b*ell**2/(24*Y))-(qa*ell**2-qb*ell+qc))

    # Buchdahl isotropy identity in the same dimensionless variables:
    # sqrt(b) N'/r=N*d/(r^2 sqrt(b)); its derivative is
    # N/sqrt(b) times (m/r^3)'. Strip the common N/(r^3 sqrt(b)).
    zero(d*d/b + dot(d) - 2*d + d*dc/b - (t-3*c))
    # Use 0 <= z/Y <= 1/2. In each of the two pressure ranges replace
    # A_0 by its lower bound, and certify 4*A_0*C_1-B_0^2 > 0.
    u,v = sp.symbols("u v")
    minima = []
    tables = [
        [[26244,30618,34992,39366],[18144,21114,23976,26730],
         [10188,12090,14256,17550],[1608,2138,3912,9522]],
        [[39366,43740,48114,52488],[26730,27864,27918,26892],
         [17550,19764,22890,30384],[9522,13296,18950,27636]]]
    for (ratio,pressure), table in zip([(0,c*v),(sp.Rational(1,2),c*(1+2*v))],tables):
        lower_a = b/(24*c**2*d)*(c**2+2*c+z+(1+2*c)*(c-z)*ratio)
        cleared = sp.cancel(36*c*d**2*(4*lower_a*qc-qb**2))
        polynomial = sp.cancel(cleared.subs(z,pressure).subs(c,4*u/9))
        deg, weights = bernstein_coefficients(polynomial,u,v)
        assert deg == (3,3) and len(weights)==16 and min(weights)>0
        # Direct power expansion of the integers printed in the proof,
        # independently of the change-of-basis calculation above.
        def basis(i,x):
            return comb(3,i)*x**i*(1-x)**(3-i)
        expansion = sum(table[i][j]*basis(i,u)*basis(j,v) for i,j in product(range(4),repeat=2))
        zero(expansion-2187*polynomial)
        minima.append(min(weights))
    assert minima == [sp.Rational(536,729),sp.Rational(1058,243)]
    print(f"rigid comparison and Buchdahl identities passed; "
          f"two sets of 16 positive Bernstein coefficients, minima {minima}")

    # The second-order vacuum basis in Eq. (14) and its asymptotic moment.
    R, M, x = sp.symbols("R M x", positive=True)
    hq = (3*R*(2*M-R)*sp.log(1-2*M/R)
          +2*M/R*(3*R**2-6*M*R-2*M**2)*(R-M)/(2*M-R))
    leading = sp.series(hq.subs(R,1/x),x,0,4).removeO().expand()
    zero(leading-sp.Rational(16,5)*M**5*x**3)
    print("decaying vacuum normalization passed")


if __name__ == "__main__":
    check()
