"""Magnetic moment, scalar, and curl tests for metric SU(2) inheritance in STU."""

import itertools
import numpy as np
import sympy as sp
from scipy.special import eval_legendre


def simplify_matrix(matrix):
    return matrix.applyfunc(sp.factor)


def exact_identities():
    # Components refer to D = d(log x) wedge sigma and O = d sigma.
    # Calculate the self-dual and anti-self-dual axial lines from a diagonal
    # cylinder metric in the ordered frame (d(log x), sigma, e1, e2).
    # O = -e1 wedge e2.  In these units D and O have unit norm.
    v = sp.symbols("v", positive=True)
    metric = sp.diag(1 / v, v, 1, 1)
    inverse = metric.inv()
    assert metric.det() == 1

    def star(form):
        return sp.Matrix(4, 4, lambda i, j: sp.simplify(sum(
            sp.LeviCivita(i, j, k, l) * inverse[k, k] * inverse[l, l] * form[k, l] / 2
            for k in range(4) for l in range(4)
        )))

    def basis(i, j):
        a = sp.zeros(4)
        a[i, j], a[j, i] = 1, -1
        return a

    D, O = basis(0, 1), -basis(2, 3)
    J, I = D + O, D - O
    assert star(J) == -J and star(I) == I
    assert star(basis(0, 2)) == -v * basis(1, 3)
    assert star(basis(0, 3)) == v * basis(1, 2)
    mu = sp.symbols("mu", positive=True)
    l = sp.symbols("l1:4", positive=True)
    h = sp.symbols("h1:4")
    t = [mu * (sum(l) - x) for x in l]
    # Vary sum l_i Theta_i = fixed, with sum(delta l_i) = 0.
    weighted_magnetic = -sum(a * b for a, b in zip(h, t)) * I
    weighted_magnetic += mu * sum(a * b for a, b in zip(l, h)) * J
    expected = 2 * mu * sum(a * b for a, b in zip(l, h)) * D
    assert simplify_matrix((weighted_magnetic - expected).subs(h[2], -h[0]-h[1])) == sp.zeros(4)
    det = sp.factor(sp.Matrix([[1]*3, list(l), [1/i for i in l]]).det())
    assert sp.factor(det - (l[0]-l[1])*(l[0]-l[2])*(l[1]-l[2])/(-sp.prod(l))) == 0
    M = sp.Matrix([[0, t[2], t[1]], [t[2], 0, t[0]], [t[1], t[0], 0]])
    assert sp.factor(M.det() - 2*sp.prod(t)) == 0
    print("Hodge star, the three distinct-scalar rows, and the axial Maxwell determinant passed.")

    # Independent coefficient extraction in the two equal scalar case.
    eps, Y, a, b, A2, C2 = sp.symbols("eps Y a b A2 C2", nonzero=True)
    L = [a + eps*Y + eps**2*A2, a - eps*Y + eps**2*A2, b + eps**2*C2]
    eqs = [sp.expand(z).coeff(eps, 2) for z in (sum(L), sp.prod(L))]
    change = sp.solve(eqs, [A2, C2])
    assert sp.factor(change[A2] - b * Y**2 / (2*a*(b-a))) == 0
    axial, p, q = sp.symbols("axial p q")
    primitive = axial * I + p * (basis(0, 2) + star(basis(0, 2))) + q * (basis(0, 3) + star(basis(0, 3)))
    odd = primitive + mu * Y * J
    even = sp.Matrix(4, 4, sp.symbols("e:16"))
    ell0 = [a, a, b]
    mag0 = [-2*mu*(sum(ell0)-i)*O for i in ell0]
    Bs = [mag0[0] + eps*odd + eps**2*even,
          mag0[1] - eps*odd + eps**2*even, mag0[2] - 2*eps**2*even]
    # Use the full weighted sum, reconstructing each Theta_i separately.
    total = sum((li*(field+mu*(sum(L)-li)*J) for li,field in zip(L,Bs)), sp.zeros(4))
    coeff = total.applyfunc(lambda z: sp.expand(z).coeff(eps, 2)).subs(change)
    target = 2*((a-b)*even + Y*primitive + mu*b/a*Y**2*D)
    assert simplify_matrix(coeff-target) == sp.zeros(4)
    print("Second-order coefficient from all three unprojected magnetic forms passed.")

    # For a Hopf-invariant two-form x^n [dt wedge(H sigma+p) + ... + sigma wedge q],
    # compute dF(dt,K,d_y) from its coordinate definition in a local Hopf gauge.
    tau, u, z, phi, n = sp.symbols("tau u z phi n", real=True)
    H = sp.Function("H")(u,z)
    Yf = sp.Function("Y")(u,z)
    pf = sp.Function("p")(u,z)
    qf = sp.Function("q")(u,z)
    sigma = sp.Matrix([0,1,0,u])
    ev = [sp.eye(4)[:,i] for i in range(4)]
    def wedge(lam, nu):
        return lam*nu.T - nu*lam.T
    Dphi = wedge(ev[0], sigma)
    # A sigma-independent summand proportional to du wedge dz cannot enter.
    theta = H*Dphi + pf*wedge(ev[0],ev[2]) + qf*wedge(sigma,ev[2])
    def mixed_derivative(F):
        return sp.diff(F[1,2],tau) + sp.diff(F[2,0],phi) + sp.diff(F[0,1],u)
    lin = sp.exp(n*tau)*(theta+mu*Yf*Dphi)
    quad = sp.exp(2*n*tau)*(Yf*theta+mu*b/a*Yf**2*Dphi)
    combination = sp.exp(-2*n*tau)*mixed_derivative(quad)-2*Yf*sp.exp(-n*tau)*mixed_derivative(lin)
    expected = H*sp.diff(Yf,u)-Yf*sp.diff(H,u)+2*mu*(b/a-1)*Yf*sp.diff(Yf,u)
    assert sp.simplify(combination-expected) == 0
    print("The two mixed exterior derivatives give the logarithmic-derivative constraint.")


