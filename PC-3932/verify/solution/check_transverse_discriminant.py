"""Check the Newman–Penrose horizon coefficient and two distorted Einstein germs."""

import mpmath as mp
import sympy as sp

from check_axis_weyl import as_mp, curvature_input, physical_weyl, regular_metric, x


def polynomials():
    U, V, q, A, B, C, D, E = sp.symbols("U V q A B C D E")
    psi = U**2*A, U*B, C, V*D, V**2*E
    p0, p1, p2, p3, p4 = psi
    inv_i = p0*p4 - 4*p1*p3 + 3*p2**2
    inv_j = sp.Matrix([[p4,p3,p2], [p3,p2,p1], [p2,p1,p0]]).det()
    poly = sp.Poly(sp.expand(inv_i**3-27*inv_j**2), U, V)
    assert all(i == j and i >= 2 for i,j in poly.monoms())
    leading = 9*C**2*(3*C*A-2*B**2)*(3*C*E-2*D**2)
    assert sp.expand(poly.coeff_monomial(U**2*V**2)-leading) == 0
    # Higher normal jets, including that of the repeated eigenvalue, cannot enter.
    jets = sp.symbols("a1 b1 c1 d1 e1")
    rules = {v:v+u*q for v,u in zip((A,B,C,D,E), jets)}
    reduced = sum(q**i*coefficient for (i,_),coefficient in poly.terms())
    assert sp.expand(reduced.subs(rules).diff(q,2).subs(q,0)/2-leading) == 0
    # Null rotations of a frame with its first principal null direction fixed.
    b = sp.symbols("b")
    assert sp.expand(3*C*(E+4*b*D+6*b**2*C)-2*(D+3*b*C)**2
                     -(3*C*E-2*D**2)) == 0
    # Differentiate the two horizon Bianchi identities at a completely free spin jet.
    C0, C1, C2, pi, dpi, alpha, beta = sp.symbols("C0 C1 C2 pi dpi alpha beta")
    p3_scaled = C1+3*pi*C0
    dp3_scaled = C2+3*dpi*C0+3*pi*C1
    lambda_scaled = dpi+pi*(pi+alpha-beta)
    p4_scaled = dp3_scaled-3*lambda_scaled*C0+2*(2*pi+alpha)*p3_scaled
    defect = (3*C0*p4_scaled-4*p3_scaled**2).subs(beta,pi-alpha)
    assert sp.expand(defect-3*C0*(C2+(2*alpha-pi)*C1)+4*C1**2) == 0
    # Independent principal-eigenvalue expression fixes the factor of 4.
    v0,v1 = sp.symbols("v0 v1")
    eig = (v0,v1,-v0-v1)
    cubic_disc = sp.prod((eig[i]-eig[j])**2 for i in range(3) for j in range(i))
    ev_i,ev_j = sum(v**2 for v in eig)/2, sum(v**3 for v in eig)/6
    assert sp.expand(cubic_disc-4*(ev_i**3-27*ev_j**2)) == 0
    print("PASS boost weights, free normal jets, null rotations and both normalized discriminants")


def verify_angular_hessian():
    z, phi = sp.symbols("z phi",real=True)
    X = sp.Function("X",positive=True)(z)
    C = sp.Function("C")(z)
    metric = sp.diag(1/X,X)
    inv = metric.inv()
    coordinates = (z,phi)
    dyad = sp.Matrix([sp.sqrt(X),-sp.I/sp.sqrt(X)])/sp.sqrt(2)
    hess = sp.zeros(2)
    for i in range(2):
        for j in range(2):
            conn = sum(inv[0,k]*(sp.diff(metric[k,j],coordinates[i])
                                 +sp.diff(metric[k,i],coordinates[j])
                                 -sp.diff(metric[i,j],coordinates[k]))/2 for k in range(2))
            hess[i,j] = sp.diff(C,coordinates[i],coordinates[j])-conn*C.diff(z)
    assert sp.simplify((dyad.T*hess*dyad)[0]-X*C.diff(z,2)/2) == 0
    print("PASS dyad contraction of the surface Hessian for arbitrary latitude profiles")


def spacetime_example(lam):
    # Solve the axis Taylor recurrence in the sign-exchanged metric and return
    # to the physical Killing block before forming either curvature invariant.
    epsilon = sp.Rational(1,24)
    X = (1-x**2)*(1+epsilon*(1-x**2))
    kgauss = -X.diff(x,2)/2
    C = (lam-kgauss)/2
    obstruction = 3*C*C.diff(x,2)-4*C.diff(x)**2
    target = sp.factor((9*X**2*C**2*obstruction**2/64).subs(x,0))
    assert target > 0
    coords,cart = regular_metric(X,sp.Integer(0),lam)
    t, latitude, radial, v = coords
    phi = sp.Symbol("phi",real=True)
    physical = sp.diag(-radial**2*cart[3,3],cart[1,1],cart[2,2],-cart[0,0]).subs(v,0)
    jet = curvature_input((t,latitude,radial,phi),physical,{latitude:0},radial)
    quotient_errors = []
    for h in ("0.01","0.001","0.0001"):
        data = jet(mp.mpf(h))
        characteristic,_ = physical_weyl(data)
        measured = characteristic/(4*data[0,0]**2)
        quotient_errors.append(abs(measured/as_mp(target)-1))
    assert quotient_errors[-1] < mp.mpf("1e-5")
    assert quotient_errors[-1]*50 < quotient_errors[1] and quotient_errors[1]*50 < quotient_errors[0]
    print("Distorted horizon, lambda, exact transverse coefficient and last relative residual:",
          lam,target,mp.nstr(quotient_errors[-1],8))


if __name__ == "__main__":
    polynomials()
    verify_angular_hessian()
    with mp.workdps(75):
        for lam in (-sp.Integer(1),sp.Rational(1,6)):
            spacetime_example(lam)
