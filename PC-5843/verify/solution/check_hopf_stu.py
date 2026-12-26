"""Exact and numerical checks for the homogeneous STU angular spectrum."""

import itertools

import mpmath as mp
import numpy as np
import sympy as sp
from sympy.polys.rings import ring

from check_charged_modes import cone_polynomial


def gravitational_quartic(v, ell, q, S):
    """48 H, with v=ell+q²-T and S=1+2a."""
    return (
        v**4
        + (4*S/3+2)*v**3
        + (1+8*S/3-10*S*ell/3-10*q*q)*v*v
        + (4*S/3-14*S*ell/3-(4*S+2)*q*q)*v
        + S*S*ell*ell+(6*S*q*q-4*S/3)*ell
        + 9*q**4-(S-1)**2*q*q
    )


def curvature_normalization():
    a, ell, q, y = sp.symbols('a L q y')
    measured = a**4*cone_polynomial(1+y, 1/a, q/a, ell/a)
    v = ell+q*q-y*y
    assert sp.cancel(measured-gravitational_quartic(v, ell, q, 1+2*a)) == 0
    print("The independent cone curvature recurrence gives the displayed quartic at arbitrary angular weights.")


def coupled_determinant(v, ell, q, S, c):
    """48 det of the physical metric and two centered Maxwell equations."""
    norm = sum(ci**2 for ci in c)
    cubic = sum(ci**3 for ci in c)
    p = v-ell
    matter = v*v+S*p/3-q*q
    mixed = v*v+(1-4*ell)*v-ell+3*q*q
    gravity = gravitational_quartic(v, ell, q, S)-24*norm*(ell*ell-q*q)
    return (
        gravity*(matter*matter-8*norm*p*p/3)
        + 8*mixed*mixed*(norm*matter+4*p*cubic)/3
    )


def polynomial_matrix(g, ell, q, S):
    """Remove the square roots of the three angular factors and gamma_i."""
    size = 8
    A = [[0 for _ in range(size)] for _ in range(size)]
    A[0][0] = -3*q-1
    A[7][7] = 3*q+S-1
    for i, gi in enumerate(g):
        A[0][1+i] = gi
        A[1+i][0] = ell+q
        A[4+i][7] = gi
        A[7][4+i] = ell-3*q-S+1
        for j, gj in enumerate(g):
            A[1+i][1+j] = -gj
            A[4+i][4+j] = -gi
            if i == j:
                A[1+i][1+i] += -q+2*gi-S
                A[4+i][4+i] += q
            else:
                A[1+i][4+j] = g[3-i-j]
                A[4+j][1+i] = ell-q
    return A


def exact_characteristic_polynomial():
    R, g1, g2, g3, ell, q, v = ring('g1,g2,g3,L,q,v', sp.QQ)
    g = (g1, g2, g3)
    S = sum(g)
    c = [(gi-S/3)/2 for gi in g]
    A = polynomial_matrix(g, ell, q, S)
    # Laplace recursion for the minors in the first k rows and the columns J.
    minors = {(): R.one}
    for k in range(1, 9):
        for J in itertools.combinations(range(8), k):
            current = R.zero
            row = k-1
            for i, column in enumerate(J):
                entry = (v if row == column else 0)-A[row][column]
                if entry:
                    current += (-1)**(row+i)*entry*minors[J[:i]+J[i+1:]]
            minors[J] = current
    actual = minors[tuple(range(8))]
    expected = coupled_determinant(v, ell, q, S, c)
    assert actual == expected
    print("All", len(actual), "coefficients in six independent variables agree for the two determinants.")

    # At the extremal weight L=q, the upper four-dimensional block has an
    # apparently negative angular factor. Its determinant is polynomial.
    high = [[(v if row == col else 0)-A[row][col]
             for col in range(4, 8)] for row in range(4, 8)]
    value = R.zero
    for perm in itertools.permutations(range(4)):
        inversions = sum(i<j and perm[i]>perm[j] for i in range(4) for j in range(4))
        term = (-1)**inversions*R.one
        for row, col in enumerate(perm):
            term *= high[row][col]
        value += term
    assert value.compose(ell, q) == (v-q)**3*(v-3*q+1)
    print("At j=m the complementary characteristic polynomial is exactly (v-q)^3 (v-3q+1).")


