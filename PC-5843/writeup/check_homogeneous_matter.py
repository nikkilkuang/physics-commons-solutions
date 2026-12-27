"""Checks for the nonlinear homogeneous-base obstruction.

The high spherical harmonic is evaluated once by full coordinate tensors
and separately by the reduced polynomial used in the sign certificate.
"""
import mpmath as mp
import sympy as sp


def pencil(n,L,H):
    m = 1-2*n
    vertical, horizontal = n*n,n-L
    det = n*n*(n-2*L+H/2)
    source = ((vertical**2-horizontal**2)*(m*m-m+H)/4
              +(vertical+horizontal)*n*m*H/2-det*(m*m+m-H)/6)
    return det,source


def species_geometry():
    a,b,z = sp.symbols('a b z',real=True)
    c = sp.Matrix([a,b,-a-b])
    Pi = sp.eye(3)-sp.ones(3)/3
    T = Pi*sp.diag(*c)*Pi
    char = T.charpoly(z).as_expr()
    var = next(symbol for symbol in char.free_symbols if symbol.name=='z')
    assert sp.factor(char-var*(var*var-c.dot(c)/6))==0
    v=sp.Matrix([b,-a,a-b])
    v-=sp.ones(3,1)*sum(v)/3
    vv=Pi*sp.Matrix([x*x for x in v])
    assert sp.expand(6*vv.dot(vv)-v.dot(v)**2)==0
    n,s = sp.symbols('n s')
    L = n*n+n*s
    F = 3*(n*n-(n-L)**2/n**2)+(2-2*n)*(1-2*n-2*s)
    assert sp.factor(F-(4*n*n-2*n*s-3*s*s+2*s-1))==0
    G = n**4-(1-2*L)*n*n-3*L*L
    assert sp.factor(G+n*n*(1+4*n*s+3*s*s))==0
    print('Species eigenvalues, square projections, the mean obstruction and '
          'the charge-parallel indicial equation agree symbolically.')


def highest_harmonic_certificates():
    j,L,x,y = sp.symbols('j L x y',real=True)
    H = L*(4-2/(j+1))
    a = L/(j*(j+1))
    C0 = (1+2*a)/3
    d = (C0-(L-1)**2)/4
    Cpar = 2*C0-(L-1)**2
    det,source = pencil(sp.Integer(1),L,H)
    M = (H-4)**2-4*Cpar
    G = -(16-4*(1-2*H)-3*H**2)/6
    poly = sp.cancel(3*j*(j+1)**3*(M*source-4*d*G*det))
    assert sp.denom(poly)==1
    for first,left,right,sign in [(1,0,sp.Rational(1,8),-1),
                                  (2,sp.Rational(15,8),2,1)]:
        expr = sp.cancel((1+x)**5*poly.subs({L:(left+right*x)/(1+x),j:first+y}))
        coeff = sp.Poly(sign*expr,x,y).coeffs()
        assert len(coeff)==30 and min(coeff)>0
        print(f"Degree j>={first}, L in [{left},{right}]: "
              f"{len(coeff)} signed coefficients positive, minimum {min(coeff)}.")
    # Numerically re-evaluate the geometric factors, without coefficients
    # of the expanded polynomial, at both decisive endpoints and interiors.
    mp.mp.dps=50
    for j0 in [1,3,18,600]:
        for L0 in [mp.mpf(1)/100,mp.mpf(1)/8,mp.mpf(19)/10,mp.mpf(2)]:
            if j0==1 and L0>1:
                continue
            H0=2*L0*(2*j0+1)/(j0+1)
            C0n=(1+2*L0/(j0*(j0+1)))/3
            d0=(C0n-(L0-1)**2)/4
            det0,g0=pencil(1,L0,H0)
            m0=(H0-4)**2-4*(C0n+4*d0)
            gp=(3*H0*H0-8*H0-12)/6
            val=m0*g0-4*d0*gp*det0
            assert val<0 if L0<1 else val>0


