"""Symbolic checks for analytic propagation of separated data and the model ends."""
import sympy as sp


def is_zero(expr):
    assert sp.factor(expr) == 0, expr


def check_moment_maps():
    xi, eta = sp.symbols("xi eta", real=True)
    norm_xi, cross, norm_eta = sp.symbols("norm_xi cross norm_eta")
    horizontal = sp.Matrix([[norm_xi, cross], [cross, norm_eta]])
    dxi, deta = sp.symbols("derivative_xi derivative_eta")
    coordinates = sp.Matrix([xi, eta])
    models = [
        (sp.Matrix([xi, eta]), sp.diag(1, -1), "product"),
        (sp.Matrix([xi, xi*eta]), sp.Matrix([[0, 0], [-xi*eta, xi]]), "Calabi"),
        (sp.Matrix([xi+eta, xi*eta]), sp.Matrix([[0, 1], [-xi*eta, xi+eta]]), "ortho"),
    ]
    for moments, tensor, name in models:
        x, y = moments
        jac = moments.jacobian(coordinates)
        gram = jac * horizontal * jac.T
        xx, xy, yy = gram[0, 0], gram[0, 1], gram[1, 1]
        identities = {
            "product": xy,
            "Calabi": x*xy - y*xx,
            "ortho": yy - x*xy + y*xx,
        }
        is_zero(identities[name] - cross*jac.det()**2 * (1 if name != "ortho" else -1))
        eig = (jac.inv()*tensor*jac).applyfunc(sp.factor)
        assert eig[0, 1] == 0 and eig[1, 0] == 0
        assert sp.factor(eig[0, 0]-eig[1, 1]) != 0
        # Closed-form moment derivatives aligned with the two separate directions.
        dmag = jac*sp.diag(dxi, deta)
        numerator = dmag*horizontal*jac.T*gram.adjugate()
        for entry in numerator*tensor-tensor*numerator:
            is_zero(entry)
        # The reverse implication follows in this eigenbasis for arbitrary M.
        m11, m12, m21, m22 = sp.symbols("m11 m12 m21 m22")
        arbitrary = sp.Matrix([[m11, m12], [m21, m22]])
        commutator = arbitrary*eig-eig*arbitrary
        is_zero(commutator[0, 1] - m12*(eig[1, 1]-eig[0, 0]))
        is_zero(commutator[1, 0] - m21*(eig[0, 0]-eig[1, 1]))
    print("All three moment identities, magnetic eigendirections and converses: exact.")


def check_negative_scale():
    a, b, eta, ell = sp.symbols("a b eta ell", real=True)
    rho, q = sp.symbols("rho q", positive=True)
    delta1 = ((1+eta)*a+(1-eta)*b)/2
    delta2 = 1-((1+3*eta)*a+(1-3*eta)*b)/2
    k1, k2 = sp.symbols("k1 k2")
    factors = [delta2+k-3*q*rho for k in (k1, k2, -k1-k2)]
    # Work in the original two axial angles with the normalization of 2311.06124.
    G = (1-eta**2)*delta1
    sigma = sp.Matrix([(1-eta)/a, (1+eta)/b])
    tau = G*sp.Matrix([1/a, -1/b])
    # For this principal orbit, m=partial_varphi-eta partial_psi.
    m = sp.Matrix([-a*(1+eta)/2, b*(1-eta)/2])
    is_zero(sigma.dot(m))
    is_zero(tau.dot(m)+G)
    base = rho*(1-q*rho)*sigma*sigma.T + rho/G*tau*tau.T
    coefficient = -ell**3*(a-b)/16*(-q/delta1-1/rho)
    omega = sp.Symbol("coefficient_of_sigma")*sigma+coefficient*tau
    f_inverse_cube = ell**6*sp.prod(factors)/(12*rho)**3
    scaled_metric = f_inverse_cube*base - omega*omega.T
    form = (m.T*scaled_metric*m)[0]
    sign_test = ell**6*G*sp.prod(factors)/(12**3*rho**2)-(G*coefficient)**2
    is_zero(form-sign_test)
    endpoint = (delta2+k1)/(3*q)
    is_zero(sp.prod(factors).subs(rho, endpoint))
    for end in (-1, 1):
        values = {eta: end}
        is_zero(delta2.subs(values)-(1+a-2*b if end == -1 else 1+b-2*a))
    print("Unequal-rotation negative-scale axial norm and upper-end sign test: exact.")


if __name__ == "__main__":
    check_moment_maps()
    check_negative_scale()
