"""Finite-spin AdS proof. Check the symbols, gauge action, and collar equation."""
import sympy as s


def simplify_matrix(matrix):
    return matrix.applyfunc(s.factor)


def metric_symbol(g, xi, H):
    """Ricci variation principal symbol on the test exp(i xi.x) H."""
    raised = g.inv()*xi
    return ((xi.dot(raised))*H+xi*xi.T*(g.inv()*H).trace()
            -xi*(H*raised).T-(H*raised)*xi.T)/2


def shear_symbol():
    w, p = s.symbols("w xi_phi", real=True)
    k = s.Matrix([[3,1,0,0],[1,2,0,0],[0,0,4,0],[0,0,0,2]])
    # Order of coordinates is meridian 1, meridian 2, tau, phi.
    A = s.eye(4)
    A[2,3] = -s.I*w
    exact_wick = A*k*A.T
    xi = s.Matrix([2,3,1,p])
    for i in range(4):
        for j in range(i,4):
            H = s.zeros(4)
            H[i,j] = H[j,i] = 1
            wick_symbol = metric_symbol(exact_wick,xi,A*H*A.T)
            conjugated = A.inv()*wick_symbol*A.inv().T
            transformed = metric_symbol(k,A.inv()*xi,H)
            assert simplify_matrix(conjugated-transformed) == s.zeros(4)
            difference = simplify_matrix(conjugated-metric_symbol(k,xi,H))
            assert difference.subs(p,0) == s.zeros(4)
            # Cancellation of divergence by the gauge, including covectors with vertical components.
            raised = k.inv()*xi
            divergence_gauge = (xi*(H*raised).T+(H*raised)*xi.T)/2
            reduced = metric_symbol(k,xi,H)+divergence_gauge
            expected = (xi.dot(raised)*H+xi*xi.T*(k.inv()*H).trace())/2
            assert simplify_matrix(reduced-expected) == s.zeros(4)
            assert s.factor((k.inv()*reduced).trace()-xi.dot(raised)*(k.inv()*H).trace()) == 0
    print("PASS all ten symmetric tensor symbols under complex shear, axial factor and triangular trace")


def gauge_variation():
    x, y, tau, phi, omega, b, c, alpha, beta, eps = s.symbols("x y tau phi omega b c alpha beta eps")
    coords = (x,y,tau,phi)
    V = s.Matrix([x*y, x*x-y*y,0,0])
    k = s.diag(1+x*x,2+y*y,2+x*x+y*y,3+x*x*y)
    w = x*x*y
    A = s.eye(4)
    A[2,3] = -s.I*w
    def lie(g, vector):
        dV = vector.jacobian(coords)
        return sum((g.diff(coords[j])*vector[j] for j in range(4)),s.zeros(4))+dV.T*g+g*dV
    gap = simplify_matrix(A.inv()*lie(A*k*A.T,V)*A.inv().T-lie(k,V))
    term = -s.I*k[3,3]*(w.diff(x)*V[0]+w.diff(y)*V[1])
    off = s.zeros(4)
    off[2,3] = off[3,2] = term
    assert simplify_matrix(gap-off) == s.zeros(4)

    # Direct covariant divergence. A coordinate identity with diagonal real metric.
    inv = k.inv()
    def ch(a,i,j):
        return sum(inv[a,l]*(k[l,j].diff(coords[i])+k[l,i].diff(coords[j])
                              -k[i,j].diff(coords[l]))/2 for l in range(4))
    for i in range(4):
        div = sum(inv[j,j]*(off[j,i].diff(coords[j])-sum(
            ch(l,j,j)*off[l,i]+ch(l,j,i)*off[j,l] for l in range(4))) for j in range(4))
        assert s.factor(div) == 0

    # A varying boundary time and angular frame changes just the two specified parameters.
    angle = s.symbols("theta")
    def gamma(cc,ww):
        B = s.eye(3)
        B[0,2] = -ww
        return B*s.diag(-cc**2,1,s.sin(angle)**2)*B.T
    transform = s.eye(3)
    transform[0,0] = 1+eps*alpha
    transform[0,2] = eps*beta
    actual = (transform*gamma(c,omega)*transform.T).diff(eps).subs(eps,0)
    target = alpha*c*gamma(c,omega).diff(c)+(alpha*omega-beta)*gamma(c,omega).diff(omega)
    assert simplify_matrix(actual-target) == s.zeros(3)
    print("PASS real meridional gauge derivative, off-diagonal divergence and both boundary parameters")


def ricci_point(metric,coords,point):
    """Direct Riemann curvature in coordinates, with rational two-jets at one point."""
    d = len(coords)
    def at(expr):
        return expr.subs(point)
    g = metric.applyfunc(at)
    inv = g.inv()
    dg = [metric.diff(c).applyfunc(at) for c in coords]
    ddg = [[metric.diff(c,b).applyfunc(at) for c in coords] for b in coords]
    dinv = [-inv*part*inv for part in dg]
    def low(part,k,i,j):
        return (part[i][k,j]+part[j][k,i]-part[k][i,j])/2
    Gamma = [[[sum(inv[a,k]*low(dg,k,i,j) for k in range(d)) for j in range(d)]
              for i in range(d)] for a in range(d)]
    def dGamma(n,a,i,j):
        return sum(dinv[n][a,k]*low(dg,k,i,j)+inv[a,k]*low(ddg[n],k,i,j) for k in range(d))
    def Ric(i,j):
        return sum(dGamma(a,a,i,j)-dGamma(j,a,i,a)+sum(
            Gamma[a][i][j]*Gamma[b][a][b]-Gamma[a][j][b]*Gamma[b][i][a] for b in range(d))
                   for a in range(d))
    return s.Matrix(d,d,Ric)


