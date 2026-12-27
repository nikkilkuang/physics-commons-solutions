"""Spinor descent, quotient isometries and the two explicit spherical fixtures."""

from itertools import product

import mpmath as mp
import sympy as sp


def spin_connection():
    # Euclidean Clifford matrices in the ordered base vierbein of hep-th/0401129.
    eye = sp.eye(2)
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    Z = sp.diag(1, -1)
    pauli = [sp.kronecker_product(X, eye), sp.kronecker_product(Y, eye),
             sp.kronecker_product(Z, X), sp.kronecker_product(Z, Y)]
    spinor = sp.Matrix([0, 1, 1, 0])
    for i, j in product(range(4), repeat=2):
        assert pauli[i]*pauli[j] + pauli[j]*pauli[i] == 2*(i == j)*sp.eye(4)
    J = 2*(-pauli[0]*pauli[3] + pauli[1]*pauli[2])
    assert J*spinor == 4*sp.I*spinor
    assert (J - 4*sp.I*sp.eye(4)).nullspace() == [spinor]

    a, ad, add, ell, alpha = sp.symbols("a a1 a2 ell alpha", positive=True)
    b, bd = 2*a*ad, 2*(ad**2 + a*add)
    # Bracket <[E_i,E_j],E_k> from the Maurer-Cartan relations and radial scales.
    bracket = sp.MutableDenseNDimArray.zeros(4, 4, 4)
    def put(i, j, k, val):
        bracket[i, j, k], bracket[j, i, k] = val, -val
    put(0, 1, 1, -ad/a)
    put(0, 2, 2, -ad/a)
    put(0, 3, 3, -bd/b)
    put(1, 2, 3, b/a**2)
    put(2, 3, 1, 1/b)
    put(3, 1, 2, 1/b)
    # Koszul determines <nabla_i E_k,E_j> without guessing a connection.
    for i in range(4):
        omega = sp.zeros(4)
        for j in range(4):
            for k in range(j+1, 4):
                conn = (bracket[i,k,j] - bracket[k,j,i] + bracket[j,i,k])/2
                omega += conn * pauli[j]*pauli[k]/2
        covariant = sp.simplify(omega*spinor)
        target = sp.zeros(4, 1)
        if i == 3:
            target = sp.I*(4*ad**2 + 2*a*add - 1)*spinor/(2*b)
        assert sp.simplify(covariant-target) == sp.zeros(4, 1)
    radial = {ad**2: a**2/ell**2 + (1+alpha/ell**2)/4, add: a/ell**2}
    assert sp.simplify((4*ad**2+2*a*add-1).subs(radial) -
                       (6*a**2+alpha)/ell**2) == 0
    # Independent FI contraction of the three angular Maxwell potentials.
    mu = sp.symbols("mu0:3", positive=True)
    U = [sum(9*sp.Rational(1,3)*(4*a**2/3+2*mu[k]/3)/(4*ell)
             for j,k in product(range(3), repeat=2) if len({i,j,k}) == 3)
         for i in range(3)]
    assert sp.simplify(sum(U)/ell - (6*a**2+sum(mu))/ell**2) == 0
    print("Kähler-projected complex spinor dimension 1; four spin-connection rows and independent FI contraction agree.")


def mult(q, p):
    w,x,y,z = q
    v,h,j,k = p
    return (w*v-x*h-y*j-z*k, w*h+x*v+y*k-z*j,
            w*j+y*v+z*h-x*k, w*k+z*v+x*j-y*h)


def conjugate(q):
    return (q[0], -q[1], -q[2], -q[3])


