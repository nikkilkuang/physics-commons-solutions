"""Check the nonlinear curvature identities against Einstein metrics and general tensors."""
import sympy as s


def clean(expr):
    return s.factor(s.cancel(expr))


def check_matrix_identities():
    # Frame calculation with unrestricted symmetric D and independent covectors.
    a, b, c, v, N = s.symbols("a b c v N", nonzero=True)
    n = s.Matrix(s.symbols("n1:3"))
    w = s.Matrix(s.symbols("v1:3"))
    D = s.Matrix([[a, b], [b, c]])
    J = D.adjugate()
    u = v*N
    du = v*n+N*w
    dK = -2*J*n/u
    hess_N = (N*D-n*w.T-w*n.T)/v
    div_udK = -2*(v*dK.dot(n)+s.trace(J*hess_N))
    resid = (div_udK+2*du.dot(dK))/u+4*D.det()/v**2
    assert clean(resid) == 0
    assert (D*dK+2*D.det()*n/u).applyfunc(clean) == s.zeros(2, 1)
    assert (-2*J*(N*D/v)/u+2*D.det()*s.eye(2)/v**2).applyfunc(clean) == s.zeros(2)
    print("PASS arbitrary-frame divergence, determinant drift and critical Hessian")


def connection(coords, metric):
    inv = metric.inv()
    size = len(coords)
    return [[[clean(sum(inv[k,l]*(s.diff(metric[l,j],coords[i])
                                    +s.diff(metric[i,l],coords[j])
                                    -s.diff(metric[i,j],coords[l])) for l in range(size))/2)
              for j in range(size)] for i in range(size)] for k in range(size)]


def ricci(coords, ch):
    size = len(coords)
    return s.Matrix(size, size, lambda i,j: clean(sum(
        s.diff(ch[k][i][j],coords[k])-s.diff(ch[k][i][k],coords[j])
        +sum(ch[k][i][j]*ch[l][k][l]-ch[k][i][l]*ch[l][j][k] for l in range(size))
        for k in range(size))))


def check_c_metric():
    t, x, y, phi = s.symbols("t x y phi", real=True)
    A = s.symbols("A", positive=True)
    alpha, Lam = s.symbols("alpha Lambda", real=True)
    # Differentiate arbitrary structure functions before imposing their cubic form.
    G = s.Function("G", positive=True)(x)
    F = s.Function("F", positive=True)(y)
    Gc = (1-x**2)*(1+2*alpha*x)
    Fc = -Gc.subs(x,y)-Lam/(3*A**2)
    def cubic(expr):
        return clean(expr.subs({G:Gc,F:Fc}).doit())
    coords = (t,x,y,phi)
    g = s.diag(-F,1/G,1/F,G)/(A*(x-y))**2
    tensor = ricci(coords,connection(coords,g))-Lam*g
    assert tensor.applyfunc(cubic) == s.zeros(4)
    coords = (x,y)
    h = s.diag(G**-2,1/(G*F))
    inv = h.inv()
    ch = connection(coords,h)
    K = clean(s.trace(inv*ricci(coords,ch))/2)
    assert clean(K-(G*s.diff(G,x,2)/2-s.diff(G,x)**2/4)) == 0
    assert clean(s.diff(K,x)-G*s.diff(G,x,3)/2) == 0
    u = s.sqrt(F/G)
    v = A*(x-y)/s.sqrt(G)
    N = u/v
    def d(f):
        return s.Matrix([s.diff(f,z) for z in coords])
    def Hess(f):
        return s.Matrix(2,2,lambda i,j:
                        clean(s.diff(f,coords[i],coords[j])-sum(
                            ch[k][i][j]*s.diff(f,coords[k]) for k in range(2))))
    D = inv*Hess(v)+v*K*s.eye(2)
    # On a one-form the action is the transpose of the tangent endomorphism.
    first = (u*d(K)+2*D.adjugate().T*d(N)).applyfunc(clean)
    second = clean(s.trace(inv*Hess(K))+3*(d(u).T*inv*d(K))[0]/u+4*D.det()/v**2)
    assert first.applyfunc(cubic) == s.zeros(2,1)
    assert cubic(second) == 0
    constraint = v**2*K+(d(v).T*inv*d(v))[0]+Lam-2*v/N*(d(v).T*inv*d(N))[0]
    assert cubic(constraint) == 0
    assert clean((Hess(u)-u*(K*h+2*Hess(v)/v))[0,1]) == 0
    assert cubic(s.diff(K,x)+6*alpha*G) == 0
    endpoints = [clean(cubic(K).subs(x,sgn)) for sgn in (-1,1)]
    assert endpoints == [-(2*alpha-1)**2,-(2*alpha+1)**2]
    print("PASS exact four-dimensional C-metric Ricci and both curvature identities; K_x=-6 alpha G")
    print("C-metric axis limits:", *endpoints)


def check_horizon_and_critical_control():
    z, s0, kap = s.symbols("z s kappa", real=True, nonzero=True)
    X = s.Function("X", positive=True)(z)
    # Proper-normal horizon data in h=ds^2+b^2 dz^2 and azimuthal radius P.
    mu = s.Function("mu")(z)
    b = (1+s0**2*mu)/s.sqrt(X)
    P = s.sqrt(X)*(1+s0**2*mu)
    Kh = -s.diff(b,s0,2)/b
    lap_P = s.diff(b*s.diff(P,s0),s0)/b+s.diff(s.diff(P,z)/b,z)/b
    curvature = P**2*Kh+P*lap_P-s.diff(P,s0)**2-(s.diff(P,z)/b)**2
    horizon = clean(curvature.subs(s0,0))
    assert clean(s.diff(horizon,z)-X*s.diff(X,z,3)/2) == 0
    assert clean(horizon-X*s.diff(X,z,2)/2+s.diff(X,z)**2/4) == 0
    # A non-Morse critical sphere in the exact Kottler model.
    r, y, M, Lam = s.symbols("r y M Lambda", positive=True)
    f = 1-2*M/r-Lam*r**2/3
    rc = (3*M/Lam)**s.Rational(1,3)
    assert clean(s.diff(f,r).subs(r,rc)) == 0
    # First conformal change by r removes all r derivatives from the angular warp.
    hbar = s.diag(1/(r**2*f),1)/(s.sin(y)**2)
    ch = connection((r,y),hbar)
    K = s.trigsimp(s.trace(hbar.inv()*ricci((r,y),ch))/2)
    assert K == -1
    print("PASS arbitrary smooth horizon coefficient and K=-1 through the Kottler critical sphere")


if __name__ == "__main__":
    check_matrix_identities()
    check_c_metric()
    check_horizon_and_critical_control()