def independent_numerics():
    """Real symmetric blocks versus the original curvature/Maxwell rows."""
    mp.mp.dps = 64
    tests = [
        ('0.2', ('0.31', '-0.08', '-0.23'), '2.5', '0.5', 2),
        ('0.5', ('0.15625', '0.15625', '-0.3125'), '1.5', '1.5', 1),
        ('0.07', ('1.41', '-0.71', '-0.70'), '5', '4', 3),
        ('0.79', ('-0.12', '0.017', '0.103'), '10', '0', 4),
    ]
    maximum = mp.mpf(0)
    signs = []
    for a_str, k_str, j_str, m_str, order in tests:
        a, j, m = map(mp.mpf, (a_str, j_str, m_str))
        k = list(map(mp.mpf, k_str))
        S = 1+2*a
        q = a*m
        ell = a*(j*(j+1)-m*m)
        g = [(S+ki)/3 for ki in k]
        b = mp.matrix([mp.sqrt(gi) for gi in g])
        c = mp.matrix([ki/6 for ki in k])
        assert abs(sum(k)) < mp.mpf('1e-59') and all(1-a+ki>0 for ki in k)
        d0 = sum(ki**2 for ki in k)/6
        shear_num = (1-a)**2-d0
        disc = (1-a)**3*(1+3*a)/3+4*mp.fprod(k)/3-2*d0*(1-a*a)-d0*d0
        assert disc > 0 and shear_num > 0
        beta = -q*shear_num/mp.sqrt(disc)
        z = order+1j*beta
        v = ell+q*q-z*z
        p = q*q-z*z
        B = p*p+(1-2*ell)*p-3*(ell*ell-q*q)
        M = (ell+p)**2+S*p/3-q*q
        basis = mp.matrix([[1/mp.sqrt(2), 1/mp.sqrt(6)],
                           [-1/mp.sqrt(2), 1/mp.sqrt(6)], [0, -2/mp.sqrt(6)]])
        charge = basis.T*c
        Sc = basis.T*mp.diag(c)*basis
        # Direct curvature recurrence in C, j, m without the quartic table.
        C = 1/a
        U = lambda t: C*t*t-m*m/C
        H = lambda t: C*t-(j*(j+1)-m*m)
        D = lambda t: U(t)+H(t)
        s = 1+z
        curvature = 1-C
        av = -U(s-1)*D(s)/2
        ah = -H(s-1)*D(s)/2-curvature*H(s)
        dr = 2*(av+ah)
        dw = D(s-2)*dr/2-curvature*C*(U(s)-H(s))-8*curvature*av/3
        grav = -2*(D(s-3)*dw+curvature*(-C*(s-2)-j*(j+1)+m*m)*dr
                   +2*curvature*C*(av-ah+curvature*(H(s)-U(s))))/C**4
        physical = mp.matrix(3)
        physical[0, 0] = grav-24*mp.fdot(c,c)*(ell*ell-q*q)
        for i in range(2):
            physical[0, 1+i] = -8*B*charge[i]
            physical[1+i, 0] = B*charge[i]/3
            for h in range(2):
                physical[1+i, 1+h] = M*(i==h)-4*p*Sc[i,h]
        target = mp.det(physical)

        herm = mp.matrix(8)
        herm[0,0] = -3*q-1
        herm[7,7] = 3*q+2*a
        for i in range(3):
            herm[0,i+1] = herm[i+1,0] = b[i]*mp.sqrt(ell+q)
            for h in range(3):
                herm[1+i,1+h] = (-q+2*g[i]-S)*(i==h)-b[i]*b[h]
                herm[4+i,4+h] = q*(i==h)-b[i]*b[h]
                if i!=h:
                    herm[1+i,4+h] = herm[4+h,1+i] = b[3-i-h]*mp.sqrt(ell-q)
            if j>m:
                herm[i+4,7] = herm[7,i+4] = b[i]*mp.sqrt(max(0,ell-3*q-2*a))

        if j==m:
            eig, _ = mp.eigsy(herm[:4,:4])
            eig = list(eig)+[q, q, q, 3*q-1]
        else:
            eig, _ = mp.eigsy(herm)
        error = abs(mp.fprod(v-ev for ev in eig)-target)/(1+abs(target))
        maximum = max(maximum, error)
        if q:
            assert abs(target)>mp.mpf('1e-17')
        signs.append(np.sign(float(disc)))
    assert signs==[1,1,1,1] and maximum<mp.mpf('1e-58')
    print("Four independent matrix/eigenvalue comparisons at regular parameters, maximum scaled error", mp.nstr(maximum,5))


if __name__=='__main__':
    curvature_normalization()
    exact_characteristic_polynomial()
    independent_numerics()