def quaternion_action():
    axes = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    group = {tuple(sign*v for v in unit) for unit in axes for sign in [-1,1]}
    assert {mult(q,p) for p in group for q in group} == group
    linear = lambda q: sp.Matrix.hstack(*[sp.Matrix(mult(x,q)) for x in axes])
    for q in group:
        right = linear(q)
        assert right.T*right == sp.eye(4) and right.det() == 1
        if q != axes[0]:
            assert (right-sp.eye(4)).det() != 0
    rot = []
    for q in group:
        rot.append(sp.Matrix.hstack(*[
            sp.Matrix(mult(mult(q,u),conjugate(q))[1:]) for u in axes[1:]
        ]))
    common = sp.Matrix.vstack(*[m-sp.eye(3) for m in rot])
    assert common.rank() == 3 and len({tuple(m) for m in rot}) == 4
    # Quotient isotropies of the Hopf base from the actual rotation matrices.
    poles = {tuple(sign*v for v in q[1:]) for q in axes[1:] for sign in [-1,1]}
    distinct = {tuple(m):m for m in rot}.values()
    orbits = {frozenset(tuple(m*sp.Matrix(v)) for m in distinct) for v in poles}
    orders = sorted(4//len(o) for o in orbits)
    assert orders == [2,2,2]
    print("Q8 order 8; free right action; adjoint fixed dimension 0; Hopf-base cone orders",orders)


def berger_ricci():
    # Koszul and curvature for the invariant horizon metric diag(A,A,B).
    h,v = sp.symbols("h v", positive=True)
    lengths = [h,h,v]
    C = [[[sp.LeviCivita(i,j,k)*lengths[k]/(lengths[i]*lengths[j])
           for k in range(3)] for j in range(3)] for i in range(3)]
    conn = [[[(C[i][j][k]-C[j][k][i]+C[k][i][j])/2
              for k in range(3)] for j in range(3)] for i in range(3)]
    ric = sp.Matrix(3,3,lambda j,k:sp.factor(sum(
        conn[j][k][m]*conn[i][m][i] - conn[i][k][m]*conn[j][m][i]
        - C[i][j][m]*conn[m][k][i] for i,m in product(range(3),repeat=2)
    )))
    horizontal = (2*h**2-v**2)/(2*h**4)
    vertical = v**2/(2*h**4)
    assert sp.simplify(ric-sp.diag(horizontal,horizontal,vertical)) == sp.zeros(3)
    print("Berger Ricci eigenvalue difference =",sp.factor(vertical-horizontal))


def model_functions(mu, rad, ell=1):
    x = rad**2
    alpha = sum(mu)
    pair = sum(mu[i]*mu[(i+1)%3] for i in range(3))
    triple = mp.fprod(mu)
    f = mp.root(mp.fprod([x/(x+t) for t in mu]),3)
    g = 1+(alpha+x)/ell**2
    w = -x*(1+alpha/x+pair/(2*x*x))/(2*ell)
    # Use the metric identity, independently of its regular expanded coefficients.
    h = g/f**3 - 4*w**2/x
    return f, g, h


def fixtures():
    mp.mp.dps = 90
    worst = mp.mpf(0)
    for mu, target in [((1,1,1),sp.Rational(7,4)), ((1,2,3),sp.Rational(47,24))]:
        i1,i2,i3 = sum(mu), sum(mu[j]*mu[(j+1)%3] for j in range(3)), sp.prod(mu)
        D = i3*(1+i1)-sp.Rational(i2**2,4)
        assert D/i3 == target
        t = sp.symbols("t", positive=True)   # t=R^2, radius squared
        f3inv = sp.prod(t+q for q in mu)/t**3
        w = -t*(1+i1/t+i2/(2*t**2))/2
        h = sp.factor((1+i1+t)*f3inv-4*w**2/t)
        raw = sp.expand(h)
        assert all(c > 0 for c in sp.Poly(sp.cancel(t**3*raw),t).all_coeffs())
        assert sp.limit(t**3*h,t,0) == D
        assert sp.limit(sp.cancel(h/f3inv),t,0) == target
        x = [sp.real_root(i3,3)/q for q in mu]
        assert sp.simplify(sp.prod(x)-1) == 0
        # Independently integrate the coordinate area density of a tiny exterior cut.
        radius = mp.mpf("1e-30")
        f,g,hnum = model_functions(mu,radius)
        h2 = radius**2/(4*f)
        v2 = radius**2*f**2*hnum/4
        def density(theta):
            # det of the actual theta,psi,phi metric, including the Hopf cross term
            c,s = mp.cos(theta),mp.sin(theta)
            return mp.sqrt(h2*(h2*s*s*v2 + v2*v2*c*c - (v2*c)**2))
        area = (2*mp.pi)*(4*mp.pi)*mp.quad(density,[0,mp.pi/2,mp.pi])/8
        expected = mp.pi**2*mp.sqrt(mp.mpf(str(D.p))/int(D.q))/4
        err = abs(area/expected-1)
        worst = max(worst,err)
        assert err < mp.mpf("1e-57")
        assert abs(v2/h2-mp.mpf(int(target.p))/int(target.q)) < mp.mpf("1e-57")
        print("mu",mu,"determinant",D,"fiber/horizontal metric ratio",target,
              "area/pi^2 on Q8 =",sp.sqrt(D)/4)
    print("Largest relative area discrepancy at R=1e-30:",mp.nstr(worst,9))


if __name__ == "__main__":
    spin_connection()
    quaternion_action()
    berger_ricci()
    fixtures()