def independent_checks():
    # Evaluate the original weighted sum at positive scalar data on its exact
    # product-one and sum-constant curve, without the symbolic expansion.
    import mpmath as mp
    mp.mp.dps = 65
    worst = mp.mpf(0)
    count = 0
    for a, mu, Y, B in itertools.product([mp.mpf('0.74'),mp.mpf('1.23')], [mp.mpf('1.12')],
                                          [mp.mpf('-1.37'),mp.mpf('0.49')], [mp.mpf('-0.83'),mp.mpf('1.71')]):
        b = 1/a**2
        S = 2*a+b
        e = mp.mpf('1e-18')
        A = mp.findroot(lambda t: (t*t-(e*Y)**2)*(S-2*t)-1, a)
        l = [A+e*Y,A-e*Y,S-2*A]
        ell0 = [a,a,b]
        for J,I,D,O in [(1,1,1,0),(1,-1,0,1),(0,1,0,0)]:
            mag = [-2*mu*(S-i)*O for i in ell0]
            odd = B*I+mu*Y*J
            mag[0] += e*odd
            mag[1] -= e*odd
            full = sum(li*(m+mu*(S-li)*J) for li,m in zip(l,mag))
            ref = sum(li*(-2*mu*(S-li)*O+mu*(S-li)*J) for li in ell0)
            predicted = 2*(Y*B*I+mu*b/a*Y**2*D)
            worst = max(worst, abs((full-ref)/e**2-predicted))
            count += 1
    assert worst < mp.mpf('1e-25')
    print(f"Exact constant-sum, product-one paths: {count} components; maximal coefficient discrepancy {mp.nstr(worst,4)}")

    # A finite Fourier series with a constant modulus must be a single
    # monomial.  The extreme Fourier coefficient of |u|^2 detects both ends.
    rng = np.random.default_rng(5843)
    err = 0.
    angles = 2*np.pi*np.arange(160)/160
    for degree in range(1,20):
        weights = np.arange(-degree,degree+1)
        coeffs = rng.normal(size=len(weights))+1j*rng.normal(size=len(weights))
        U = np.exp(1j*np.outer(angles,weights)) @ coeffs
        highest = np.fft.fft(abs(U)**2)[2*degree]/len(angles)
        err = max(err, abs(highest - coeffs[-1]*coeffs[0].conjugate()))
    assert err < 2e-12
    print(f"Independent Fourier tests at 19 bandwidths; maximal extreme-coefficient error {err:.3g}")

    # Test a zero of order two as well as sign-changing zeros.  The logarithm
    # solves the differential relation off a zero, but loses smoothness there.
    for order in [1,2,4,7]:
        x = sp.symbols("x", positive=True)
        B = x**order * sp.log(x**order)
        coefficient = sp.expand_log(sp.diff(B,x,order), force=True).expand().coeff(sp.log(x))
        assert coefficient == order*sp.factorial(order)
    # Nonconstant angular data can be nonzero at every point. The complex
    # log-derivative pole test still detects them.
    for degree in [2,4,8]:
        z = sp.symbols("z")
        Y = 2+sp.legendre(degree,(z+1/z)/2)
        assert sp.limit(z*sp.diff(Y,z)/Y,z,0) == -degree
        assert np.min(2+eval_legendre(degree,np.linspace(-1.,1.,301))) > 1
    print("Logarithmic obstructions passed at four orders of vanishing and three nowhere-zero real profiles.")


if __name__ == "__main__":
    exact_identities()
    independent_checks()
