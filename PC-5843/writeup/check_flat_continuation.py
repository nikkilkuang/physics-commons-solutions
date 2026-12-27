"""Algebra and stress tests for smooth continuation at a spherical horizon."""

from fractions import Fraction
from itertools import product

import sympy as sp


def radial_transport():
    # A nonconstant Gaussian-null section. Columns of frame are first
    # transported along affine null rays, then given their dilation weights.
    v, r, y = coords = sp.symbols("v r y", real=True, positive=True)
    sigma = 1+y*y
    beta = 1-y+y*y
    lapse = 1+2*y
    g = sp.Matrix([[-r*r*lapse, 1, r*beta], [1, 0, 0],
                   [r*beta, 0, sigma**2]])
    inv = g.inv()
    gamma = [sp.Matrix(3, 3, lambda a, b: sp.factor(sum(
        inv[a, c]*(g[c, b].diff(coords[i])+g[c, i].diff(coords[b])
                   -g[i, b].diff(coords[c]))/2 for c in range(3))))
             for i in range(3)]
    null_correction = lapse/2+3*beta**2/(8*sigma**2)
    frame = sp.Matrix([[0, 1/r, 0], [r, r*null_correction, -r*beta/(2*sigma)],
                       [0, -beta/(2*sigma**2), 1/sigma]])
    assert (frame.T*g*frame-sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
            ).applyfunc(sp.factor).is_zero_matrix
    coordinate_frame = sp.Matrix([[0, 1/r, 0], [r, 0, 0], [0, 0, 1]])
    changing = frame.inv()
    components = (changing*coordinate_frame).applyfunc(sp.factor)

    def direction(i, tensor):
        return sum((coordinate_frame[j, i]*tensor.diff(x)
                    for j, x in enumerate(coords)), sp.zeros(*tensor.shape))

    conn = []
    for i in range(3):
        contracted = sum((coordinate_frame[j, i]*gamma[j] for j in range(3)),
                         sp.zeros(3))
        conn.append((changing*(direction(i, frame)+contracted*frame)).applyfunc(sp.factor))
    assert conn[0] == sp.diag(1, -1, 0)
    assert components[:, 0] == sp.Matrix([1, 0, 0])
    for i in (1, 2):
        bracket = -1 if i == 1 else 0
        torsion = (direction(0, components[:, i])+conn[0]*components[:, i]
                   -conn[i]*components[:, 0]-bracket*components[:, i])
        assert torsion.applyfunc(sp.factor).is_zero_matrix
        # Independent coordinate Riemann matrix from Christoffel derivatives.
        direction_index = 0 if i == 1 else 2
        k = direction_index
        riem = (gamma[k].diff(r)-gamma[1].diff(coords[k])
                +gamma[1]*gamma[k]-gamma[k]*gamma[1])
        riem = changing*riem*frame*r*coordinate_frame[k, i]
        gauge_curvature = (direction(0, conn[i])+conn[0]*conn[i]
                           -conn[i]*conn[0]-bracket*conn[i])
        assert (riem-gauge_curvature).applyfunc(sp.factor).is_zero_matrix
    print("A nonconstant Gaussian-null metric independently gives the two "
          "Cartan transport identities and constant radial connection weights.")


def angular_operator():
    y, a, b = sp.symbols("y a b", positive=True)
    G = (1-y*y)*(a+b+(a-b)*y)/2
    # Metric and determinant in (eta,psi,varphi).
    metric = sp.Matrix([[1/G, 0, 0], [0, 1, y], [0, y, y*y+G]])
    assert sp.factor(metric.det()) == 1
    q, p = sp.symbols("q p", real=True)
    angular = sp.Matrix([0, q, p])
    assert sp.factor(angular.dot(metric.inv()*angular)-q*q-(p-y*q)**2/G) == 0
    assert sp.factor(metric.inv()[0, 0]-G) == 0
    # In the equal-spin case test the singular interval operator against
    # exact Jacobi-polynomial harmonics in several *primitive* torus weights.
    for k1, k2, n in [(0, 0, 5), (2, 3, 1), (-3, 1, 3), (0, -4, 2)]:
        m, j = sp.Rational(k1+k2, 2), sp.Rational(abs(k1)+abs(k2), 2)+n
        momentum = sp.Rational(k2-k1, 2)
        u = ((1-y)**sp.Rational(abs(k1), 2)*(1+y)**sp.Rational(abs(k2), 2)
             *sp.jacobi(n, abs(k1), abs(k2), y))
        value = -sp.diff((1-y*y)*sp.diff(u, y), y)+(momentum-y*m)**2*u/(1-y*y)
        assert sp.simplify(sp.factor(value/u-j*(j+1)+m*m)) == 0
    # Exact bracketing counts for the constant-coefficient comparisons across
    # cells straddling, below, and above a turning point. No spectral gap is
    # imposed when the potential enters the window.
    for T, potential, radius in product((40, 400), (0, 1521, 1600, 200000), (1, 4)):
        h = sp.Rational(1, 8)
        lo = max(0, (T-radius)**2-potential)
        hi = max(0, (T+radius)**2-potential)
        count_upper = 1+sp.floor(h*sp.sqrt(hi)/sp.pi)
        count_lower = max(0, sp.ceiling(h*sp.sqrt(lo)/sp.pi)-1)
        assert count_upper-count_lower <= 2+h*sp.sqrt(hi-lo)/sp.pi
    print("The direct torus metric gives (105), including its endpoint "
          "weights. Four exact Jacobi harmonics and 16 turning-point "
          "bracketing comparisons passed.")


