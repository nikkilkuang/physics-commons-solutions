"""Stress-test the angular constant in the nonlinear Ricci sign criterion on the whole real degree-eight representation."""

from math import comb, factorial, sqrt

import numpy as np
from scipy.optimize import minimize
from scipy.special import lpmv


def real_harmonics(l, eta, phi):
    """Columns orthonormal for the probability measure on S^2."""
    values = [sqrt(2*l+1)*lpmv(0, l, eta)*np.ones_like(phi)]
    for m in range(1, l+1):
        radial = sqrt(2*(2*l+1)*factorial(l-m)/factorial(l+m))*lpmv(m, l, eta)
        values.extend([radial*np.cos(m*phi), radial*np.sin(m*phi)])
    return np.stack([v.ravel() for v in values], axis=1)


def zonal_response():
    n, j = 2, 8
    a = (4+2*sqrt(13))/216
    S, L = 1+2*a, a*j*(j+1)
    d = (S/3-(L-4)**2/4)/4
    theta = np.arccos(1-sqrt(2)/100)/3
    c = 2*d*np.cos(theta+np.arange(3)*2*np.pi/3)
    r = c@c
    p = c+(c*c-r/3)/d
    basis = np.array([[1/sqrt(2), 1/sqrt(6)], [-1/sqrt(2), 1/sqrt(6)], [0, -2/sqrt(6)]])
    eta, weights = np.polynomial.legendre.leggauss(42)
    weights /= 2
    legendre = np.polynomial.legendre.Legendre.basis
    y, slope = legendre(j)(eta), legendre(j).deriv()(eta)
    G = a*(1-eta**2)
    e, h = n*n*y, (n-L)*y
    D = e*h-n*n*G*slope**2
    tv, th = (e*e-h*h)/4-D/6, -(e*e-h*h)/4-D/6
    m, N = 1-2*n, (2*n)**2
    response = {}
    for degree in (0, 2*j):
        test, derivative = legendre(degree)(eta), legendre(degree).deriv()(eta)
        ell = a*degree*(degree+1)
        w = ell-N
        M, B = w*w-S*N/3, w*w+(1-4*ell)*w-ell
        Q = (w**4+(2+4*S/3)*w**3+(1+8*S/3-10*S*ell/3)*w*w
             +(4*S/3-14*S*ell/3)*w+S*S*ell*ell-4*S*ell/3)
        A = np.empty((3, 3))
        A[0,0] = Q-24*r*ell*ell
        A[0,1:], A[1:,0] = -8*B*(basis.T@c), B*(basis.T@c)/3
        A[1:,1:] = M*np.eye(2)+4*N*basis.T@np.diag(c)@basis
        pair = (tv*m*m+th*(m-ell))*test+(e+h)*n*m*G*slope*derivative
        grav = (2*degree+1)*(weights@pair)
        mag = (2*degree+1)*(weights@(D*test))
        source = np.array([48*grav*(p@p), *(4*mag*(basis.T@(p*p)))])
        answer = np.linalg.solve(A, -source)
        response[degree] = -N/2*((2*n+1)*(2*n+2)-ell)*answer[0]
    # Convert P_j input and P_{2j} output to coefficients per mean square
    # and per highest-degree product, respectively.
    mean = (2*j+1)*response[0]
    high = response[2*j]*comb(4*j, 2*j)/comb(2*j, j)**2
    assert 2.4 < mean < 2.41 and 31.7 < high < 31.8
    print("Independent zonal quadrature recovers mean and top Ricci coefficients", format(mean,'.12f'), format(high,'.12f'))


def angular_product():
    j = 8
    nodes, weights = np.polynomial.legendre.leggauss(40)
    eta, phi = np.meshgrid(nodes, np.arange(80)*2*np.pi/80, indexing="ij")
    weight = np.broadcast_to(weights[:, None]/160, eta.shape).ravel()
    basis = real_harmonics(j, eta, phi)
    top = real_harmonics(2*j, eta, phi)
    for functions in (basis, top):
        assert np.max(np.abs((functions.T*weight)@functions-np.eye(functions.shape[1]))) < 1e-12
    pairs = (basis[:, :, None]*basis[:, None, :]).reshape(len(weight), -1)
    product = ((top.T*weight)@pairs).reshape(4*j+1, 2*j+1, 2*j+1)
    legendre_lead = lambda l: comb(2*l,l)/2**l
    zonal = (2*j+1)*legendre_lead(j)**2/legendre_lead(2*j)/sqrt(4*j+1)
    assert abs(product[0, 0, 0]-zonal) < 1e-12
    exact_lower = comb(2*j, j)/sqrt(comb(4*j, 2*j))
    assert 31.7*exact_lower > (6/5)*sqrt(4*j+1)*2.41

    # Search directly for a small norm of the top component of Y^2. The
    # theorem uses the exact representation bound and does not rely on this search.
    def cost(vector):
        norm = np.linalg.norm(vector)
        unit = vector/norm
        first = product@unit
        coeffs = first@unit
        value = coeffs@coeffs
        return value, 4*((coeffs@first)-value*unit)/norm
    rng = np.random.default_rng(5843)
    found = []
    for _ in range(12):
        initial = rng.normal(size=2*j+1)
        test = minimize(cost, initial, method="BFGS", jac=True,
                        options={"gtol":1e-9, "maxiter":300})
        found.append(sqrt(test.fun))
        v = test.x/np.linalg.norm(test.x)
        grid_projection = (top.T*weight)@((basis@v)**2)
        assert abs(np.linalg.norm(grid_projection)-found[-1]) < 2e-12
    assert min(found) > exact_lower
    print("Zonal leading Legendre coefficient and both full spherical Gram matrices agree with exact normalization to 1e-12.")
    print("Direct search over real degree-eight harmonics: smallest sampled top norm", format(min(found), ".12f"),
          "; exact lower bound", format(exact_lower, ".12f"))


if __name__ == "__main__":
    zonal_response()
    angular_product()
