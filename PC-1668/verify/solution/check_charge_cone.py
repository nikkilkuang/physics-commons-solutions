"""Certify the three energy/spin directions for a fixed rotating Kerr shell."""
from fractions import Fraction as F
from math import isqrt

import numpy as np
import sympy as sp
from scipy.optimize import linprog
from scipy.special import roots_legendre


A = F(3, 5)
RADIAL_PARAMETERS = (F(11, 10), F(48), F(52))
SIGNS = (1, -1, 1)


def sqrt_box(q):
    scale = 10**9
    k = isqrt(q.numerator*scale**2//q.denominator)
    lo, hi = F(k, scale), F(k+1, scale)
    assert lo*lo <= q <= hi*hi
    return lo, hi


def equator(t, sign):
    radius = 1+F(2, 5)*(t+1/t)
    root = F(2, 5)*(t-1/t)
    u = radius**2+A**2
    area = u**2-A**2*root**2
    energy = (radius**2*root-2*sign*A*radius)/area
    # An independent expression follows from the two null angular
    # velocities of the four-metric, without using the spatial lapse.
    opposite_root = (A-sign*root)/(u-sign*A*root)
    assert root**2 == radius**2-2*radius+A**2
    assert energy == -sign*opposite_root
    return radius, energy


def box(radius, sign):
    a, b = radius-F(1, 10000), radius+F(1, 10000)
    sine2 = 1-F(1, 100)**2
    sine_min, _ = sqrt_box(sine2)
    dl, dh = (r*r-2*r+A*A for r in (a, b))
    area_lo = (a*a+A*A)**2-A*A*dh
    area_hi = (b*b+A*A)**2-A*A*dl*sine2
    assert a > F(9, 5) and area_lo > 0 and dl > 0
    speed_lo = sqrt_box(dl)[0]*a*a/area_hi
    speed_hi = sqrt_box(dh)[1]*(b*b+A*A*(1-sine2))/(sine_min*area_lo)
    shift_lo, shift_hi = -2*A*b/area_lo, -2*A*a/area_hi
    shifts = sorted([sign*shift_lo, sign*shift_hi])
    return speed_lo+shifts[0], speed_hi+shifts[1]


def integrated_energy(radius, sign, count):
    # Compute directly from the tt, t-phi and phi-phi components of the
    # spacetime metric. A smooth bump is averaged in physical volume.
    points, weights = roots_legendre(count)
    r = float(radius)+points[:, None]/10000
    z = points[None, :]/100
    a = float(A)
    sine2 = 1-z*z
    sigma = r*r+a*a*z*z
    delta = r*r-2*r+a*a
    gtt = -(1-2*r/sigma)
    gtphi = -2*r*a*sine2/sigma
    gphiphi = sine2*(r*r+a*a+2*r*a*a*sine2/sigma)
    energy = (sign*gtphi+np.sqrt(gtphi**2-gtt*gphiphi))/gphiphi
    bump = np.exp(-1/(1-points**2))
    angular_weights = np.outer(weights*bump**2, weights*bump**2)
    measure = angular_weights*sigma/np.sqrt(delta*sine2)
    return np.sum(energy*measure)/np.sum(measure)


def flux_interpolation():
    r, z, phi = sp.symbols('r z phi', real=True)
    coords = (r, z, phi)
    v = 1-z*z
    # Every angular factor is smooth across both poles. v*dphi is the
    # smooth form x*dy-y*dx on the unit sphere.
    initial = sp.Matrix([r*v*sp.sin(2*phi), (1+r)*v*sp.cos(2*phi), r*r*z*v])

    def exterior_derivative(a):
        return sp.Matrix(3, 3, lambda i, j:
                         a[j].diff(coords[i])-a[i].diff(coords[j]))

    difference = exterior_derivative(initial)
    primitive = sp.zeros(3, 1)
    for i in (1, 2):
        primitive[i] = initial[i].subs(r, 0)+sp.integrate(difference[0, i], (r, 0, r))
    assert (exterior_derivative(primitive)-difference).applyfunc(sp.simplify) == sp.zeros(3)
    step = r**3*(10-15*r+6*r**2)
    electromagnetic = exterior_derivative(step*primitive)
    q = sp.symbols('q')
    electromagnetic[1, 2] += q
    electromagnetic[2, 1] -= q
    divergence = sum(electromagnetic[(i+1) % 3, (i+2) % 3].diff(coords[i])
                     for i in range(3))
    assert sp.simplify(divergence) == 0
    flux = sp.integrate(electromagnetic[1, 2], (phi, 0, 2*sp.pi), (z, -1, 1))
    assert sp.simplify(flux-4*sp.pi*q) == 0

    # Integrate the pullback two-form on an independent, nonradial graph.
    values = sp.lambdify((r, z, phi, q),
                         [electromagnetic[1, 2], electromagnetic[0, 2],
                          electromagnetic[1, 0]], 'numpy')
    nodes, weights = roots_legendre(52)
    lat = nodes[:, None]
    az = np.arange(72)[None, :]*(2*np.pi/72)
    graph = .5+.1*(1-lat**2)*np.cos(2*az)
    dr_z = -.2*lat*np.cos(2*az)
    dr_phi = -.2*(1-lat**2)*np.sin(2*az)
    leaf, radial_phi, z_radial = values(graph, lat, az, .35)
    measured = weights@np.mean(leaf+dr_z*radial_phi+dr_phi*z_radial, axis=1)/2
    assert abs(measured-.35) < 5e-14
    print('Closed-form radial primitive agrees identically, period is exactly 4*pi*q; '
          f'nonradial graph flux divided by 4*pi is {measured:.12g}.')


def maxwell_densities():
    e = np.array([.61, -.25, .17])
    b = np.array([-.34, .45, .73])
    g = np.array([[1.41, .26, -.12], [.26, 1.16, .05], [-.12, .05, 1.33]])
    h = np.array([[.13, -.21, .14], [-.21, .18, .07], [.14, .07, -.17]])

    def geometric(metric, scale):
        # Use an orthonormal frame, then pull the momentum covector back.
        frame = np.linalg.cholesky(metric).T
        volume = np.linalg.det(frame)
        E, B = [frame@(x*scale/volume) for x in (e, b)]
        return (2*volume*(E@E+B@B), 2*volume*(frame.T@np.cross(E, B)))

    volume = np.sqrt(np.linalg.det(g))
    energy = e@g@e+b@g@b
    derivative = 2*(e@h@e+b@h@b-.5*np.trace(np.linalg.solve(g, h))*energy)/volume
    remainders = []
    for amplitude in (1/8, 1/16, 1/32, 1/64):
        scalar, momentum = geometric(g+amplitude*h, amplitude)
        assert np.linalg.norm(momentum/amplitude**2-2*np.cross(e, b)) < 2e-15
        linear = (scalar-2*amplitude**2*energy/volume)/amplitude**3
        remainders.append(abs(linear-derivative))
    assert all(.48 < y/x < .52 for x, y in zip(remainders, remainders[1:]))
    # Check the metric derivative independently from the power law.
    s = 1e-5
    direct = (geometric(g+s*h, 1)[0]-geometric(g-s*h, 1)[0])/(2*s)
    assert abs(direct-derivative) < 9e-11
    print('Maxwell stress in the densitized covector constraints: momentum is '
          'metric-independent and the metric error for amplitude-sized fields is cubic.')


def charged_rings():
    # Rational points of a^2+Q^2+k^2=M^2. The first has a strong
    # electric field; in the second the rotation is especially small.
    for u, v in [(F(1, 4), F(3, 5)), (F(1, 1000), F(2, 3))]:
        den = 1+u*u+v*v
        a, charge, gap = 2*u/den, 2*v/den, (1-u*u-v*v)/den
        assert gap > 0 and a*a+charge*charge+gap*gap == 1
        prices = []
        for t, sign in [(1+a/100, 1), (100/a, -1), (120/a, 1)]:
            radius = 1+gap*(t+1/t)/2
            root = gap*(t-1/t)/2
            U = radius*radius+a*a
            D = U*U-a*a*root*root
            price = (radius*radius*root-sign*a*(2*radius-charge*charge))/D
            assert price == -sign*(a-sign*root)/(U-sign*a*root)
            prices.append(price)
        assert prices[0]+prices[1] < 0 < prices[1]+prices[2]
        print(f'Charged shell with a={a}, |Q|={charge}, '
              'two balanced energy signs '+', '.join(
                  f'{float(x):+.8g}' for x in (prices[0]+prices[1], prices[1]+prices[2]))+'.')


def main():
    centers = [equator(t, s) for t, s in zip(RADIAL_PARAMETERS, SIGNS)]
    assert [e for _, e in centers] == [F(-2475, 16861), F(2280, 48413), F(650, 14919)]
    energies = []
    for i, ((radius, energy), sign) in enumerate(zip(centers, SIGNS)):
        lo, hi = box(radius, sign)
        if i == 0:
            assert hi < -F(1, 8)
        else:
            assert F(1, 32) < lo and hi < F(1, 16)
        fine = integrated_energy(radius, sign, 60)
        assert float(lo) < fine < float(hi)
        assert abs(fine-integrated_energy(radius, sign, 42)) < 2e-11
        energies.append(fine)
        scale = 10**8
        lower = (lo*scale).__floor__()/scale
        upper = (hi*scale).__ceil__()/scale
        print(f'r={radius}, s={sign:+d}, point energy={energy}, '
              f'certified box [{lower:.8f}, {upper:.8f}], mean={fine:.10f}')

    e1, e2, e3 = [e for _, e in centers]
    w1, w2, w3 = e2+e3, e3-e1, -e1-e2
    assert min(w1, w2, w3) > 0
    assert e1*w1+e2*w2+e3*w3 == 0 and w1-w2+w3 == 0
    assert -e1-e2 > F(1, 16)

    matrix = np.array([energies, SIGNS])
    for angle in np.arange(64)*(2*np.pi/64):
        target = [np.cos(angle), np.sin(angle)]
        result = linprog(np.ones(3), A_eq=matrix, b_eq=target,
                         bounds=(.001, None), method='highs')
        assert result.success and np.linalg.norm(matrix@result.x-target) < 4e-13
    adverse = linprog(np.ones(2), A_eq=matrix[:, 1:], b_eq=[-1., 0.],
                      bounds=(0, None), method='highs')
    assert adverse.status == 2
    print('Three positive amplitudes span all charge directions. With the '
          'ergoregion packet removed, negative mass at zero net spin is infeasible.')
    flux_interpolation()
    maxwell_densities()
    charged_rings()


if __name__ == '__main__':
    main()