def commutator():
    # Directly apply the two differential operators before comparing to the
    # Lie derivative formula. The real off-diagonal coefficient is variable.
    t, y, tau = sp.symbols("t y tau", real=True)
    coords = (t, y)
    xi = lambda f: sp.Matrix([f.diff(x) for x in coords])
    div = lambda h: h[0].diff(t)+h[1].diff(y)
    p = sp.Matrix([[1+t*y, t*(1+y)], [t*(1+y), 2+t*t]])
    P = lambda f: div(p*xi(f))
    phi = -t+t**3/3
    Z = p*xi(phi)
    h = xi(phi).dot(Z)
    S = lambda f: P(f)+tau*tau*h*f
    A = lambda f: -tau*(2*Z.dot(xi(f))+div(Z)*f)
    product_term = sum((Z[i]*p.diff(x) for i, x in enumerate(coords)), sp.zeros(2))
    jacobian = Z.jacobian(coords)
    lie = product_term-jacobian*p-p*jacobian.T
    for u in (1+t*y+y**3, t**3*y**2-t**2*y+2):
        direct = S(A(u))-A(S(u))
        by_parts = 2*tau*div(lie*xi(u))+(2*tau**3*Z.dot(xi(h))-tau*P(div(Z)))*u
        assert sp.expand(direct-by_parts) == 0
    print("The variable-principal-symbol commutator, including the skew "
          "coupling of radial and angular derivatives, agrees identically.")


def losses_and_weights():
    F = Fraction
    eps, cell = F(1, 6), F(5, 6)
    cluster_terms = (1-eps, cell, F(1, 2), 1-cell/2+3*eps/2, 1-cell+eps)
    assert max(cluster_terms) == F(5, 6)
    assert -4+2+max(cluster_terms) == -F(7, 6)
    switch, alpha = F(11, 12), F(21, 22)
    assert 1-switch*(2-alpha) == F(1, 24)
    assert max(cluster_terms) < switch and 1+switch*alpha > switch
    q = sp.symbols("q", positive=True)
    phi = -(-q)-q**sp.Rational(21, 22)
    assert sp.factor(phi.diff(q, 2)-21*q**(-sp.Rational(23, 22))/484) == 0
    # An explicitly nonnormal complement can attain the full product of
    # small divisor losses, even for a symbol with real eigenvalues.
    d = sp.symbols("d", positive=True)
    for n in (2, 5, 9):
        jordan = sp.diag(*([d]*n))
        for i in range(n-1):
            jordan[i, i+1] = 1
        assert sp.factor(jordan.inv()[0, n-1]-(-1)**(n-1)/d**n) == 0
    assert F(4, 5) < F(9, 10) < 1 < F(11, 10) < F(6, 5)
    weights = (F(4, 5), F(9, 10), F(11, 10), F(6, 5))
    assert all((float(w)**float(alpha)-1)*(w-1) > 0 for w in weights)
    print("Cluster exponent 5/6, discarded-length exponent -7/6, switch "
          "11/12 and outer gain 1/24 are exact. The opposed cutoff weights "
          "and the nonnormal determinant stress cases passed.")


if __name__ == "__main__":
    radial_transport()
    angular_operator()
    commutator()
    losses_and_weights()
