"""Charge restrictions for purely magnetic and locally homogeneous horizons.

The conventions are those of 0708.3695 and hep-th/0601156.  The independent
flux integrals below use the full metric in ingoing null coordinates.
"""

from itertools import combinations

import mpmath as mp
import sympy as sp


def pairing_matrix(coefficients):
    a, b, c = coefficients
    return sp.Matrix([[0, c, b], [c, 0, a], [b, a, 0]])


def charge_projection(flux):
    """Return the electric covector and the part with zero restriction."""
    p = sp.Matrix(flux)
    one = sp.ones(3, 1)
    operator = pairing_matrix(p)
    if operator.det() == 0:
        beta = operator.nullspace()[0]
        removed = sp.zeros(3)
    elif sum(p) == 0:
        beta = operator.inv() * one
        index = next(i for i in range(3) if p[i] != 0)
        h = sp.eye(3)[:, index] / p[index]
        removed = one * h.T + h * one.T
    else:
        beta = operator.inv() * (sum(p) * one)
        removed = one * one.T
    neutral = (pairing_matrix(beta) - removed).applyfunc(sp.simplify)
    assert beta != sp.zeros(3, 1)
    assert (neutral * p).applyfunc(sp.simplify) == sp.zeros(3, 1)
    return beta, neutral


def exact_projection_tests():
    a, b, c = sp.symbols('a b c', nonzero=True)
    p = sp.Matrix([a, b, c])
    one = sp.ones(3, 1)
    L = pairing_matrix(p)
    assert sp.expand(L.det() - 2*a*b*c) == 0
    generic = L.inv() * one
    assert (pairing_matrix(generic) * p - one).applyfunc(sp.factor) == sp.zeros(3, 1)
    assert charge_projection([1, 1, 1])[0] == sp.Rational(3, 2) * one
    cases = [
        ([1, 1, 1], [1, 2, -5]),
        ([1, 1, 1], [1, 1, -2]),
        ([1, 1, 1], [0, 1, 2]),
        ([2, 3, 5], [0, 1, -1]),
        ([1, sp.sqrt(2), sp.sqrt(3)], [3, 2, -1]),
    ]
    for units, integers in cases:
        diag = sp.diag(*units)
        n = sp.Matrix(integers)
        p = diag*n
        beta, neutral = charge_projection(p)
        # Check the factorization in combinations whose periods are rational.
        basis = sp.Matrix.hstack(*n.T.nullspace())
        columns = diag.inv() * basis
        left = (columns.T * columns).inv() * columns.T
        gram = (left * neutral * left.T).applyfunc(sp.simplify)
        assert (columns * gram * columns.T - neutral).applyfunc(sp.simplify) == sp.zeros(3)
        wa, wb = sp.symbols('wa wb')
        change = sp.Matrix([wa, wb, -wa-wb])
        assert sp.simplify(beta.dot(pairing_matrix(p)*change)) == 0
    return len(cases)


def tube_integrals():
    """Integrate three actual curvature products with an angular screw motion."""
    mp.mp.dps = 60
    nodes, weights = mp.gauss_quadrature(7, 'legendre')
    wilson = [mp.mpf(2)/7, -mp.mpf(5)/13, mp.mpf(5)/13-mp.mpf(2)/7]
    twist = mp.sqrt(2)
    worst = mp.mpf(0)
    for flux in [(1, 2, -5), (1, 1, -2), (0, 1, 2)]:
        values = [mp.mpf(0)]*3
        for s, wr in zip(nodes, weights):
            r = (s+1)/2
            for x, wx in zip(nodes, weights):
                # Potentials multiply dt and dphi. Smooth polar correction
                # terms vanish on both ends. The monopole requires two gauges.
                def coeff(u, v, i):
                    bump = u*(1-u)*(1-v*v)
                    at = u*(wilson[i] + twist*flux[i]*v) + (i+1)*bump
                    ap = flux[i]*v/2 + (i+2)*bump*(1+v*v)
                    return at, ap
                slope = []
                for i in range(3):
                    slope.append([mp.diff(lambda u: coeff(u,x,i)[0], r),
                                  mp.diff(lambda v: coeff(r,v,i)[0], x),
                                  mp.diff(lambda u: coeff(u,x,i)[1], r),
                                  mp.diff(lambda v: coeff(r,v,i)[1], x)])
                for i in range(3):
                    j, k = (i+1)%3, (i+2)%3
                    ur, ux, vr, vx = slope[j]
                    sr, sx, tr, tx = slope[k]
                    values[i] += wr*wx*(ur*tx+vx*sr-vr*sx-ux*tr)/2
        expected = [flux[(i+1)%3]*wilson[(i+2)%3] +
                    flux[(i+2)%3]*wilson[(i+1)%3] for i in range(3)]
        beta, _ = charge_projection(flux)
        assert max(abs(a) for a in values) > mp.mpf('.2')
        worst = max(worst, *(abs(a-b) for a,b in zip(values, expected)),
                    abs(sum(mp.mpf(str(t.p))/int(t.q)*val for t,val in zip(beta,values))))
    assert worst < mp.mpf('1e-53')
    return worst


