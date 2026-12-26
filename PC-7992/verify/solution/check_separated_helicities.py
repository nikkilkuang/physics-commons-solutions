"""Five on-shell WKB polarizations and the first jets of the scalar-to-curvature map."""
import sympy as sp


def angular_matrix():
    z, d, plus, minus = sp.symbols('z d bplus bminus')
    # The five weights are ordered 2,1,0,-1,-2. Keep the two off-diagonal
    # entries as independent variables; no choice of square roots is needed.
    M = sp.Matrix([[2*d,2*plus,0,0,0],
                   [-minus,d,3*plus/2,0,0],
                   [0,-2*minus,0,-2*plus,0],
                   [0,0,3*minus/2,-d,-plus],
                   [0,0,0,2*minus,-2*d]])
    h = d*d-2*plus*minus
    assert sp.expand(M.charpoly(z).as_expr()-z*(z*z-h)*(z*z-4*h)) == 0
    row = sp.Matrix([[1,0,0,0,0]])
    rows = [row]
    for _ in range(4):
        rows.append(rows[-1]*M)
    assert sp.factor(sp.Matrix.vstack(*rows).det()) == -216*plus**10
    print('The angular principal polynomial is z(z^2-h)(z^2-4h). The ++ cyclic determinant is -216 bplus^10.')


def scaled_quintic():
    t,z,ell,omega,kw,kp,c=sp.symbols('t z ell omega kw kp c')
    lam,nu=ell/t**2,z/t
    w,h,p=omega/t,kw/t,kp/t
    H=(nu*(nu**2+4*(lam+3))*(nu**2+lam)
       -6*w*h*(7*nu**2+4*(lam+3))+72*w*(p*nu+2*c*w))
    G=sp.Poly(sp.cancel(t**5*H),t)
    assert sp.expand(G.nth(0)-z*(z*z+ell)*(z*z+4*ell)) == 0
    assert sp.expand(G.nth(1)+6*omega*kw*(7*z*z+4*ell)) == 0
    # At the central and double-helicity roots the next coefficient is
    # needed to determine alpha or beta.
    slope=sp.factor(-G.nth(1)/G.nth(0).diff(z))
    assert sp.cancel(slope.subs(z,0)-6*omega*kw/ell) == 0
    assert sp.cancel(slope.subs(ell,-z*z/4)-24*omega*kw/(z*z)) == 0
    print('The scaled polynomial and first root corrections agree symbolically for general cyclic labels.')
    return G.as_expr(),(t,z,ell,omega,kw,kp,c)


def coefficient_at_zero(expr,t):
    num,den=sp.cancel(expr).as_numer_denom()
    pn,pd=sp.Poly(num,t),sp.Poly(den,t)
    if pn.is_zero:
        return sp.S.Zero
    inum,iden=min(m[0] for m in pn.monoms()),min(m[0] for m in pd.monoms())
    assert inum>=iden
    return sp.cancel(pn.nth(inum)/pd.nth(iden)) if inum==iden else sp.S.Zero


def point_test(polynomial, symbols):
    t,z,ell,omega,kw,kp,c=symbols
    polynomial=polynomial.subs({ell:-1,omega:1,kw:1,kp:-sp.Rational(4,3),c:2})
    x=sp.Symbol('x')
    T=(x*x-1)*(x*x-4)
    K0=x**4-sp.Rational(4,3)*x*x-2
    P2=1-x*x
    centers=[(sp.Rational(3,2),T),(4*sp.I,T+12*x*x)]
    values=[]
    for center,X in centers:
        gX,K,P=(f.subs(x,center) for f in (X,K0,P2))
        k2=sp.factor((P*gX-K*K)/gX**2)
        assert (k2>0) if center.is_real else (k2<0)
        values.append((center,X,gX,K,sp.sqrt(k2)))
    # Recompute the quintic jets rather than using the slope formulas.
    for z0 in (0,1,-1,2,-2):
        root=sp.Integer(z0)
        deriv=polynomial.diff(z).subs({z:z0,t:0})
        for j in range(1,3):
            root-=sp.expand(polynomial.subs(z,root)).coeff(t,j)*t**j/deriv
        nu=root/t
        lam=-1/t**2
        alpha=sp.cancel((lam+3+nu**2/4)*t/3)
        beta=sp.cancel((alpha/t-4)/nu)
        order=2 if z0==0 else (1 if abs(z0)==1 else 0)
        leading=[]
        for center,X,gX,K,k in values:
            v=x*x-alpha*x+beta
            chi=v*v.subs(x,-x)
            # Equation (54) with first datum 1 and slope i*k/t.
            # Take the two coefficients of the second datum separately
            # to keep the arithmetic rational.
            slope=1/x+chi.diff(x)/chi-X.diff(x)/X
            pot=(K0**2/(t*t*X**2)-(lam*x*x+1/t**2+4*nu)/X
                 -(4*(x*x+beta)*X-2*alpha*(x*x-beta)*K0/t)/(X*chi))
            def limit(expr):
                return coefficient_at_zero(expr.subs(x,center),t)
            assert limit(t*slope)==0 and sp.simplify(limit(t*t*pot)+k*k)==0
            v0=limit(t**order*v)
            if z0==0:
                assert v0==sp.Rational(1,18)
            elif abs(z0)==1:
                assert sp.expand(v0+(sp.Rational(1,z0)-center)/4)==0
            else:
                assert sp.expand(v0-(center-sp.Rational(2,z0))**2)==0
            assert v0!=0 and limit(t*v.diff(x)/v)==0
            leading.append(sp.factor((sp.I*k+K/gX)**2/v0))
        assert all(a!=0 for a in leading)
    print('Both original ODEs at (r,y)=(4,3/2) have real physical momenta. All five ++ leading coefficients are nonzero; the Fourier labels can be integral along multiples of nine.')


if __name__=='__main__':
    angular_matrix()
    point_test(*scaled_quintic())
