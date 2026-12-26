"""Coordinate and physical checks for the round conformal end and its time flow."""

from itertools import product
import sympy as s


def tangential_einstein():
    # Independent linearized five-dimensional Christoffels about the flat
    # boundary chart of AdS. The perturbation has all tangential entries.
    z,m = s.symbols("z m", positive=True)
    eta = s.diag(-1,1,1,1)
    G = s.diag(1,eta)/z**2
    inv=G.inv()
    C=s.Matrix([[2,1,-2,3],[1,3,4,1],[-2,4,-1,2],[3,1,2,5]])
    H=s.diag(0,C)*z**(m-2)
    dinv=-inv*H*inv

    def derivative(tensor, index, i, j):
        return tensor[i,j].diff(z) if index==0 else 0

    def raw(g, inverse):
        return [[[s.factor(sum(inverse[a,b]*(derivative(g,i,b,j)
                 +derivative(g,j,b,i)-derivative(g,b,i,j)) for b in range(5))/2)
                 for j in range(5)] for i in range(5)] for a in range(5)]

    gamma=raw(G,inv)
    left,right=raw(H,inv),raw(G,dinv)
    dgamma=[[[s.factor(left[k][i][j]+right[k][i][j]) for j in range(5)]
             for i in range(5)] for k in range(5)]
    trace=s.trace(eta.inv()*C)
    for i,j in product(range(1,5),repeat=2):
        value=dgamma[0][i][j].diff(z)
        for a,b in product(range(5), repeat=2):
            value += (dgamma[a][a][b]*gamma[b][i][j]+gamma[a][a][b]*dgamma[b][i][j]
                      -dgamma[a][j][b]*gamma[b][i][a]-gamma[a][j][b]*dgamma[b][i][a])
        expected=m*z**(m-2)*((4-m)*C[i-1,j-1]+trace*eta[i-1,j-1])/2
        assert s.factor(value+4*H[i,j]-expected)==0
    print("All 16 tangential Einstein coefficients give the radial indicial "
          "expression for symbolic degree m, including the trace-only fourth order.")


def matter():
    x,y,u=s.symbols("x y u",real=True)
    phi=s.Matrix([x,y,-x-y])
    kinetic=phi.jacobian([x,y]).T*phi.jacobian([x,y])
    potential=4*sum(s.exp(-i) for i in phi)
    assert s.hessian(potential,(x,y)).subs({x:0,y:0})==4*kinetic
    assert s.factor(u*(u-4)+4)==(u-2)**2
    eta=s.diag(-1,1,1,1)
    E1,E2,E3,B1,B2,B3 = variables=s.symbols("E1 E2 E3 B1 B2 B3")
    F=s.Matrix([[0,E1,E2,E3],[-E1,0,B3,-B2],[-E2,-B3,0,B1],[-E3,B2,-B1,0]])
    FF=F*eta*F.T
    stress=FF-s.trace(eta*FF)*eta/4
    assert s.factor(stress[0,0]-sum(q*q for q in variables)/2)==0
    # Even a null field, with F^2 exactly zero, has nonzero obstruction.
    null={E1:1,B2:1,E2:0,E3:0,B1:0,B3:0}
    assert s.trace(eta*FF).subs(null)==0 and stress[0,0].subs(null)==1

    # On a null branch at the horizon, radial magnetic rows are free but the
    # contracted squared norm only sees the positive spatial three-block.
    h=s.diag(2,3,5)
    horizon=s.diag(s.Matrix([[0,1],[1,0]]),h)
    space=s.Matrix([[0,2,1],[-2,0,-3],[-1,3,0]])
    flux=s.zeros(5)
    flux[2:5,2:5]=space
    flux[1:2,2:5]=s.Matrix([[u,x,y]])
    flux[2:5,1:2]=-flux[1:2,2:5].T
    inv=horizon.inv()
    full=-s.trace((inv*flux)**2)
    assert s.factor(full+s.trace((h.inv()*space)**2))==0 and full>0
    print("The STU scalar mass and the positive sum of boundary electric and "
          "magnetic squares are exact. A null Maxwell stress and a horizon "
          "two-form with arbitrary mixed radial components pass the sign tests.")


def conformal_generators():
    G=s.diag(-1,-1,1,1,1,1)
    col=s.eye(6).col
    j=s.Matrix([[0,-1],[1,0]])
    J=s.diag(j,j,-j)
    u,v=col(0)+col(2),col(1)+col(3)
    nil=u*v.T*G-v*u.T*G
    assert nil.rank()==2 and (nil**2).is_zero_matrix and (J**2)==-s.eye(6)
    for A in (nil,J):
        assert (A.T*G+G*A).is_zero_matrix
        for i,k in product(range(2),range(2,6)):
            X=col(i)+col(k)
            assert (X.T*G*X)[0]==0 and (X.T*A.T*G*A*X)[0]==0
    assert (nil*u).is_zero_matrix and (nil*v).is_zero_matrix
    t=s.symbols("t", real=True)
    # Negative-plane projection controls global Einstein time. Its angle
    # derivative for an affine nonzero line has exactly this bounded integral.
    w=s.Matrix([1,t])
    speed=s.det(w.row_join(w.diff(t)))/w.dot(w)
    assert s.integrate(speed,(t,-s.oo,s.oo))==s.pi
    # Boundary Hessian expansion versus global AdS in ordinary radius.
    omega,ell,r=s.symbols("omega ell r",positive=True)
    assert s.expand(-ell**2*(1+r*r)*omega**2+ell**2*r*r*omega**2)==-ell**2*omega**2
    print("The compact and nilpotent ambient generators have the required "
          "squares and null boundary norms. A nilpotent time-angle interval "
          "has length at most pi; the round AdS Hopf norm is -ell^2 omega^2.")