def mapping_torus_cap():
    r, theta = sp.symbols('r theta', real=True)
    twist, extra = sp.symbols('twist extra', real=True)
    at = twist*(sp.cos(theta)+extra)*r**2
    ap = sp.cos(theta)
    wedge = 2*(at.diff(r)*ap.diff(theta)-at.diff(theta)*ap.diff(r))
    integral = sp.integrate(wedge, (r,0,1), (theta,0,sp.pi))/(2*sp.pi)
    assert sp.simplify(integral+2*twist*extra/sp.pi) == 0
    # Integrate the non-centered connection as well as the physical one.
    for extra_value in [0, 1]:
        alpha = mp.pi*mp.sqrt(2)
        density = lambda x: -mp.sin(x)*(mp.cos(x)+extra_value)*alpha/mp.pi
        direct = mp.quad(density, [0,mp.pi])
        assert abs(direct + 2*mp.sqrt(2)*extra_value) < mp.mpf('1e-53')
    # Rotations of an oriented flat two-torus preserve a lattice. Compare
    # the five traces in [-2,2] with actual lattice automorphisms.
    generators = [sp.eye(2), -sp.eye(2), sp.Matrix([[0,-1],[1,-1]]),
                  sp.Matrix([[0,-1],[1,0]]), sp.Matrix([[0,-1],[1,1]])]
    orders = [next(k for k in range(1,7) if a**k == sp.eye(2)) for a in generators]
    assert sorted(orders) == [1,2,3,4,6]


def homogeneous_formula(fields, delta, speed):
    total = sum(fields)
    b = [-x*(total-2*x)/delta for x in fields]
    electric = [delta*(1/fields[i] - b[(i+1)%3]*b[(i+2)%3])/2
                for i in range(3)]
    angular = speed*(-2*total - 2*delta*b[0]*b[1]*b[2])
    return electric, angular


def spherical_cross_check():
    x, y, delta = sp.symbols('x y delta', positive=True)
    fields = [x, y, 1/(x*y)]
    total = sum(fields)
    curvature = delta**2 + total**2 - 4*sum(a*b for a,b in combinations(fields,2))
    mu = [4/(curvature*a) for a in fields]
    q, j = homogeneous_formula(fields, delta, 2*delta/curvature)
    # From the homogeneous metric its volume is 16*pi^2*delta/curvature^2.
    for i in range(3):
        a, b, c = mu[i], mu[(i+1)%3], mu[(i+2)%3]
        reference = a+(a*b+a*c-b*c)/2
        assert sp.factor(8*delta*q[i]/curvature**2 - reference) == 0
    reference = sum(a*b for a,b in combinations(mu,2)) + 2*sp.prod(mu)
    assert sp.factor(4*delta*j/curvature**2 + reference) == 0