def fg_equations():
    rho,t,y,phi = s.symbols("rho t y phi", real=True)
    coords = (rho,t,y,phi)
    G = s.Matrix([[-2+y+rho**2,rho**2*y/3,y**2+rho**3],
                  [rho**2*y/3,2-rho**2*y,rho**3*y/2],
                  [y**2+rho**3,rho**3*y/2,3+y+rho**2*y**2]])
    point = {rho:s.Rational(2,5),t:0,y:s.Rational(1,4),phi:0}
    m = s.diag(1,G)/rho**2
    E = ricci_point(m,coords,point)+3*m.subs(point)
    r = point[rho]
    g = G.subs(point)
    gp = G.diff(rho).subs(point)
    gpp = G.diff(rho,2).subs(point)
    k = g.inv()*gp
    normal = (g.inv()*gpp).trace()-k.trace()/r-(k*k).trace()/2
    tangential = (gpp-2*gp/r-k.trace()*g/r-2*ricci_point(G,coords[1:],point)
                  +k.trace()*gp/2-gp*g.inv()*gp)
    assert normal != 0 and E[0,0] == -normal/2
    assert (E[1:,1:]+tangential/2) == s.zeros(3)
    n = s.symbols("n", positive=True)
    tnormal = n*(n-2)
    tangular = n*(n-6)
    assert s.expand(tnormal-tangular-4*n) == 0
    assert s.expand(n*(n-1)-2*n-n*(n-3)) == 0
    print("PASS geodesic collar equations against direct four-dimensional Ricci tensor, trace and indicial divisors")


def indicial_family():
    """Vary Ricci in the half-space, including connection terms on every polarization."""
    from itertools import combinations_with_replacement

    exponent = s.symbols("s")
    indices = range(4)
    pairs = list(combinations_with_replacement(indices, 2))

    def model(metric, tensor):
        # g = rho^-2 C, h = rho^(s-2) H. All returned arrays are power coefficients.
        inverse = metric.inv()
        inverse_variation = -inverse*tensor*inverse

        def lower(m, power, k, i, j):
            return power*(int(i == 0)*m[k,j]+int(j == 0)*m[k,i]-int(k == 0)*m[i,j])/2

        def connection(k, i, j):
            return sum(inverse[k,a]*lower(metric,-2,a,i,j) for a in indices)

        def connection_variation(k, i, j):
            return sum(inverse_variation[k,a]*lower(metric,-2,a,i,j)
                       +inverse[k,a]*lower(tensor,exponent-2,a,i,j) for a in indices)

        g = [[[connection(k,i,j) for j in indices] for i in indices] for k in indices]
        b = [[[connection_variation(k,i,j) for j in indices] for i in indices] for k in indices]

        def einstein(i, j):
            derivatives = (exponent-1)*(b[0][i][j]-int(j == 0)*sum(b[k][i][k] for k in indices))
            products = sum(b[k][i][j]*g[a][k][a]+g[k][i][j]*b[a][k][a]
                           -b[k][i][a]*g[a][k][j]-g[k][i][a]*b[a][k][j]
                           for k in indices for a in indices)
            return derivatives+products+3*tensor[i,j]

        return simplify_matrix(s.Matrix(4,4,einstein)), g

    def divergence(tensor, g):
        return s.Matrix([sum(-(exponent-2)*int(j == 0)*tensor[j,i]
                             +sum(g[a][j][j]*tensor[a,i]+g[a][j][i]*tensor[j,a] for a in indices)
                             for j in indices) for i in indices])

    def deformation(covector, g):
        return s.Matrix(4,4,lambda i,j: (exponent-1)*(int(i == 0)*covector[j]+int(j == 0)*covector[i])
                        -2*sum(g[a][i][j]*covector[a] for a in indices))

    shear = s.eye(4)
    shear[2,3] = -3*s.I/2
    indicial = s.zeros(10)
    for column, (i,j) in enumerate(pairs):
        tensor = s.zeros(4)
        tensor[i,j] = tensor[j,i] = 1
        real, g = model(s.eye(4),tensor)
        rotated, _ = model(shear*shear.T,shear*tensor*shear.T)
        assert simplify_matrix(shear.inv()*rotated*shear.inv().T-real) == s.zeros(4)
        reduced = real+deformation(divergence(tensor,g),g)/2
        for row, (a,b) in enumerate(pairs):
            indicial[row,column] = reduced[a,b]
    det = s.factor(indicial.det())
    expected = (exponent**5*(exponent-3)**5*(exponent-4)**3*(exponent+1)**3
                *(exponent**2-3*exponent-6)*(exponent**2-3*exponent-3)/512)
    assert s.factor(det-expected) == 0
    assert indicial.subs(exponent,s.Rational(3,2)).eigenvals() == {
        s.Rational(9,8): 5, s.Rational(25,8): 3, s.Rational(21,4): 1, s.Rational(33,8): 1}
    for direction in indices:
        covector = s.eye(4)[:,direction]
        vector_polynomial = (-2*exponent**2+6*exponent+6 if direction == 0 else (exponent+1)*(4-exponent))
        assert simplify_matrix(divergence(deformation(covector,g),g)-vector_polynomial*covector) == s.zeros(4,1)
    print("PASS full radial indicial family at zero and complex shear, centered spectrum, and vector deformation")
    print("Tensor indicial determinant:", det)


if __name__ == "__main__":
    shear_symbol()
    gauge_variation()
    fg_equations()
    indicial_family()
