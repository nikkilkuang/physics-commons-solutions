"""Check the unrestricted index, its initial signs and its asymptotic density."""
import numpy as np
import sympy as sp
from numpy.polynomial import Chebyshev
from scipy.integrate import solve_ivp
from scipy.linalg import lstsq, null_space
from scipy.optimize import brentq
from scipy.special import roots_legendre

from spectrum_check import physical_root


def round_blocks():
    M, h, c, lam, ell = sp.symbols('M h c lambda ell', real=True)
    b = sp.sqrt(3)
    d = 2 - 2*M/3
    norm_tensor = 2*M*(M-3)/3
    physical_norm = norm_tensor*h**2/2 + 4*M*c**2
    # The Ricci commutator adds 3|H|² to the negative crossed derivative.
    # The remaining algebraic curvature term is -2|H|² at b²=3.
    mass = ((M/2-2)*norm_tensor*h**2-M*(d*h)**2
            + M*(d*h-4*b*c)**2+4*M**2*c**2)/4
    stiffness = sp.hessian(mass, (h, c))/2
    kinetic = sp.hessian(physical_norm, (h, c))/2
    polynomial = sp.factor((stiffness-lam*kinetic).det()/kinetic.det())
    expected = (lam-ell*(ell-2)/4)*(lam-(ell+2)*(ell+4)/4)
    assert sp.factor(polynomial.subs(M, ell*(ell+2))-expected) == 0
    assert mass.subs({M:3, h:0})/physical_norm.subs({M:3, h:0}) == sp.Rational(15,4)
    print('Round scalar eigenvalues ell(ell-2)/4 and (ell+2)(ell+4)/4. '
          'Only the latter is present at ell=1.')
    for step in (.002, .0005):
        vplus, _ = physical_root(np.exp(step), 7, 1.)
        vminus, _ = physical_root(np.exp(-step), 7, 1.)
        slope = (vplus-vminus)/(2*step)
        print(f't={step:g}: physical mass slope from opposite axes {slope:.9f}')
        assert vplus < 0 < vminus and abs(slope+14/3) < 22*step**2


def limit_trial(order, centre):
    """Fit y^5 F(y), of unit integral, minimizing the L² master residual."""
    z, w = roots_legendre(order+12)
    y = (z+1)/2
    w = w/2
    basis = [Chebyshev.basis(j, domain=[0, 1]) for j in range(order)]
    f, df, ddf = [np.array([p.deriv(d)(y) for p in basis]) for d in range(3)]
    Q = y**5*f
    dQ = 5*y**4*f + y**5*df
    ddQ = 20*y**3*f + 10*y**4*df + y**5*ddf
    residual = (-4*((1-2*y)*dQ+y*(1-y)*ddQ)
                + centre**2*(1+3*y)**3*f/256 - 8*Q)
    matrix = residual.T*np.sqrt(w[:, None])
    mean = Q@w
    base = mean/(mean@mean)
    basis_zero = null_space(mean[None, :])
    coeff = base + basis_zero@lstsq(matrix@basis_zero, -matrix@base)[0]
    return [int(np.rint(v*10**13)) for v in coeff]


def rational_brackets():
    """Exact denominators and moments. The candidate generation may use floats."""
    coefficients = limit_trial(74, 2.622502161888)
    y = sp.Symbol('y')
    def poly(expr):
        return sp.Poly(expr, y, domain=sp.QQ)
    # Each basis polynomial is T_j(2y-1). A common factor cancels in the bounds.
    prev, term = poly(1), poly(2*y-1)
    F = int(coefficients[0])*prev + int(coefficients[1])*term
    for v in coefficients[2:]:
        prev, term = term, 2*poly(2*y-1)*term-prev
        F += int(v)*term
    Q = poly(y**5)*F
    D = -4*(poly(y*(1-y))*Q.diff()).diff()
    V = poly((1+3*y)**3/256)*F
    def integral(p):
        return sum(a/(j+1) for (j,),a in p.terms())
    norm = integral(Q*Q)
    lower_c, upper_c = map(sp.Rational, ('2.6225021618','2.6225021620'))
    for c in (lower_c, upper_c):
        LQ = D + c*c*V
        ray = integral(Q*LQ)/norm
        variance = integral((LQ-ray*Q)**2)/norm
        second = 8 + c*c/4
        assert variance >= 0 and ray < second
        lo = ray-variance/(second-ray)
        print(f'c={float(c):.10f}: exact ground mass relative to 8 in '
              f'[{float(lo-8):.8g},{float(ray-8):.8g}]')
        assert (ray < 8 if c == lower_c else lo > 8)


def shoot_limit(c, left):
    """Integrate the logarithmic flux from both ends, matching at y=1/2."""
    def equation(y, flux):
        return c*c*(1+3*y)**3/(256*y**5)-8-flux**2/(4*y*(1-y))
    def half(at, value):
        sol = solve_ivp(equation, [at,.5], [value], method='DOP853',
                        rtol=2e-12, atol=2e-13)
        assert sol.success
        return sol.y[0,-1]
    eta = 3e-8
    return half(left, c/(8*left**2))-half(1-eta, eta*(8-c*c/4))


if __name__=='__main__':
    round_blocks()
    rational_brackets()
    for left in (.075,.05):
        c = brentq(lambda v: shoot_limit(v,left), 2.60, 2.65, xtol=1e-14)
        print(f'Independent singular-limit shooting from {left}: c={c:.12f}')
        assert 2.6225021618 < c < 2.6225021620