def nonspherical_density_test():
    samples = [
        ([1,1,1], mp.sqrt(3), True),
        ([1,1,1], mp.mpf('0.9'), False),
        ([mp.mpf(6)/5,mp.mpf(5)/4,mp.mpf(2)/3], -mp.mpf('0.7'), False),
    ]
    worst = mp.mpf(0)
    for fields, delta, nil in samples:
        fields = list(map(mp.mpf, fields))
        total = sum(fields)
        curv = delta**2 + total**2 - 4*sum(a*b for a,b in combinations(fields,2))
        assert abs(curv) < mp.mpf('1e-55') if nil else curv < 0
        speed = mp.mpf(7)/5
        coeff = [-a*(total-2*a)/delta for a in fields]
        def chart(coord):
            v,r,z,x,y = coord
            if nil:
                one = mp.matrix([1,delta*y/2,-delta*x/2])
                scale = 1
            else:
                one = mp.matrix([1,0,delta/(abs(curv)*x)])
                scale = 1/(abs(curv)*x*x)
            gamma = one*one.T + mp.diag([0,scale,scale])
            g = mp.zeros(5)
            g[0,0],g[0,1],g[1,0] = -delta**2*r*r,1,1
            for i in range(3):
                g[0,i+2] = g[i+2,0] = -total*r*one[i]
                for j in range(3):
                    g[i+2,j+2] = gamma[i,j]
            potentials = [mp.matrix([delta*a*r,0,*list(b*one)]) for a,b in zip(fields,coeff)]
            return g, potentials
        point = [mp.mpf(0),mp.mpf(0),mp.mpf(0),mp.mpf(4)/3,mp.mpf(2)/9]
        def exterior(covector):
            def partial(i,j):
                return mp.diff(lambda val: covector(point[:i]+[val]+point[i+1:])[j],point[i])
            return mp.matrix([[partial(i,j)-partial(j,i) for j in range(5)] for i in range(5)])
        g, pots = chart(point)
        inv = g**-1
        volume = mp.sqrt(abs(mp.det(g)))
        curvatures = [exterior(lambda xx, i=i: chart(xx)[1][i]) for i in range(3)]
        dm = exterior(lambda xx: speed*chart(xx)[0][:,2])
        def star(form):
            return volume*(inv * form * inv.T)[0,1]
        def wedge(a,f):
            return a[2]*f[3,4]+a[3]*f[4,2]+a[4]*f[2,3]
        E = [star(f)/(2*a*a) for f,a in zip(curvatures,fields)]
        charges, angular = [], star(dm)
        for i in range(3):
            j,k = (i+1)%3,(i+2)%3
            cs = wedge(pots[j],curvatures[k]) + wedge(pots[k],curvatures[j])
            charges.append((E[i]+cs/4)/volume)
            angular += speed*pots[i][2]*(2*E[i]+cs/3)
        expected, expected_j = homogeneous_formula(fields,delta,speed)
        worst = max(worst, *(abs(u-v) for u,v in zip(charges,expected)),
                    abs(angular/volume-expected_j))
    assert worst < mp.mpf('1e-53')
    return worst


def signed_spinor_test():
    I = sp.I
    sx, sy, sz = sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-I],[I,0]]), sp.diag(1,-1)
    prod = sp.kronecker_product
    gamma = [prod(sz,sp.eye(2)), I*prod(sx,sx), I*prod(sx,sy), I*prod(sx,sz), I*prod(sy,sp.eye(2))]
    assert [g*g for g in gamma] == [sp.eye(4)]+[-sp.eye(4)]*4
    R = sp.Matrix([[0,1],[-1,0]])
    S = prod(sp.diag(I,-I),sp.eye(4))
    def operators(matrices, sign):
        g0,g1,g2,g3,g4 = matrices
        odd = g1*g2*g4-4*g2
        grav = prod(sp.eye(2),sign*odd) + prod(R,2*g0-3*sign*sp.eye(4))
        dil = prod(sp.eye(2),sign*g2*g3+3*g1) + prod(R,sp.eye(4))
        return grav, dil
    old = operators(gamma,1)
    new = operators([-g for g in gamma],-1)
    assert new[0]*S == S*old[0] and new[1]*S == -S*old[1]
    # The comparison is in a time-oriented Dirac frame.
    for g in gamma:
        assert S.H*prod(sp.eye(2),(-gamma[0])*(-g))*S == prod(sp.eye(2),gamma[0]*g)
    assert S.H*prod(sp.eye(2),-gamma[0])*S == -prod(sp.eye(2),gamma[0])


if __name__ == '__main__':
    count = exact_projection_tests()
    residual = tube_integrals()
    mapping_torus_cap()
    spherical_cross_check()
    independent = nonspherical_density_test()
    signed_spinor_test()
    print('Magnetic charge projection in all ranks and', count, 'flux/unit fixtures.')
    print('Nine tube curvature products and their charge projections; maximum discrepancy', mp.nstr(residual,7))
    print('Twisted sphere cap integral is zero; added constant connection gives -2*sqrt(2).')
    print('Flat rotational orders 1, 2, 3, 4, 6; signed Clifford and current transformations exact.')
    print('Original KLR homogeneous charges exact. Three independent Nil/hyperbolic five-metric checks; maximum discrepancy', mp.nstr(independent,7))
