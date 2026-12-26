"""Symbolic axial index test and independent nonlinear Maxwell background checks."""
from functools import lru_cache

import numpy as np
import sympy as sy
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_bvp
from scipy.optimize import brentq

from quadrupole_stable_check import axial_profile, parameters
from stable_jacobi import potential_jet


def algebra():
    r = sy.symbols('r', real=True)
    h, u = (sy.Function(name)(r) for name in ('h', 'u'))
    U = sy.Function('U')(u)
    H = h.diff(r)/h
    up = u.diff(r)
    j = sy.symbols('j')
    hp2 = 1+h**2*(U/2+3*up**2/4)
    hpp = h*(U/2-3*up**2/4)
    upp = -2*H*up-U.diff(u)/3

    def reduce(expr):
        expr = expr.subs(u.diff(r, 3), upp.diff(r))
        expr = expr.subs(u.diff(r, 2), upp).subs(h.diff(r, 2), hpp)
        return sy.factor(expr.expand().subs(h.diff(r)**2, hp2))

    def jac(q, eigen):
        return -(h**2*q.diff(r)).diff(r)/h**2 + (eigen/h**2-U.diff(u, 2)/3+3*up**2)*q

    assert reduce(jac(h**2, 6)+h**2*(4*U+U.diff(u, 2)/3)) == 0
    assert reduce(jac(up, 2)) == 0
    s, a = sy.symbols('s a')
    pot = 12*s*sy.exp(-2*u)-8*sy.exp(-3*u)+6*sy.exp(-4*u)+36*a*sy.exp(-6*u)
    assert sy.expand(4*pot+pot.diff(u, 2)/3+7*pot.diff(u)/3
                     -8*s*sy.exp(-2*u)-72*a*sy.exp(-6*u)) == 0
    assert reduce(h**6*U.diff(u)/3+ (h**6*up).diff(r)-4*h**5*h.diff(r)*up) == 0
    discriminant = sy.discriminant(7-7*r+8*s*r**2, r)
    assert sy.solve(discriminant, s) == [sy.Rational(7, 32)]

    # Reduce the exact ADM curvature, scalar kinetic term and potential. Y^2
    # integrates to one on the leaf, |dY|^2 to j. For the Hessian alone the
    # angular Taylor variable below can absorb Y after the leaf integration.
    t = sy.symbols('t')
    d, c, q, z = (sy.Function(name)(r) for name in ('D', 'C', 'q', 'z'))
    density = (2*sy.exp(t*d)*(1+j*t*c)
               +h**2*sy.exp(t*(2*c-d))*(2*(H+t*c.diff(r))**2
                                           -sy.Rational(3, 2)*(up+t*q.diff(r))**2)
               +h**2*sy.exp(t*(2*c+d))*(U+t*U.diff(u)*q+t**2*U.diff(u, 2)*q**2/2)
               -sy.Rational(3, 2)*j*t**2*q**2)
    variation = density.diff(t, 2).subs(t, 0)
    def put(D,C,Q):
        return variation.subs({d:D,c:C,q:Q}, simultaneous=True).doit()
    residual = (put(0,c,q) - 4*h**2*(c.diff(r)+sy.Rational(3,2)*up*q)**2
                + 3*(h**2*q.diff(r)**2+(j-h**2*U.diff(u,2)/3+3*h**2*up**2)*q**2))
    boundary = 8*h**2*H*c**2-12*h**2*up*c*q
    assert reduce(residual-boundary.diff(r)) == 0

    ccross = (put(z,z+c,z)-put(0,c,0)-put(z,z,z))/2
    expect = 4*h**2*c.diff(r)*z.diff(r)+((6*up-4*H)*h**2*c.diff(r)+2*(j-2)*c)*z
    # Integration by parts of the terms involving c z' (one scalar derivative
    # and the radial curvature term) in the unexpanded cross row.
    boundary = sy.factor((ccross-expect).expand().coeff(z.diff(r))*z)
    assert reduce(ccross-expect-boundary.diff(r)) == 0
    qcross = (put(z,z,z+q)-put(0,0,q)-put(z,z,z))/2
    qrow = -3*h**2*q.diff(r)*z.diff(r) + (-3*h**2*up*q.diff(r)
           + h**2*(3*U.diff(u)+U.diff(u, 2))*q-3*j*q)*z
    assert reduce(qcross-qrow) == 0
    print("Exact ADM Hessian, physical warp cross row, both Jacobi identities,"
          " weighted potential identity, and discriminant 7/32 verified.")


