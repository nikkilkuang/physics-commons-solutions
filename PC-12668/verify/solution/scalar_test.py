"""Exact checks for the rotation-independent constrained scalar test in D=n+2."""
import sympy as sp


def general_variation():
    n, w, grad, lap, B, s, b, d, e = sp.symbols('n w g lap B C b d e', nonzero=True)
    eta = sp.Symbol('eta', real=True)
    U0, U1, U2 = sp.symbols('U U1 U2', nonzero=True)
    change = sp.exp(-n*eta*w)*(b+eta*d)-b
    energy = U0 + U1*change + U2*change**2/2
    density = B*sp.exp(2*eta*w)*(s-energy) - 2*sp.exp(n*eta*w)
    theta = d-n*b*w
    predicted = ((-2*n**2+B*(4*(s-U0)+n**2*b*U1))*w**2
                 +2*(n-2)*B*U1*w*theta-B*U2*theta**2)
    assert sp.expand(sp.diff(density, eta, 2).subs(eta, 0)-predicted) == 0
    # Contributions to eta^2|dw|^2 from the scalar curvature and 2|dv|^2.
    assert sp.expand(-2*(n-1)*(n-2) + (n-2)**2 + n*(n-2)) == 0
    lapB = -2+2*B*(s-U0)/n+B*b*U1
    # Scalar warp equation determines theta. Replace U' by the Maxwell first integral.
    required = n*b*w+(-n*lap+2*(s-U0)*w)/U1
    by_parts = n*((lapB+2)*w-B*lap)/(4*e)
    assert sp.factor((required-by_parts).subs(e, B*U1/4)) == 0
    print('Angular Hessian, general-dimensional warp condition and zero-mean flux identity verified.')


def round_checks():
    n, c, M = sp.symbols('n c M', positive=True)
    # r_H = 1 by units; c=C*r_H^2. Einstein equations fix B and b^2.
    B = 1/((n-1)**2+c)
    b2 = (n*(n-1)+c)/2
    b = sp.sqrt(b2)
    U, Up, Upp = 2*b2, 4*b, 4
    theta = (n*M+2*(c-U))/Up
    Q = (-n*(n-2)*B*M-2*n**2+B*(4*(c-U)+n**2*b*Up)
         +2*(n-2)*B*Up*theta-B*Upp*theta**2)
    D = M-2*(n-1)
    result = n*D*B*(n-2 - n*D/(2*(n*(n-1)+c)))
    assert sp.factor(Q-result) == 0
    # Independent product of the two physical round mass branches from 2408.05549.
    sigma = 1+c/(n-1)**2
    product = (1+M/((n-1)**2*sigma))**2-(
        1+4*M*(1+(n-1)*sigma)/((n-1)**2*n*sigma**2))
    threshold = 2*(n-1)**2+2*(n-2)*c/n
    assert sp.factor(product - M*B**2*(M-threshold)) == 0
    assert sp.factor(Q.subs({n:3, M:8})-12*c/((c+4)*(c+6))) == 0
    counts = [sum((j+1)**2 for j in range(2,L)) for L in (4,6,8)]
    assert counts == [25,86,199]
    print('Round test and independent mass product agree for ell>=2. D=5 lower index bounds', counts)


def quartic_checks():
    f, a, s, v = sp.symbols('f a s v', nonzero=True)
    displacement = f+4*a*f**3
    U = 2*f**2+12*a*f**4
    first = sp.factor(sp.diff(U, f)/sp.diff(displacement, f))
    second = sp.factor(sp.diff(first, f)/sp.diff(displacement, f))
    assert first == 4*f and sp.factor(second-4/(1+12*a*f**2)) == 0
    radius_inv2 = f**2/3+2*a*f**4-2*s
    B = 1/(4*f**2/3+4*a*f**4+4*s)
    theta = (24*radius_inv2+2*(12*s-U))/first
    Q = (-24*B*radius_inv2-18+B*(4*(12*s-U)+9*displacement*first)
         +2*B*first*theta-B*second*theta**2)
    round_rule = (v**3-v**2-9*a)/v**4
    exact = 6*(v-1)*(36*a-2*v**3+3*v**2)/(v*(36*a+v**2))
    assert sp.factor(Q.subs({f:sp.sqrt(3)/v, s:round_rule})-exact) == 0
    # For any exact round solution, the K-L trial starts at zero on s+9a=0.
    assert exact.subs(v, 1) == 0
    print('Quartic Legendre transformation and exact round quadrupole trial verified.')


if __name__ == '__main__':
    general_variation()
    round_checks()
    quartic_checks()