def physical_collar():
    # Work in a non-diagonal spatial metric and include a nontrivial time potential.
    # Pull back the full spacetime matrix before contracting the lifted tangent.
    f = s.symbols("f", positive=True)
    h = s.Matrix([[3,1,0,1],[1,4,1,0],[0,1,5,1],[1,0,1,6]])
    omega = s.Matrix([2,-1,3,-2])
    metric = s.diag(0, h / f)
    connection = s.Matrix([1, *omega])
    metric -= f**2 * connection * connection.T
    direction = s.Matrix([1,2,-1,3])
    speed = s.sqrt(direction.dot(h*direction)) / f**s.Rational(3,2)
    for sign in (-1, 1):
        lifted = s.Matrix([speed - sign*omega.dot(direction), *(sign*direction)])
        assert s.simplify(lifted.dot(metric*lifted)) == 0
        assert s.simplify((metric*lifted)[0]+f**2*speed) == 0

    # Invert the full Gaussian-null metric, with angular off-diagonal entries.
    lam, delta = s.symbols("lambda delta", real=True)
    beta = s.Matrix(s.symbols("b1:4"))
    gamma = s.Matrix([[3,1,0],[1,4,1],[0,1,5]])
    g = s.diag(s.Matrix([[-lam**2*delta**2,1],[1,0]]), gamma)
    g[0,2:5] = lam*beta.T
    g[2:5,0] = lam*beta
    dtime = s.Matrix([1,-1,0,0,0])
    assert s.factor(dtime.dot(g.inv()*dtime) + 2
                    - lam**2*(delta**2+beta.dot(gamma.inv()*beta))) == 0

    # An independent numerical solve samples arbitrary SPD angular frames.
    import numpy as np
    rng = np.random.default_rng(5843)
    largest_error = 0.
    for _ in range(40):
        frame = rng.normal(size=(3,3))
        spatial = frame.T @ frame + np.eye(3)
        shift = rng.normal(size=3)
        radial = rng.uniform(.001,.05)
        electric = rng.uniform(.1,3.)
        metric_n = np.zeros((5,5))
        metric_n[0,0] = -(radial*electric)**2
        metric_n[0,1] = metric_n[1,0] = 1
        metric_n[0,2:] = metric_n[2:,0] = radial*shift
        metric_n[2:,2:] = spatial
        covector = np.array([1.,-1.,0.,0.,0.])
        measured = covector @ np.linalg.solve(metric_n, covector)
        expected = -2+radial**2*(electric**2+shift @ np.linalg.solve(spatial,shift))
        largest_error = max(largest_error, abs(measured-expected))
        assert measured < 0 and abs(measured-expected) < 2.e-14
    print("The forward and reversed optical lifts are future-null. The symbolic "
          "Gaussian-null inverse and 40 independent numerical systems agree; "
          f"maximum absolute discrepancy {largest_error:.2g}.")


def compact_boundary_rotation():
    # Conjugate a spatial circle by a complex-linear Lorentz boost.
    # Its invariant negative line need not be the initial time plane.
    unit = s.eye(2)
    skew = s.Matrix([[0,-1],[1,0]])
    hermitian_metric = s.diag(-1,-1,1,1,1,1)
    hopf = s.diag(skew,skew,skew)
    rotation = s.diag(s.zeros(2),2*skew,-3*skew)
    boost = s.eye(6)
    c, v = s.Rational(5,3), s.Rational(4,3)
    boost[:2,:2] = c*unit
    boost[2:4,2:4] = c*unit
    boost[:2,2:4] = boost[2:4,:2] = v*unit
    assert boost.T*hermitian_metric*boost == hermitian_metric
    assert boost*hopf == hopf*boost
    observed = boost*rotation*boost.inv()
    negative_line = boost[:,:2]
    assert (observed*hopf-hopf*observed).is_zero_matrix
    assert negative_line.T*hermitian_metric*negative_line == -unit
    assert (observed*negative_line).is_zero_matrix
    assert not (observed[:2,:2]).is_zero_matrix
    print("A compact angular generator commuting with the Hopf time "
          "has zero time-angle speed in its invariant negative complex "
          "line even after a nontrivial conformal conjugation.")


if __name__ == "__main__":
    tangential_einstein()
    matter()
    conformal_generators()
    physical_collar()
    compact_boundary_rotation()
