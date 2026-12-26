"""Stationary Kerr curvature kernel. All angular conventions are explicit."""
import mpmath as mp
import sympy as s


def horizon_curvature():
    z, angle = s.symbols("z phi", real=True)
    P, pi, A = [s.Function(name)(z) for name in ("P", "pi", "A")]
    k3 = P.diff(z) + 3*pi*P
    klambda = pi.diff(z) + pi*(pi+A)
    twice_k2_psi4 = k3.diff(z) + (5*pi+A)*k3 - 3*klambda*P
    defect = 4*k3**2 - 3*P*twice_k2_psi4
    assert s.expand(defect - (4*P.diff(z)**2-3*P*(P.diff(z,2)+A*P.diff(z)))) == 0

    X = s.Function("X", positive=True)(z)
    metric = s.diag(1/X, X)
    inv = metric.inv()
    dyd = (z, angle)
    dyad = (s.sqrt(X/2), -s.I/s.sqrt(2*X))
    hessian = s.Matrix(2, 2, lambda i, j: P.diff(dyd[i], dyd[j]) -
        sum(inv[0,k]*P.diff(z)*(metric[j,k].diff(dyd[i])+metric[i,k].diff(dyd[j])
                                -metric[i,j].diff(dyd[k]))/2 for k in range(2)))
    assert s.simplify((s.Matrix(dyad).T*hessian*s.Matrix(dyad))[0]-X*P.diff(z,2)/2) == 0
    C, q, c, b, psi3, psi4 = s.symbols("C q c b psi3 psi4", nonzero=True)
    assert s.expand(2*(psi3+3*b*P)**2-3*P*(psi4+4*b*psi3+6*b**2*P)
                    -(2*psi3**2-3*P*psi4)) == 0
    profile = C/(1+q*c)**3
    first = s.factor(s.integrate(profile,c).subs(c,1) - s.integrate(profile,c).subs(c,-1))
    second = s.factor(s.integrate(c*profile,c).subs(c,1) - s.integrate(c*profile,c).subs(c,-1))
    jac = s.Matrix([first, second]).jacobian([C,q]).det()
    assert s.factor(jac+4*C/(1-q*q)**4) == 0
    for variation in (profile.diff(q), profile.diff(C)):
        defect_prime = 3*(profile*variation.diff(c,2)+profile.diff(c,2)*variation)
        assert s.factor(defect_prime-8*profile.diff(c)*variation.diff(c)) == 0
    print("PASS Newman-Penrose elimination, null rotation, complex surface Hessian and two-moment Jacobian")


def metric_to_horizon_defect():
    # Compute the extreme curvature of an actual static polar metric perturbation
    # using the ingoing EF chart. The background horizon frame has n_reg=-partial_r.
    v,r,c,phi = coords = s.symbols("v r c phi")
    f,U,K = [s.Function(name)(r) for name in ("f","U","K")]
    Y = s.Function("Y")(c)
    g = s.diag(-f,0,r*r/(1-c*c),r*r*(1-c*c))
    g[0,1] = g[1,0] = 1
    h = s.diag(U,2*U/f**2,r*r*K/(1-c*c),r*r*K*(1-c*c))*Y
    h[0,1] = h[1,0] = -U*Y/f
    inv = g.inv()
    dinv = -inv*h*inv
    def low(metric,i,j):
        return s.Matrix([(metric[k,j].diff(coords[i])+metric[k,i].diff(coords[j])
                          -metric[i,j].diff(coords[k]))/2 for k in range(4)])
    def transverse(A):
        ga, gb, gc = low(g,1,A),low(g,1,1),low(g,A,A)
        ha, hb, hc = low(h,1,A),low(h,1,1),low(h,A,A)
        connection = 2*ha.dot(inv*ga)+ga.dot(dinv*ga)-hb.dot(inv*gc)-gb.dot(dinv*gc)-gb.dot(inv*hc)
        return (h[1,A].diff(r,coords[A])-(h[1,1].diff(coords[A],2)+h[A,A].diff(r,2))/2
                +connection)
    extreme = s.factor(((1-c*c)*transverse(2)-transverse(3)/(1-c*c))/(2*r*r))
    expected = -U*(1-c*c)*Y.diff(c,2)/(2*r*r*f*f)
    assert s.factor(extreme-expected) == 0
    b, fp, k, Kb, M, lam = s.symbols("b fp k Kb M lambda",nonzero=True)
    horizon = expected.subs(U/f**2,(k-2)*Kb/(2*b**2*fp**2)).subs(r,b)
    Xh = b*b*(1-c*c)
    deltaP = -(k-2)*Kb*Y/(4*b*b)
    from_defect = Xh*deltaP.diff(c,2)/(fp**2*b**4)
    assert s.factor(horizon-from_defect) == 0
    # Conversion from the Regge-Wheeler system to the separated extreme field.
    ff = 1-2*M/r-lam*r*r
    delta = r*r*ff
    polar_ode = s.diff(r*r*U.diff(r)/ff,r)-k*U/ff**2
    master = -delta*(r*r*U).diff(r,2)+delta.diff(r)*(r*r*U).diff(r)+(k-2+6*lam*r*r)*r*r*U
    assert s.factor(master+r*r*ff**2*polar_ode) == 0
    print("PASS actual ingoing polar metric Weyl component, intrinsic horizon defect and radial master equation")


