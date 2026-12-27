"""Exterior propagation and a nonlinear relative-scalar estimate on KLR bases."""

from fractions import Fraction
import math

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
import sympy as sp


def radial_equation():
    r, s, q = sp.symbols("r s q", positive=True)
    F = sp.Function("F")(r)
    R = r**s * F
    eigenvalue = q*q-s*s
    ode = r*(1-r)*sp.diff(r*sp.diff(R, r), r) + (eigenvalue-q*q*(1-r))*R
    expected = r*(1-r)*sp.diff(F, r, 2)+(2*s+1)*(1-r)*sp.diff(F, r)+eigenvalue*F
    assert sp.simplify(ode/r**(s+1)-expected) == 0

    x, D = sp.symbols("x D", positive=True)
    unit = 2/D*(1-sp.log(1+D*x)/(D*x))
    b = (1+D*x)*x*sp.diff(unit, x)
    assert sp.simplify(x*sp.diff(b, x)-unit) == 0
    assert sp.limit(unit/x, x, 0) == 1 and sp.limit(unit, x, sp.oo) == 2/D
    assert sp.limit(b/sp.log(D*x), x, sp.oo) == 2/D
    assert sp.simplify((r*(1-r)*sp.diff(r*sp.diff(r*(1-r), r), r)
                        +(3-4*(1-r))*r*(1-r))) == 0
    print("Gauss equation and elementary order-one solution verified exactly;"
          " q=2, s=1 has zero outer value and is excluded by the angular equation.")


def integrate_response(s, q):
    # Initial data from the original equation in t=log(4x), integrated as a
    # two-component first-order system. Check at interior and boundary radii.
    mp.mp.dps = 55
    left = -15.
    y0 = math.exp(left)
    # Multiply E((1+y)ER)+(rho-q²/(1+y))R by (1+y). The regular
    # Frobenius branch is (y/4)^s times a power series with leading one.
    coefficients = [1+0j]
    rho = q*q-s*s
    for k in range(1, 10):
        h = s+k-1
        previous = (2*h*h+h+rho)*coefficients[-1]
        if k > 1:
            h -= 1
            previous += h*(h+1)*coefficients[-2]
        coefficients.append(-previous/(k*(2*s+k)))
    initial = (y0/4)**s*sum(c*y0**k for k,c in enumerate(coefficients))
    initial_b = (1+y0)*(y0/4)**s*sum((s+k)*c*y0**k for k,c in enumerate(coefficients))

    def derivative(t, pair):
        S = 1+math.exp(t)
        return np.array([pair[1]/S, (q*q/S-rho)*pair[0]])

    samples = [-2., 1., 8., 30., 40.]
    result = solve_ivp(derivative, [left, samples[-1]], [initial, initial_b],
                       method="DOP853", t_eval=samples, rtol=1e-13,
                       atol=max(1e-40, abs(initial)*1e-13))
    assert result.success
    errors = []
    for t, value in zip(samples,result.y[0]):
        y = mp.exp(t)
        r = y/(1+y)
        exact = (r/4)**s*mp.hyp2f1(s+q,s-q,1+2*s,r)
        errors.append(abs(value-complex(exact))/max(abs(exact), mp.mpf("1e-50")))
    boundary = 4**(-s)*mp.gamma(1+2*s)/(mp.gamma(1+s-q)*mp.gamma(1+s+q))
    outer_error = abs(result.y[0,-1]-complex(boundary))/abs(boundary)
    slope = (result.y[1,-1]-result.y[1,-2])/(samples[-1]-samples[-2])
    slope_error = abs(slope+complex(rho*boundary))/abs(rho*boundary)
    assert max(errors) < 5e-11 and outer_error < 5e-11 and slope_error < 5e-11
    return float(max(errors)),float(outer_error),float(slope_error)