def coordinate_projection():
    # Use the real two-form, spacetime-independent cone coordinates and
    # the entire Hessian of the test function, keeping both mixed planes.
    x,y=sp.symbols('x y',positive=True)
    psi,phi=sp.symbols('psi phi')
    coords=[x,psi,y,phi]
    a=sp.Rational(1,25)
    g=(1-y*y)*a
    dx,ds,dy,dp=[sp.eye(4)[:,i] for i in range(4)]
    sig=ds+y*dp
    sq=lambda w:w*w.T
    h=sq(dx)/x+x*sq(sig)+x/g*sq(dy)+x*g*sq(dp)
    hi=x*sq(dx)+sq(ds)/x+g/x*sq(dy)+sq(dp-y*ds)/(x*g)
    def exterior(one):
        mat=one.jacobian(coords)
        return mat.T-mat
    J=exterior(x*sig)
    for n,j,azimuth in [(1,2,0),(2,1,0),(1,2,2)]:
        if azimuth:
            # Pair the complex highest weight with the opposite test weight.
            # The angular phases cancel only after taking all derivatives.
            Y=(1-y*y)*sp.exp(2*sp.I*a*phi)
            Z=(1-y*y)**2*sp.exp(-4*sp.I*a*phi)
        else:
            Y,Z=sp.legendre(j,y),sp.legendre(2*j,y)
        pot=x**n*Y
        one=x*pot.diff(x)*sig+g*pot.diff(y)*dp-pot.diff(phi)*dy/g
        E=exterior(one)
        tr=sp.cancel(-sp.trace(hi*E*hi*J)/4)
        theta=E-tr*J
        det=sp.cancel(tr**2+sp.trace(hi*theta*hi*theta)/4)
        tensor=hi*(-tr*theta*hi*J-h*det/6)*hi
        m=1-2*n
        test=x**m*Z
        test_hess=sp.hessian(test,coords)
        raised=hi*sp.Matrix([test.diff(z) for z in coords])
        for i in range(4):
            for k in range(4):
                test_hess[i,k]-=sum(raised[l]*(h[l,k].diff(coords[i])+h[l,i].diff(coords[k])
                                               -h[i,k].diff(coords[l]))/2 for l in range(4))
        point={x:1,phi:0}
        inner=sp.cancel(sp.trace(tensor.subs(point)*test_hess.subs(point)))
        target=sp.integrate(Y**2*Z,(y,-1,1))
        assert target>0
        actual=sp.integrate(inner,(y,-1,1))/target
        detactual=sp.integrate(sp.cancel((det*Z).subs(point)),(y,-1,1))/target
        expected=pencil(sp.Integer(n),a*j*(j+1),a*2*j*(2*j+1))
        assert sp.factor(actual-expected[1])==0 and sp.factor(detactual-expected[0])==0
        print(f"Full coordinate projection n={n}, j={j}, azimuth={azimuth}: determinant {detactual}, "
              f"gravitational source {actual}.")


def physical_horizon_comparison():
    a,b,delta=sp.symbols('a b delta',positive=True)
    charges=[a,b,1/(a*b)]
    total=sum(charges)
    pairs=sum(charges[i]*charges[j] for i in range(3) for j in range(i))
    den=delta**2+total**2-4*pairs
    h=-total*delta/den
    fiber=delta**2/den**2
    drift=total*den/(delta*(delta**2+total**2))
    assert sp.factor(drift*(delta**2*fiber+h**2)+h)==0
    potential=[-v*(total-2*v)/den for v in charges]
    field=[potential[i]+v*h/delta for i,v in enumerate(charges)]
    inverse_mean=sum(1/v for v in charges)/3
    for v,basic in zip(charges,field):
        assert sp.factor(3*basic/sum(field)-(3-1/(v*inverse_mean))/2)==0
    adverse=[potential[i]-v*h/delta for i,v in enumerate(charges)]
    point={a:sp.Rational(3,2),b:sp.Rational(4,3),delta:4}
    error=(3*adverse[0]/sum(adverse)-3*field[0]/sum(field)).subs(point)
    assert error!=0
    print(f"Rotating horizon drift and all flux ratios verified. Reversing h gives ratio error {error}.")


if __name__=='__main__':
    species_geometry()
    highest_harmonic_certificates()
    coordinate_projection()
    physical_horizon_comparison()