def two_teukolsky_forms():
    c, a, lam, r, M = s.symbols("c a lambda r M", real=True)
    spin = -2
    angular = 1+lam*a**2*c**2
    xi = 1+lam*a**2
    sin2 = 1-c*c
    delta = (r*r+a*a)*(1-lam*r*r)-2*M*r
    sigma = r*r+a*a*c*c
    # Write (Upsilon_theta/(2 Upsilon)+cot theta)*sin theta as a rational function.
    angular_term = -sin2*angular.diff(c)/(2*angular)+c
    from_full = (spin**2*angular*angular_term**2/sin2-spin*delta.diff(r,2)/2
                 + 2*lam*(2*spin**2+1)*sigma)
    from_separated = (spin**2*c**2*(xi-2*(xi-1)*sin2)**2/(sin2*angular)
                      +2*(xi-1)*c**2*(1+2*spin**2)
                      +2*lam*r*r*(1+3*spin+2*spin**2)-spin*(1-lam*a*a))
    positive_form = (4*angular*angular_term**2/sin2+2*(1-lam*a*a)
                     +6*lam*r*r+18*lam*a*a*c*c)
    assert s.factor(from_full-from_separated) == s.factor(from_full-positive_form) == 0
    # In the source's time convention n=(xi(r^2+a^2),-Delta,0,a xi)/(2 Sigma).
    change = s.eye(4)
    change[0,1] = xi*(r*r+a*a)/delta
    change[3,1] = a*xi/delta
    old = s.Matrix([xi*(r*r+a*a), -delta, 0, a*xi])/(2*sigma)
    assert (change*old - s.Matrix([0,-delta/(2*sigma),0,0])).applyfunc(s.factor) == s.zeros(4,1)
    print("PASS dS spin -2 potential from both master equations and transformed principal vector at either root")


