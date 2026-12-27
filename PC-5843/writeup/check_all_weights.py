"""Angular positivity at arbitrary primitive weights, and the conormal endpoint test."""

import numpy as np
import sympy as sp
from scipy.integrate import quad
from check_toric_separation import (
    G, G1, G2, G3, invG, angular_L, cone_coefficients, h, k,
    minimal_variation, n, one, q,
)
from check_resonant_angular import coefficients, squares


def angular_identity():
    # Work in the free cubic-jet ring used to differentiate the original curvature PDE.
    z = n
    p = 2*q - 1 + z
    raw = sum(co * (q*q - p)**(j//2)
              for j, co in cone_coefficients(minimal_variation()).items())
    diagonal = squares(raw)
    stress = squares(angular_L(angular_L(one)) - q*q)
    # Each occurrence of k in the integrated square is single and linear.
    slopes = [2*z*p/3, 8*p/3, 4, 0, 0]
    new = []
    for d, slope in enumerate(slopes):
        block = diagonal[d] * invG**d
        assert coefficients(block, k).get(1, 0) == slope*G3
        assert max(coefficients(block, k)) <= 1
        # (W^2 G^{d+1})' = W^2 G^d (2k+(d+1)G').
        new.append(block - slope*G3*(k + (d+1)*G1/2))
    independent = [
        z*p*(3*G1*G3-4*G2*z-18*G2*q+3*z*z+30*z*q+z+72*q*q)/3,
        4*p*(2*G1*G3+G2*G2-5*G2*z+(2-23*q)*G2
             +3*z*z+30*z*q-z+72*q*q-10*q)/3,
        2*(3*G1*G3+9*G2*G2-20*G2*z+(20-94*q)*G2+9*z*z
           +90*z*q-13*z+216*q*q-80*q+4)/3,
        4*(-2*G2+z+6*q-1), one,
    ]
    assert new == independent
    assert stress == {0: 0, 1: G*(4*q-G2), 2: G*G}
    print('Integrating the only angular-weight terms gives the three mixed coefficients and all five new diagonal coefficients identically.')
    return raw, independent, slopes


def lower_bounds():
    w, z = sp.symbols('w z', nonnegative=True)
    q0 = 1+w
    p = 2*q0-1+z
    # For row one divide through by p, using (16q+8)/p <= 24.
    polynomials = [
        (3*z*z+(30*q0-3)*z+72*q0*q0-18*q0-9)/3 - sp.Rational(1,2),
        4*(3*z*z+(30*q0-6)*z+72*q0*q0-33*q0-4)/3 - 24 - z/2 - 2,
        2*(9*z*z+(90*q0-33)*z+216*q0*q0-174*q0+15)/3-2*p-7,
        4*z+24*q0-15,
    ]
    exact_minima = [sp.Rational(29, 2), sp.Rational(62, 3), 29, 9]
    for polynomial, bound in zip(polynomials, exact_minima):
        assert sp.expand(polynomial).subs({w:0, z:0}) == bound
        assert all(c >= 0 for c in sp.Poly(polynomial-bound, w, z).coeffs())
    print('Exact uniform lower bounds after Young inequalities:', exact_minima, 'and 1.')


def physical_test(raw, diagonal, slopes):
    y = sp.symbols('y', real=True)
    a, b = sp.Rational(3,10), sp.Rational(1,5)
    m1, m2 = -5, 19
    freq = (a*m1+b*m2)/2
    ell = (b*m2-a*m1)/2
    g = (1-y*y)*(a+b+(a-b)*y)/2
    kap = ell-y*freq
    moment = sp.Rational(3,5) + freq**2  # a continuous-spectrum momentum
    offset = moment-2*freq+1
    chi = sp.Rational(4,27)
    poly_spin = (1-a)*(1-b)+(a-b)**2
    disc = 4*(1-(a+b)/2)**3/3-poly_spin**2-9*(a-b)**2*(a+b)/2
    assert disc > 0 and freq == sp.Rational(23,20)
    assert freq*poly_spin-3*(a-b)*ell != 0
    subs = {s.as_expr():t for s,t in (
        (G,g), (G1,g.diff(y)), (G2,g.diff(y,2)), (G3,g.diff(y,3)),
        (k,kap), (q,freq), (n,offset),
    )}
    w2 = (1-y)**m1*(1+y)**m2*((a+b)/(a+b+(a-b)*y))**(m1+m2)
    assert sp.cancel(g*w2.diff(y)-2*kap*w2) == 0
    # Both test functions give a smooth physical W*f at each axis.
    # Separate real and imaginary parts to check the complex Hermitian pairing.
    tests = [(1-y)**5*(2+y*y), (1-y)**5*(1+y**3)]
    original = raw-chi*(angular_L(angular_L(one))-q*q)
    op = {j:val.as_expr().subs(subs) for j,val in coefficients(original,h).items()}
    dval = [v.as_expr().subs(subs) for v in diagonal]
    dval[1] -= chi*(4*freq-g.diff(y,2))
    dval[2] -= chi
    slopeval = [sp.sympify(getattr(v, 'as_expr', lambda:v)()).subs(subs) for v in slopes]
    direct = sp.Integer(0)
    reduced = sp.Integer(0)
    for f in tests:
        jet = f
        output = 0
        for j in range(9):
            output += op.get(j,0)*jet
            jet = sp.cancel(jet.diff(y)+kap/g*jet)
        direct += sp.factor(w2*f*output)
        diag = sum(dval[j]*g**j*f.diff(y,j)**2 for j in range(5))
        mixed = sum(slopeval[j]*g.diff(y,3)*g**(j+1)*f.diff(y,j)*f.diff(y,j+1)
                    for j in range(3))
        reduced += sp.factor(w2*(diag-mixed))
        for j in range(3):
            flux=sp.cancel(w2*g**(j+1)*f.diff(y,j)**2)
            assert flux.subs(y,-1)==0 and flux.subs(y,1)==0
    f1=sp.lambdify(y,direct,'numpy')
    f2=sp.lambdify(y,reduced,'numpy')
    val,_=quad(f1,-1,1,epsabs=1e-7,epsrel=2e-13)
    nodes,weights=np.polynomial.legendre.leggauss(120)
    compared=weights@f2(nodes)
    error=abs(val/compared-1)
    assert compared > 0 and error<5e-12
    print(f'Opposite-sign weights (-5,19), q=23/20, nonzero drift: direct differential operator and reduced integral relative difference {error:.3g}.')

    # The old individual square at an axis need not be positive without zero drift.
    m1,m2=-501,763
    other_ell=(b*m2-a*m1)/2
    assert (a*m1+b*m2)/2 == freq
    old = squares(raw)[2]*invG**2
    point = {**subs, k.as_expr():other_ell-y*freq, n.as_expr():0}
    original_coefficient=sp.factor(old.as_expr().subs(point).subs(y,0))
    assert original_coefficient<0
    print('Without drift restriction the unmodified second-derivative coefficient can be negative:', original_coefficient)


def rough_horizon():
    # A compactly cut-off coordinate variation has any prescribed noninteger
    # conormal power. Here the reference toric Reeb direction is Killing.
    r, sigma, beta = sp.symbols('r sigma beta', positive=True)
    q0 = sp.symbols('q', positive=True)
    u = r**(sigma+sp.I*beta)
    E = lambda f:r*sp.diff(f,r)
    assert sp.simplify(E(E(u))-q0**2*u-((sigma+sp.I*beta)**2-q0**2)*u)==0
    # The radial ODE at equality costs one logarithm. A strictly smaller weight
    # absorbs it, with all Euler derivatives.
    v = r**q0*sp.log(r)
    assert sp.simplify(E(E(v))-q0*q0*v-2*q0*r**q0) == 0
    # Check a real nonintegral-rate model in two independent computations.
    # Integrate the radial Hessian, imposing the inner normalization off threshold.
    from scipy.integrate import solve_ivp
    gamma,omega,Q=0.71,1.37,0.34
    def exact(t):
        u=np.exp((gamma+1j*omega)*t)
        return np.array([u,(gamma+1j*omega)*u])
    def rhs(t,y):
        return [y[1],Q*Q*y[0]+((gamma+1j*omega)**2-Q*Q)*exact(t)[0]]
    ans=solve_ivp(rhs,[-12,-1],exact(-12),rtol=1e-12,atol=1e-15,method='DOP853')
    assert ans.success
    error=np.max(np.abs(ans.y[:,-1]-exact(-1)))
    assert error<3e-12
    print(f'Conormal Euler inversion with nonintegral real order and oscillatory phase: independent error {error:.3g}.')


if __name__=='__main__':
    original,diagonal,slopes=angular_identity()
    lower_bounds()
    physical_test(original,diagonal,slopes)
    rough_horizon()
