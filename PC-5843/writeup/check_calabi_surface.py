"""The single-fiber Calabi reduction and its compact-lapse-level conditions."""
import sympy as sp


def curvature_equation():
    x = sp.symbols("x", positive=True)
    v = sp.Function("v")(x)
    S, L, grad2, lap_L = sp.symbols("S L grad2 lap_L")
    F = x**2*v
    a = -sp.diff(F.diff(x)/x, x)/2
    b = (S-F.diff(x)/x)/(2*x)
    R = 2*(a+b)
    assert sp.simplify(R-(S-F.diff(x, 2))/x) == 0

    def lap(expr):
        # The arguments here are affine in L, with its coefficient only radial.
        assert sp.diff(expr, S, L) == 0 and sp.diff(expr, L, 2) == 0
        return ((F*expr.diff(x)).diff(x)+expr.diff(S)*L
                +expr.diff(S, 2)*grad2+expr.diff(L)*lap_L)/x

    W = lap(R)/2-8*a*b/3
    div_ric = ((F*a*R.diff(x)).diff(x)+b*R.diff(S)*L+b.diff(S)*R.diff(S)*grad2)/x
    scaled = sp.expand(2*x**3*(lap(W)+div_ric))
    coef_L = 4*x**2*v.diff(x, 2)/3
    coef_S = 4*x**2*(x**2*(v*v.diff(x, 4)+v.diff(x)*v.diff(x, 3))
                     +5*x*v*v.diff(x, 3)+3*x*v.diff(x)*v.diff(x, 2)
                     +3*v*v.diff(x, 2))/3
    residual = sp.expand(scaled-(lap_L+grad2+S*L)-coef_L*L-coef_S*S)
    assert residual.free_symbols.isdisjoint({S, L, grad2, lap_L})
    A, B, k = sp.symbols("A B k")
    affine = A+B*x
    assert sp.simplify(residual.subs(v, affine).doit()) == 0
    log_case = affine-k*sp.log(x)
    assert sp.simplify(coef_L.subs(v, log_case).doit()-4*k/3) == 0
    predicted = 4*k*(k*sp.log(x)-k-A)/3
    assert sp.simplify(coef_S.subs(v, log_case).doit()-predicted) == 0
    print("Full Calabi curvature constraint: all angular terms, affine radial "
          "remainder, and logarithmic-branch exclusion are exact.")


