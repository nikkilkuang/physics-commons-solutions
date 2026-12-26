"""Recover the Hartle comparison data directly from the exact Kerr metric."""

import mpmath as mp
import sympy as sp


def symbolic_gauge():
    r, m, mu = sp.symbols("r m mu", positive=True)
    b = 1 - 2*m/r
    p2 = (3*mu**2 - 1)/2
    A = -(r + m)/(3*r**2)
    B = b*(r + 3*m)/(3*r**2)
    C = -(1 + 2*m/r)/(2*r**2)
    shift = A + B*p2
    # Coefficients of a^2 in g_theta_theta, g_phi_phi/sin^2(theta)
    # and the square of the lapse, derived by pulling back Boyer-Lindquist.
    polar = 2*r*shift + mu**2 + 2*r**2*C*(2*mu**2 - 1)
    azimuthal = 2*r*shift + 1 + 2*m/r*(1 - mu**2) + 2*r**2*C*mu**2
    lapse = 2*m*shift/r**2 + 2*m*mu**2/r**3 + 4*m**2*(1-mu**2)/r**4
    assert sp.factor(-3*B/b + r**2*sp.diff(C, r)) == 0
    assert sp.factor(polar - azimuthal) == 0
    assert sp.factor(sp.integrate(polar, (mu, 0, 1))) == 0
    h = sp.factor(5*sp.integrate(lapse*p2, (mu, 0, 1))/(2*b))
    k = sp.factor(5*sp.integrate(polar*p2, (mu, 0, 1))/(2*r**2))
    assert sp.factor(h - m*(r+m)/r**4) == 0
    assert sp.factor(-h-k - m**2/r**4) == 0
    print("exact Kerr pullback: radial-polar cross term, angular anisotropy and k0 vanish")
    print("h2/a^2 = M(r+M)/r^4,  -(h2+k2)/a^2 = M^2/r^4")


def projected_coefficients(m, r, spin):
    def integrand(mu, index):
        theta = mp.acos(mu)
        s = mp.sin(theta)
        p = (3*mu**2 - 1)/2
        b = 1 - 2*m/r
        A = -(r + m)/(3*r**2)
        B = b*(r + 3*m)/(3*r**2)
        C = -(1 + 2*m/r)/(2*r**2)
        R = r + spin**2*(A + B*p)
        T = theta + spin**2*C*s*mu
        dR = -3*spin**2*B*s*mu
        dT = 1 + spin**2*C*(2*mu**2 - 1)
        delta = R**2 - 2*m*R + spin**2
        sigma = R**2 + spin**2*mp.cos(T)**2
        if index == 0:
            norm = delta*sigma/((R**2+spin**2)**2-spin**2*delta*mp.sin(T)**2)
            return 5*p*(norm/b - 1)/(2*spin**2)
        gpolar = sigma*(dR**2/delta + dT**2)
        return 5*p*(gpolar/r**2 - 1)/(2*spin**2)

    h, k = (mp.quad(lambda mu: integrand(mu, j), [0, 1]) for j in (0, 1))
    return h, -h-k


def numerical_pullback():
    mp.mp.dps = 45
    for m, r in [(mp.mpf(1), mp.mpf("2.6")), (mp.mpf("1.3"), mp.mpf(7))]:
        a = mp.mpf(".01")
        coarse = projected_coefficients(m, r, a)
        fine = projected_coefficients(m, r, a/2)
        expected = (m*(r+m)/r**4, m*m/r**4)
        relative = [abs(((4*y-x)/3-z)/z) for x,y,z in zip(coarse, fine, expected)]
        assert max(relative) < mp.mpf("1e-9")
        print("exact finite-spin projection M={}, r={}: extrapolated relative errors {}, {}"
              .format(m, r, *(mp.nstr(x, 4) for x in relative)))


if __name__ == "__main__":
    symbolic_gauge()
    numerical_pullback()