@lru_cache(maxsize=8)
def maxwell_shot(amplitude, bracket):
    def mismatch(s):
        return axial_profile(amplitude, s, 0., tolerance=8e-14).y[3,-1]
    sigma = brentq(mismatch, *bracket, xtol=3e-15)
    return amplitude, sigma, 0.


def independent_profile(shot, ode):
    """Collocate in conformal polar distance. Vary the curvature parameter and
    equator length with the pole value fixed; impose both smooth equator rows."""
    w0 = 3*shot[0]
    start = 1e-5
    grid = np.linspace(start, 1, 161)
    length = ode.t[-1]
    initial = ode.sol(length*grid)[:4]
    def rhs(t, y, p):
        h, hp, w, wp = y
        S, Sp, _ = potential_jet(w, p[0], parameters(p[0], 0.))
        return p[1]*np.array([hp,h*(S/2-.75*wp**2),wp,-Sp/3-2*hp*wp/h])
    def bc(left,right,p):
        rr = start*p[1]
        U, Up, _ = potential_jet(w0,p[0],parameters(p[0], 0.))
        return np.r_[left-np.array([rr+U*rr**3/12,1+U*rr**2/4,
                                    w0-Up*rr**2/18,-Up*rr/9]),right[1],right[3]]
    ans = solve_bvp(rhs,bc,grid,initial,p=(shot[1]*1.0002,length*.9999),
                    tol=8e-10,bc_tol=6e-13,max_nodes=9000)
    assert ans.success, ans.message
    return ans


def numerical(shot):
    amp, sigma, coupling = shot
    bg = axial_profile(*shot, initial_radius=5e-6, tolerance=8e-14, dense=True)
    collocation = independent_profile(shot,bg)
    ell_eq = bg.t[-1]
    def evaluate(h,hp,w,wp,wt):
        U, Up, Upp = potential_jet(w,sigma,parameters(sigma,coupling))
        q = h**2
        raw = np.dot(wt, h**2*(2*h*hp)**2
                     +(6+h**2*(-Upp/3+3*wp**2))*q*q)
        on_shell = -np.dot(wt, h**6*(4*U+Upp/3))
        by_parts = np.dot(wt,28*h**5*hp*wp-8*sigma*h**6*np.exp(-2*w))
        norm = np.dot(wt,h**2*q*q)
        return np.array([raw,on_shell,by_parts])/norm
    nodes,wt = leggauss(128)
    t = (nodes+1)/2
    h,hp,w,wp = bg.sol(t*ell_eq)[:4]
    first = evaluate(h,hp,w,wp,wt*ell_eq/2)
    second = evaluate(*collocation.sol(t),wt*collocation.p[1]/2)
    discrepancy = max(np.ptp(first),np.ptp(second),np.max(abs(first-second)))
    assert abs(collocation.p[0]-sigma) < 1e-9
    assert np.max(hp*wp) < 0
    assert max(first)<0 and discrepancy < 9e-9
    actual_contrast = w[0]-bg.y[2,-1]
    print(f"Maxwell pole w={3*amp:.3f}, reference sigma={sigma:.10f}, "
          f"log field contrast={3*amp-bg.y[2,-1]:.9f}, stationary trial={first[0]:.9f}, "
          f"shooting/collocation/form disagreement {discrepancy:.2g}.")
    assert abs(3*amp-bg.y[2,-1]-actual_contrast)<2e-6


if __name__ == '__main__':
    algebra()
    for amp, bracket in ((.015,(.035,.10)),(.12,(.50,1.)),(.2,(2.,5.))):
        numerical(maxwell_shot(amp,bracket))