def pointwise_ricci():
    # Test the Ricci eigenvalue derivation independently from the full
    # coordinate metric. The surface curvature depends on both chart variables.
    x, psi, y, t = coordinates = sp.symbols("x psi y t")
    H = 1+y**2+t+y*t+t**2
    alpha = sp.integrate(H, y)
    U = x*(1+x+x**2/3)
    sigma = sp.Matrix([0, 1, 0, alpha])
    dx, dpsi, dy, dt = [sp.eye(4)[:, i] for i in range(4)]
    vertical_area = dx*sigma.T-sigma*dx.T
    surface_area = H*(dy*dt.T-dt*dy.T)
    J = vertical_area+x*surface_area
    psi_form = 2*x*vertical_area+x**2*surface_area
    horizontal = sp.diag(0, 0, x*H, x*H)
    vertical = sp.diag(1/U, 0, 0, 0)+U*sigma*sigma.T
    metric = horizontal+vertical
    S = -(sp.diff(sp.log(H), y, 2)+sp.diff(sp.log(H), t, 2))/H
    Fp = sp.diff(x*U, x)
    a = -sp.diff(Fp/x, x)/2
    b = (S-Fp/x)/(2*x)
    first = [metric.diff(z) for z in coordinates]
    second = [[row.diff(z) for z in coordinates] for row in first]
    indices = range(4)
    for xyz in ((1, 0, 0), (sp.Rational(2, 3), sp.Rational(1, 3), sp.Rational(-1, 4))):
        point = dict(zip((x, y, t), xyz))
        inv = metric.subs(point).inv()
        dg = [row.subs(point) for row in first]
        dd = [[v.subs(point) for v in row] for row in second]
        C = [[sp.Matrix([(dg[j][i, k]+dg[k][i, j]-dg[i][j, k])/2 for i in indices])
              for k in indices] for j in indices]
        C_up = [[inv*column for column in row] for row in C]

        def riemann(i, j, k, l):
            return ((dd[j][k][i,l]+dd[i][l][j,k]-dd[j][l][i,k]-dd[i][k][j,l])/2
                    +C[i][l].dot(C_up[j][k])-C[i][k].dot(C_up[j][l]))

        ric = sp.Matrix(4, 4, lambda j, l: sum(inv[i, k]*riemann(i, j, k, l)
                                               for i in indices for k in indices))
        assert ric == (a*vertical+b*horizontal).subs(point)
        # The converse to the local criterion: d(x^2 sigma) obeys the
        # closed Hamiltonian two-form equation, with trace 3*x/2.
        g = metric.subs(point)
        form = psi_form.subs(point)
        kahler = J.subs(point)
        trace = -sp.trace(inv*form*inv*kahler)/4
        assert trace == 3*point[x]*sp.Rational(1, 2)
        ds = sp.Rational(3, 2)*dx
        rotated = kahler*inv*ds
        for i in indices:
            cov = psi_form.diff(coordinates[i]).subs(point)
            for j in indices:
                for k in indices:
                    lhs = cov[j, k]-sum(C_up[i][j][l]*form[l, k]
                                         +C_up[i][k][l]*form[j, l] for l in indices)
                    rhs = (2*ds[i]*kahler[j, k]-kahler[i, j]*ds[k]+kahler[i, k]*ds[j]
                           -g[i, j]*rotated[k]+g[i, k]*rotated[j])/3
                    assert sp.simplify(lhs-rhs) == 0
    print("Unadapted surface metric: all sixteen base Ricci components agree "
          "at each of two independent rational test points. The Hamiltonian "
          "two-form equation for d(x^2 sigma) also passes at both points.")


def moment_and_extremal_checks():
    x, f, A, B, kappa, W = sp.symbols("x f A B kappa W", nonzero=True)
    S = 2*A+(6*B-kappa/f)*x
    U = x*(A+B*x)
    mixed = f*(1-6*B*f/kappa)*(A+B*x)
    assert sp.factor(S.diff(x)*U+S.diff(f)*mixed) == 0
    # dx proportional to df at an extremum of x on f=constant.
    assert sp.factor((U*f*W-mixed**2)/(f*(A+B*x))
                     -(x*(W-f*B*(1-6*B*f/kappa)**2)-f*A*(1-6*B*f/kappa)**2)) == 0
    y = sp.symbols("y")
    g0, g1, g2, g3 = sp.symbols("g:4")
    G = g0+g1*y+g2*y**2+g3*y**3
    curve = -G.diff(y, 2)
    lap_curve = sp.diff(G*curve.diff(y), y)
    assert sp.simplify((lap_curve+curve**2/2).diff(y)) == 0
    # The two Hessian eigenvalues in the surface orthonormal frame.
    horizontal = G*curve.diff(y, 2)+G.diff(y)*curve.diff(y)/2
    angular = G.diff(y)*curve.diff(y)/2
    assert sp.expand(horizontal-angular) == 0
    # Jacobi fields on a Kähler cone are affine on radial geodesics;
    # an extremal scalar-curvature Killing field would scale as r^-3.
    r = sp.symbols("r", positive=True)
    assert sp.diff(1/r, r)+(1/r)**2 == 0
    assert sp.diff(r**(-3), r, 2) == 12/r**5
    print("Moment extremum constraint, cubic transverse extremality and radial "
          "cone Jacobi obstruction: exact.")


if __name__ == "__main__":
    curvature_equation()
    pointwise_ricci()
    moment_and_extremal_checks()