def corner_factors():
    r, a, M, lam, c, b = s.symbols("r a M lambda c b", nonzero=True)
    xi = 1+lam*a*a
    angular = 1+lam*a*a*c*c
    delta = (r*r+a*a)*(1-lam*r*r)-2*M*r
    den = (r*r+a*a)**2*angular-a*a*(1-c*c)*delta
    w = a*xi*((r*r+a*a)*angular-delta)/den
    assert s.factor(w-a*lam-2*M*a*r*angular/den) == 0
    axial_deriv = 2*M*a*(a*a-3*r*r)/(r*r+a*a)**3
    assert s.factor(w.subs(c,1).diff(r)-axial_deriv) == 0
    # w_theta=-sin(theta)*w_c and w_c has an exact factor Delta.
    assert s.factor(w.diff(c)*den**2/(delta*c) + 4*M*a**3*r*xi) == 0
    # Infinity's leading coefficient has regular, nonzero polar limits.
    rho = s.Symbol("rho")
    leading = s.factor(s.limit(((w-a*lam)/rho**3).subs(r,1/rho),rho,0))
    assert s.factor(leading-2*M*a*angular/xi) == 0
    # Twist-chart inversion on any pure meridional gauge variation.
    wx, wy, A, u, v = s.symbols("wx wy A u v", nonzero=True)
    dw, dpsi = wx*u+wy*v, A*(-wy*u+wx*v)
    assert s.factor((dw*wx-dpsi*wy/A)/(wx*wx+wy*wy)-u) == 0
    d, t = s.symbols("d t", nonzero=True)
    a0, a1, a2, a3, a4 = s.symbols("a0 a1 a2 a3 a4", nonzero=True)
    for m in (1,2):
        wx, wy, A = t**m*a0, t**(m+1)*d*a1, d**3*a2/t**m
        radial = s.factor((t**(m+1)*a3*wx-d**4*a4*wy/A)/(wx**2+wy**2))
        assert s.factor(radial/t-(a3*a0-d**2*a4*a1/a2)/(a0**2+t**2*d**2*a1**2)) == 0
    print("PASS exact polar derivative, angular horizon factor, outer asymptotic and both corner orders of (60)")


def numerical_corners():
    mp.mp.dps = 58
    for lam, b, a in [(mp.mpf(".02"),mp.mpf(1),mp.mpf(".9")),
                       (mp.mpf(-1),mp.mpf(".6"),mp.mpf(".97"))]:
        mass = (b*b+a*a)*(1-lam*b*b)/(2*b)
        def radial(r):
            return (r*r+a*a)*(1-lam*r*r)-2*mass*r
        def shift(r,theta):
            # Form the Gram components from the two Killing squares.
            ct, st = mp.cos(theta), mp.sin(theta)
            Y, xi, D = 1+lam*a*a*ct**2, 1+lam*a*a, radial(r)
            f = -a*st**2/xi
            p = -(r*r+a*a)/xi
            gtphi = -D*f+Y*st**2*a*p
            gphiphi = -D*f*f+Y*st**2*p*p
            return -gtphi/gphiphi
        ends = [(b,1)]
        if lam > 0:
            cosm = mp.findroot(radial,(mp.mpf(5),mp.mpf(7)))
            ends.append((cosm,-1))
        else:
            ends.append((mp.inf,0))
        for root, orientation in ends:
            def reduced(small):
                theta = small
                if orientation:
                    r = root+orientation*small**2
                    power = 1
                else:
                    r = 1/small
                    power = 2
                wx = mp.sqrt(radial(r))*mp.diff(lambda rr: shift(rr,theta),r)
                wy = mp.sqrt(1+lam*a*a*mp.cos(theta)**2)*mp.diff(lambda tt:shift(r,tt),theta)
                return wx/small**power, wy/small**(power+2)
            coarse = reduced(mp.mpf("0.00001"))
            fine = reduced(mp.mpf("0.000005"))
            assert all(abs(h/k-1) < mp.mpf("1e-5") and k for h,k in zip(coarse,fine))
            if orientation:
                expected = mp.sqrt(abs(mp.diff(radial,root)))*(
                    2*mass*a*(a*a-3*root**2)/(root**2+a*a)**3)
            else:
                expected = -6*mass*a*mp.sqrt(-lam)
            assert abs(fine[0]/expected-1) < mp.mpf("1e-5")
            print("lambda={}, a={}, edge={}, slope sign={:+d}, scaled |w_x|={}".format(
                mp.nstr(lam,3),mp.nstr(a,3),mp.nstr(root,8),orientation,mp.nstr(abs(fine[0]),10)))


if __name__ == "__main__":
    horizon_curvature()
    metric_to_horizon_defect()
    two_teukolsky_forms()
    corner_factors()
    numerical_corners()
