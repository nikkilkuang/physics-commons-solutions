"""Which leading homogeneous STU modes can disappear from the larger Ricci eigenvalue?"""

import mpmath as mp
import sympy as sp

from check_charged_modes import cone_polynomial
from check_hopf_stu import gravitational_quartic


def zero_trace():
    a, n = sp.symbols("a n", positive=True)
    S, N = 1+2*a, n*n
    L = (n+1)*(n+2)
    w = L-N
    Q = gravitational_quartic(w, L, 0, S)
    M = w*w-S*N/3
    B = w*w+(1-4*L)*w-L
    A1 = -8*Q*N*N/3-24*L*L*M*M+sp.Rational(8, 3)*B*B*M
    A3 = -sp.Rational(32, 3)*B*B*N
    assert sp.expand(B+12*(n+1)**3) == 0
    assert sp.expand(Q-4*(1-a)*(n+1)**2*(13*N+16*n+4-a*(n+2)**2)) == 0
    bound = (41*n**4+164*n**3+212*N+108*n+18
             +a*(7*n**4+28*n**3+58*N+48*n+12)+a*(1-a)*N*(n+2)**2)
    assert sp.expand(3*(A1+A3/3)-64*N*(n+1)**2*bound) == 0
    assert sp.cancel(a**4*cone_polynomial(n+1, 1/a, 0, L/a)-Q) == 0
    print("At L=(n+1)(n+2) the positive determinant lower bound and independent curvature recurrence agree symbolically.")


def decoupled_fields():
    N, w, S = sp.symbols("N w S", nonzero=True)
    L = N+w
    B = w*w+(1-4*L)*w-L
    M = w*w-S*N/3
    Q = gravitational_quartic(w, L, 0, S)
    r = 3*M**2/(8*N**2)
    quotient = -2*N*N*S*w+4*N*N*S-6*N*S*w*w+6*N*w**3-3*N*w*w+9*w**4
    assert sp.expand(B+3*w*w+4*N*w+N) == 0
    assert sp.cancel(3*N*N*(Q-24*r*L*L)-B*quotient) == 0
    c1, c2 = sp.symbols('c1 c2', real=True)
    c = sp.Matrix([c1, c2, -c1-c2])
    projection = sp.eye(3)-sp.ones(3)/3
    S_c = projection*sp.diag(*c)*projection
    assert (S_c*S_c-c.dot(c)*projection/6).applyfunc(sp.expand).is_zero_matrix
    # In a basis of the species plane, c and the centered vector of its
    # component squares span that plane exactly when the three charges differ.
    triple = sp.Matrix.hstack(sp.ones(3, 1), c, S_c*c).det()
    assert sp.expand(triple-(c[1]-c[0])*(c[2]-c[0])*(c[2]-c[1])) == 0
    print("The mixed coefficient factor, the second vanishing gravitational row and the species-plane Vandermonde are exact.")


def independent_trace_measurement():
    # Differentiate the Hermitian metric of a real zonal harmonic at the north
    # pole in squared complex radii. This test uses no angular trace formula.
    mp.mp.dps = 60
    errors = []
    for a, n, j in [(mp.mpf(1)/6, 1, 2), (mp.mpf(3)/11, 3, 9),
                    (mp.mpf(7)/10, 4, 5)]:
        C = 1/a
        def potential(t, u, amplitude):
            x = (t+u)**C
            return x+amplitude*x**(n+1)*mp.legendre(j, (t-u)/(t+u))
        def entries(t, amplitude):
            polar = lambda z: potential(z, 0, amplitude)
            return mp.diff(polar, t)+t*mp.diff(polar, t, 2), mp.diff(lambda u: potential(t, u, amplitude), 0)
        def ricci(amplitude):
            logvol = lambda t: mp.log(mp.fprod(entries(t, amplitude)))
            return -(mp.diff(logvol, 1)+mp.diff(logvol, 1, 2))/(2*entries(1, amplitude)[0])
        L = a*j*(j+1)
        errors.append(abs(mp.diff(ricci, 0)+n*n*((n+1)*(n+2)-L)/2))
        # The matter trace in the same coordinates, independently of Ricci.
        magnetic = lambda t, u: (t+u)**(C*n)*mp.legendre(j, (t-u)/(t+u))
        f = lambda t: magnetic(t, 0)
        mt, mu = entries(1, 0)
        observed = (mp.diff(f, 1)+mp.diff(f, 1, 2))/mt+mp.diff(lambda u: magnetic(1, u), 0)/mu
        errors.append(abs(observed-(n*(n+1)-L)))
    assert max(errors) < mp.mpf("1e-52")
    print("Independent physical Ricci and magnetic traces at three regular spins agree to absolute error below 1e-52.")


if __name__ == "__main__":
    zero_trace()
    decoupled_fields()
    independent_trace_measurement()
