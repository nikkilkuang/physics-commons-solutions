"""Multiprecision check of the metric invariant rank, in a coordinate frame.

Differentiate the ordinary spacetime potential directly; no diagonal frame,
linearized curvature, or symbolic expression for any scalar is used.
"""
import mpmath as mp


def trace(matrix):
    return sum(matrix[i, i] for i in range(matrix.rows))


def coordinate_data(r, u, theta, eps, mode):
    a, b = mp.mpf(5)/17, mp.mpf(8)/17
    eta = (b*(1-u)-a*u)/(a*u+b*(1-u))
    d_eta = -2*a*b/(a*u+b*(1-u))**2
    d1 = (13-3*eta)/34
    G = (1-eta**2)*d1
    f = r/(r+((1+a+b)/3-d1)/4)
    time, dr, du, dp, dq = [mp.eye(5)[:, i] for i in range(5)]
    sigma = (1-eta)/a*dp+(1+eta)/b*dq
    azimuth = -dp/a+dq/b
    stress = 6*d1-a**2-b**2+a*b-2*(a+b)-1
    w = (2*r+(1-d1)/2-stress/(48*r))*sigma
    w += (a-b)*(1-eta**2)*(1-d1/(4*r))/4*azimuth
    scale = (4*r/(1+4*r))**(2*mode)*u**(6*mode)*(1-u)**(mp.mpf(mode)/2)/(12*mode)
    alpha = scale*(mp.cos(mode*theta)*(b*dr/(2*r*(1+4*r))-du/(2*(1-u)))
                   -mp.sin(mode*theta)*dq)
    shift = time+w+eps*alpha
    potential = f*shift/2-(1+6*r-(a+b)/2)*sigma/6-(a-b)*(1-eta**2)*azimuth/8
    g = (dr*dr.T/(r*(1+4*r))+r*(1+4*r)*sigma*sigma.T
         +r*(G*azimuth*azimuth.T+d_eta**2/G*du*du.T))/f-f**2*shift*shift.T
    return g, potential


def scalars(r, u, theta, eps, mode):
    coords = [r, u, theta]
    deriv = []
    for slot in range(3):
        def potential(x):
            args = list(coords)
            args[slot] = x
            return coordinate_data(*args, eps, mode)[1]
        deriv.append(mp.diff(potential, coords[slot]))
    gradient = mp.matrix(5)
    for i, row in enumerate((mp.zeros(5, 1), deriv[0], deriv[1], 12*deriv[2], deriv[2])):
        gradient[i, :] = row.T
    inverse = coordinate_data(*coords, eps, mode)[0]**-1
    endomorphism = inverse*(gradient-gradient.T)
    square = endomorphism**2
    I = -trace(square)
    J = (I**2-2*trace(square**2))/8
    return I, J, inverse


def three_invariants(r, u, theta, eps, mode):
    I, J, inv = scalars(r, u, theta, eps, mode)
    grad = mp.matrix(5, 1)
    coords = [r, u, theta]
    for slot in range(3):
        def scalar(x):
            args = list(coords)
            args[slot] = x
            return scalars(*args, eps, mode)[0]
        grad[(1, 2, 4)[slot]] = mp.diff(scalar, coords[slot])
    grad[3] = 12*grad[4]
    return mp.matrix([I, J, (grad.T*inv*grad)[0]])


def check(mode):
    r, u = mp.mpf(1)/4, mp.mpf(8)/13
    du_deta = -mp.mpf(80)/169
    rows = mp.matrix(3)
    rows[:, 0] = mp.diff(lambda x: three_invariants(x, u, 0, 0, mode), r)
    rows[:, 1] = du_deta*mp.diff(lambda y: three_invariants(r, y, 0, 0, mode), u)
    # At epsilon-linear order each invariant has only the single Fourier
    # frequency n. Its theta derivative at zero is n times its sine part.
    phase = mp.pi/(2*mode)
    def amplitude(eps):
        return (three_invariants(r, u, phase, eps, mode)
                -three_invariants(r, u, -phase, eps, mode))/2
    rows[:, 2] = mp.diff(amplitude, mp.mpf(0))*mode
    S = (4*r/(1+4*r))**2*u**6*mp.sqrt(1-u)
    coefficient = mp.det(rows)/(mode*S**mode)
    expected = -mp.mpf(2**35*3**3*5**9*17**2)*(27249584*mode+71534389)/41**22
    relative_error = abs(coefficient/expected-1)
    assert relative_error < mp.mpf("1e-34"), (mode, relative_error)
    return mp.nstr(coefficient, 14)


if __name__ == "__main__":
    mp.mp.dps = 45
    print("Independent coordinate Jacobians for modes 1 and 2:", check(1), check(2))