def hermitian_identity():
    alpha, beta, u, v = sp.symbols("alpha beta u v", positive=True)
    diff = alpha*beta*(u/alpha+v/beta)**2-(u+v)**2
    assert sp.simplify(diff-(beta/alpha-1)*u**2-(alpha/beta-1)*v**2) == 0
    c = Fraction(49,100)
    gap = Fraction(1,10)
    assert 1+1/c == Fraction(149,49)
    assert 2*max(1/c,1/gap) == 20
    assert 2*max(1/c,1/(3*gap)) == Fraction(20,3)
    print("Hermitian volume identity, nonlinear constants 149/49 and 20,"
          " and the three-half-turn constant 20/3 verified.")


def integrated_forms(order):
    # Work on the axisymmetric subspace to test a genuinely nonradial Kähler
    # perturbation with a varying third magnetic field. All test potentials
    # and the needed derivatives vanish at t=+-1.
    t, eta = sp.symbols("t eta", real=True)
    x = sp.exp(t)
    S = 1+4*x
    G = (1-eta**2)/20
    bump = (1-t*t)**6
    p = bump*((1+t/3)*eta+(1-2*t/5)*(3*eta**2-1)/2)
    v = sp.Rational(1,200000)*bump*(eta**2-1+eta*t)
    k = sp.Rational(1,120000)*bump*(eta+eta**3*t)

    def entries(pot):
        b = S*sp.diff(pot,t)
        Lp = -sp.diff(G*sp.diff(pot,eta),eta)
        return [sp.diff(b,t), b-Lp, sp.sqrt(S*G)*sp.diff(pot,t,eta)]

    vals = entries(p)+entries(v)+entries(k)+[
        sp.sqrt(S)*sp.diff(p,t),sp.sqrt(G)*sp.diff(p,eta),
        -sp.diff(G*sp.diff(p,eta),eta),sp.sqrt(S*G)*sp.diff(p,t,eta)]
    points,weights = leggauss(order)
    T,E = np.meshgrid(points,points,indexing="ij")
    X = np.exp(T)
    S0 = 1+4*X
    U,H,M,g1,g2,g3,k1,k2,k3,d1,d2,L,mixed = sp.lambdify((t,eta),vals,"numpy")(T,E)
    density = weights[:,None]*weights[None,:]
    total = lambda a: np.sum(density*a)

    def direct(a,b,m,Bv,Bh,Bm):
        det = a*b-m*m
        trace = (b*U+a*H-2*m*M)/det
        return total(det*trace**2+2*(Bh*d1**2+Bv*d2**2-2*Bm*d1*d2))

    c = .49
    gamma = (1-c)/2
    ref = direct(1,1,0,-2*X,-2*X-gamma,0)
    energy = total(U**2+L**2+2*mixed**2+c*d1**2)
    assert abs(ref-energy) < 3e-10*energy
    a,b,m = 1+g1/X,1+g2/X,g3/X
    eigen_gap = np.sqrt((a-b)**2+4*m*m)
    lo,hi = (a+b-eigen_gap)/2,(a+b+eigen_gap)/2
    assert np.min(lo)>0
    magnetic_gap = np.sqrt((k1-k2)**2+4*k3*k3)
    eps_h = np.max(S0*(1-lo/hi))
    eps_B = np.max((abs(k1+k2)+magnetic_gap)/2)
    varied = direct(a,b,m,-2*X+k1,-2*X-gamma+k2,k3)
    assert (1-(149/49)*eps_h-20*eps_B)*energy < varied
    return ref, varied, eps_h, eps_B


if __name__ == "__main__":
    radial_equation()
    cases = [(1.,0.), (2.,1/3), (1.+.4j,.5)]
    errors = np.max([integrate_response(s,q) for s,q in cases],axis=0)
    print("Independent radial integration: maximum relative interior, outer,"
          " logarithmic-slope errors", *(f"{v:.3e}" for v in errors))
    hermitian_identity()
    first = integrated_forms(44)
    second = integrated_forms(68)
    assert np.allclose(first[:2],second[:2],rtol=5e-13,atol=0)
    print("Integrated geometric and perturbed forms at 68 nodes per coordinate:",
          *(f"{v:.12g}" for v in second[:2]),
          "; sampled weighted distortions", *(f"{v:.6g}" for v in second[2:]))
