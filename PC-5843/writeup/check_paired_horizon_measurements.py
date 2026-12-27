"""Symbolic degree and nonvanishing certificates for fixed physical-area slices."""

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic, polynomial_matrix


def charge_polynomial():
    A, ell0, k, x, z, N = sp.symbols("A ell0 k x z N")
    ell = A * ell0
    q2 = A**2 * k
    S = 1 + 2*A
    p = q2 - N
    v = ell + p
    rc = (1-A)**2/6 - x/2
    hc = (1-A)**3/36 - (1-A)*x/8 + 3*z/8
    q = A*sp.sqrt(k)
    grav = gravitational_quartic(v, ell, q, S) - 24*rc*(ell**2-q2)
    matter = v**2 + S*p/3-q2
    mixed = v**2 + (1-4*ell)*v - ell + 3*q2
    det = grav*(matter**2-8*rc*p**2/3) + 8*mixed**2*(rc*matter+4*p*hc)/3
    poly = sp.Poly(det, x, z)
    degrees = {}
    for (i,j), coeff in poly.terms():
        degrees[i,j] = sp.degree(coeff, A)
    assert degrees == {(0,0):16,(1,0):11,(2,0):6,(0,1):10}
    part = {m:sp.Poly(coeff.subs(N,1),A) for m,coeff in poly.terms()}
    C,X,X2,Z = (part[m] for m in ((0,0),(1,0),(2,0),(0,1)))
    for pp,order in ((C,4),(X,3),(X2,2),(Z,2)):
        assert all(pp.nth(n) == 0 for n in range(order))
    lap = ell0
    conic = lap**2 - 2*lap-4*k
    assert sp.factor(C.nth(4) - 16*lap**2*conic) == 0
    assert sp.factor(X.nth(3) - 16*lap*(4*k-2*lap**2+lap)) == 0
    assert sp.factor(X2.nth(2) - 16*(lap**2-k)) == 0
    assert sp.factor(Z.nth(2) + 16*lap**2) == 0
    assert sp.rem(C.nth(5)-32*k*lap**2*(lap+1),conic,k) == 0
    assert C.as_expr().subs({k:0,lap:2}) == 0
    assert sp.rem(X.nth(3)+16*lap*(4*k+3*lap),conic,k) == 0
    assert sp.factor(poly.coeff_monomial(1).subs(A,0)-N**4*(N-1)**4) == 0
    assert max(degrees[i,j]+2*i+3*j for i,j in degrees) == 16
    assert max(degrees[i,j]+4*j for i,j in degrees if i==0) == 16
    print("Exact degrees (constant, linear x, quadratic x, linear z) = (16,11,6,10).")
    print("All four first-order radial determinant coefficients, the fifth-order "
          "coefficient on the degenerate conic and its j=1 zero agree identically.")


def endpoint_algebra():
    v,e,s,A,V=sp.symbols("v e s A V", nonzero=True)
    M=(e+v**2)/4
    u=M-s
    h=v
    U=sp.Symbol("U")
    disc=sp.discriminant(U**3-u*U**2+h*U-1,U)
    b=e/4-s
    target=-4*b*u**2+v**3/2+18*b*v-27
    assert sp.factor(disc-target) == 0
    assert sp.factor(disc.subs(s,e/4)-(v**3/2-27)) == 0
    Vcov=16/(e**sp.Rational(3,2)*A**2)
    assert sp.simplify(Vcov**2*A**4/4-64/e**3) == 0
    # A rational function of degree <=32 in v at every order after clearing M^16.
    for max_a,i,j in ((16,0,0),(11,1,0),(6,2,0),(10,0,1)):
        for power in range(max_a+1):
            den=16-power-2*i-3*j
            assert den >= 0 and 2*den+i <= 32
    L,S,sigma,H,R=sp.symbols("L S sigma H R", nonzero=True)
    vv=-(S*S-sigma)/H
    Mv=(e+vv**2)/4
    direct=(S-2*Mv*H)*S/sigma
    quintic=(sigma*(1-R)-H*v)**2-4*M**2*H**2*(sigma-H*v)
    assert sp.factor(quintic.subs({R:direct,v:vv},simultaneous=True)) == 0
    assert sp.Poly(quintic,v).LC() == H**3/4
    # At fixed v, R in the variable S is a degree-three polynomial divided by sigma.
    rv=(S**2+2*M*(S**2-sigma)*S/v)/sigma
    assert sp.factor(rv-(S+2*M*L*S/v)/(S-L)).subs(sigma,S*(S-L)).simplify() == 0
    assert sp.factor(sp.Poly(rv,S).LC()-2*M/(v*sigma)) == 0
    print("Cubic discriminant, degree 32 after clearing denominators, angular "
          "direction cubic and degree-five resonance relation verified exactly.")


def matrix_det(A, M, h, n, j, m):
    # Direct characteristic matrix (382)-(384). Use the normalized cubic to avoid
    # mixing small and large roots in the physical and formal endpoint controls.
    u=(1-A)*M
    roots=mp.polyroots([1,-u/M,h/M**2,-1/M**3],maxsteps=1000,extraprec=160)
    g=[(1+2*A+3*root-u/M)/3 for root in roots]
    q=A*m
    ell=A*(j*(j+1)-m**2)
    mat=mp.matrix(polynomial_matrix(g,ell,q,1+2*A))
    return mp.det((ell+q*q-n*n)*mp.eye(8)-mat)


def independent_asymptotics():
    mp.mp.dps=145
    worst=mp.mpf(0)
    count=0
    # Test both distinct n=1 asymptotic orders on fixed-peak/area sheets,
    # including the exceptional neutral dipole and half-integral charged modes.
    for e,s0 in ((mp.mpf(27),mp.mpf(4)),(mp.mpf(1)/3,mp.sqrt(42))):
        y=mp.mpf('1e-9')
        v=1/y
        M=(e+v*v)/4
        A=s0/M
        for n,j,m in ((1,1,0),(1,2,0),(1,3,1),(1,mp.mpf('1.5'),mp.mpf('0.5')),
                      (2,0,0),(4,5,2)):
            k=m*m
            l=j*(j+1)-k
            conic=l*l-2*l-4*k
            if n>=2:
                N=n*n
                lead=N**4*(N-1)**4
            elif conic:
                lead=16*l*l*conic*A**4
            else:
                lead=-16*l*(4*k+3*l)*A**3*v/M**2
            observed=matrix_det(A,M,v,n,j,m)
            err=abs(observed/lead-1)
            worst=max(worst,err)
            count+=1
    # Fixed area with varying electric peak, tested in a different parameter.
    V=mp.mpf(8)/3
    A=mp.mpf('1e-10')
    M=mp.cbrt(4/(V*V*A**4))
    for n,j,m in ((1,1,0),(1,2,0),(1,2,1),(1,2,2),(2,0,0),(3,2,1)):
        l=j*(j+1)-m*m
        k=m*m
        conic=l*l-2*l-4*k
        if n>=2:
            N=n*n
            lead=N**4*(N-1)**4
        elif conic:
            lead=16*l*l*conic*A**4
        elif k:
            lead=32*k*l*l*(l+1)*A**5
        else:
            lead=-4*l*l*V**2*A**6
        err=abs(matrix_det(A,M,mp.mpf(0),n,j,m)/lead-1)
        worst=max(worst,err)
        count+=1
    assert worst<mp.mpf('1e-6'),worst
    print("Independent 8 by 8 matrix asymptotic controls:",count,
          "maximum relative error",mp.nstr(worst,7))


if __name__=="__main__":
    charge_polynomial()
    endpoint_algebra()
    independent_asymptotics()
