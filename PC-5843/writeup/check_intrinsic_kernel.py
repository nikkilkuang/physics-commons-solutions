"""Zeroth dilation, framed parameter rank and future-horizon normalization."""
import sympy as sp

from check_linearized_base import C, L, s, curvature_linearization


def gauge_rows():
    v,r,y=coords=sp.symbols('v r y',real=True,positive=True)
    A,B,Z=[sp.Function(n)(y) for n in ['A','B','Z']]
    delta=2+y; beta=1+y*y; gamma=1+2*y*y
    g=sp.Matrix([[-r*r*delta**2,1,r*beta],[1,0,0],[r*beta,0,gamma]])
    F=sp.Matrix([[0,delta,r],[ -delta,0,0],[-r,0,0]])
    def lie(X,tensor):
        jac=X.jacobian(coords)
        return sum((X[i]*tensor.diff(c) for i,c in enumerate(coords)),sp.zeros(3))+jac.T*tensor+tensor*jac
    Y=sp.Matrix([A/r,r*B,Z]);Hg=lie(Y,g)
    assert sp.factor(Hg[1,1]+2*A/r**2)==0
    assert sp.factor(Hg[1,0]-B-delta**2*A)==0
    assert sp.factor(Hg[1,2]-(A.diff(y)-beta*A)/r)==0
    aa=sp.factor(r**2*Hg[1,1]/2);bb=sp.factor(-Hg[1,0]-delta**2*aa)
    fix=sp.Matrix([aa/r,r*bb,0]); residual=Y+fix
    assert residual==sp.Matrix([0,0,Z])
    for tensor in [g,F]:
        got=(lie(Y,tensor)+lie(fix,tensor)).applyfunc(sp.simplify)
        assert (got-lie(residual,tensor)).applyfunc(sp.factor).is_zero_matrix and got[1,2]==0
    print('The homogeneous lapse and time corrections restore both radial Gaussian-null '
          'rows; after either order of gauge changes only the angular gauge remains.')


def equivariant_rank():
    # Equal-spin SU(2) action on the Hopf moment sphere. Rotating its axis
    # generates two independent derivatives of the spin split at coincidence.
    n=sp.Matrix(sp.symbols('n1:4')); bases=[sp.eye(3)[:,i] for i in range(3)]
    e=sp.symbols('epsilon'); A=sp.symbols('a',positive=True);D=sp.symbols('D',positive=True)
    eta=n[2]; G=(1-eta**2)*(A+e*eta);Q=1-A-3*e*eta
    invariant=(3*D/Q)*(1+G*Q.diff(eta)**2/Q**2)
    deriv=sp.factor(invariant.diff(e).subs(e,0)); assert sp.factor(deriv-9*D*eta/(1-A)**2)==0
    rotations=[n.cross(u).dot(sp.Matrix([sp.diff(deriv,c) for c in n])) for u in bases[:2]]
    matrix=sp.Matrix([deriv]+rotations).jacobian(n)
    assert matrix.det().factor()!=0
    kk=sp.Matrix(sp.symbols('k1:3'));K=sp.Matrix([kk[0],kk[1],-sum(kk)])
    raw=[(sp.prod(1-A+k for k in K))**sp.Rational(1,3)/(1-A+k) for k in K]
    diff=sp.Matrix([raw[0]-raw[2],raw[1]-raw[2]]).jacobian(kk).subs(dict.fromkeys(kk,0))
    # Evaluate on regular C=2 in a chart with unambiguous cube root.
    assert sp.factor(diff.det().subs(A,sp.Rational(1,2)))==12
    pol=curvature_linearization()[0]
    assert sp.factor(pol.subs(s,1)-L**2*(L-2)**2)==0
    assert sp.factor(pol.subs(L,2).diff(s,2).subs(s,1))!=0
    print('The three rotated spin-split directions are independent; the two traceless '
          'horizon-scalar directions have determinant 12 at a=b=1/2. The neutral '
          'degree-zero seed polynomial is L^2(L-2)^2.')


if __name__=='__main__':
    gauge_rows()
    equivariant_rank()
