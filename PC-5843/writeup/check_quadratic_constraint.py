"""Independent tensor and flux checks of the STU fixed-base quadratic constraint."""
import sympy as sp
import mpmath as mp


def species_tensor():
    v,h,m,n=sp.symbols('v h m n',real=True)
    J=sp.zeros(4)
    J[0,1]=J[2,3]=1;J=J-J.T
    D=sp.zeros(4);D[0,1]=v;D[2,3]=h;D[0,2]=D[1,3]=m;D[0,3]=n;D[1,2]=-n;D=D-D.T
    assert J.T*D*J==D
    phi=-(v+h)/2;theta=D+phi*J
    norm=(theta.T*theta).trace()/4
    det2=v*h-m*m-n*n
    assert sp.factor(phi*phi-norm-det2)==0
    T=phi*theta*J-sp.eye(4)*det2/6
    assert T==T.T
    V,H=sp.symbols('V H')
    assert sp.factor((T*sp.diag(V/2,V/2,H/2,H/2)).trace()
                     -(v*v-h*h)*(V-H)/4+det2*(V+H)/6)==0
    print('All complex Hermitian components, including both mixed entries, '
          'give the quadratic tensor and the 1/6 determinant term.')


def radial_flux():
    x,y=sp.symbols('x y',positive=True); a,b=sp.Rational(5,17),sp.Rational(8,17)
    G=(1-y*y)*(a+b+(a-b)*y)/2; U=x*(1+4*x)
    dx,dpsi,dy,dphi=[sp.eye(4)[:,i] for i in range(4)]; sigma=dpsi+y*dphi
    prod=lambda z:z*z.T
    g=prod(dx)/U+U*prod(sigma)+x/G*prod(dy)+x*G*prod(dphi)
    gi=U*prod(dx)+prod(dpsi)/U+G/x*prod(dy)+prod(dphi-y*dpsi)/(x*G)
    X=[x,sp.Symbol('psi'),y,sp.Symbol('phi')]
    jj=x*sigma
    def curl(one):
        M=one.jacobian(X);return M.T-M
    J=curl(jj); upperJ=gi*J
    Gamma=sp.Matrix(4,4,lambda i,j: U*(g[0,j].diff(X[i])+g[0,i].diff(X[j])-g[i,j].diff(x))/2)
    avg=lambda p:sp.integrate(sp.cancel(p),(y,-1,1))/2
    profiles=[x*(1+y)+x*x*(y*y-sp.Rational(1,3)),(1-x)*y+x**3/3]
    profiles.append(-sum(profiles))
    flux=0; A=0; B=0; helic=0
    for p in profiles:
        one=U*p.diff(x)*sigma+G*p.diff(y)*dphi
        F=curl(one)
        # The trace and determinant are computed from the full 2-form before taking its divergence.
        phi=-sp.cancel(sp.trace(-gi*F*gi*J)/4)
        tform=F+phi*J
        theta2=sp.cancel(-sp.trace(gi*tform*gi*tform)/4)
        det2=sp.cancel(phi*phi-theta2)
        upper=(gi*(phi*tform*upperJ-g*det2/6)*gi).applyfunc(sp.cancel)
        inner=sp.diff(x*upper[0,0],x)+sp.diff(x*upper[2,0],y)+x*sp.trace(Gamma*upper)
        flux+=avg(inner)
        vv=F[0,1];hh=(F[2,3]-y*F[2,1])/x
        A+=avg((vv*vv-hh*hh)/4);B+=avg(det2/6)
        helic+=avg(one[1]*F[2,3]-one[3]*F[2,1])
    assert sp.factor(flux-U*(x*(A-B).diff(x)+2*A))==0
    assert sp.factor(helic.diff(x)-12*x*B)==0
    invariant=x*x*(A-B)+helic/6
    assert sp.factor(invariant.diff(x)-x*flux/U)==0
    # This x-dependent, nondiagonal closed triple is not an STU solution.
    assert sp.factor(flux.diff(x))!=0
    print('A full coordinate divergence on an unequal-spin base, integrated over its '
          'axes, gives the radial first integral. The off-shell triple has nonconstant flux.')


def boundary_powers():
    h=sp.symbols('s');coef=(h*h-1)/4+(1+h)/6
    assert sp.factor(coef-(3*h-1)*(1+h)/12)==0
    assert coef.subs(h,0)==-sp.Rational(1,12)
    # Independent finite-radius quadrature on exact smooth closed (1,1) test forms dp^c.
    # At z=1/sqrt(x), a potential x^(-nu-1)*p(eta) gives a tangential form of order x^-nu.
    mp.mp.dps=60
    a,b=mp.mpf(5)/17,mp.mpf(8)/17
    for nu in [mp.mpf(0),mp.mpf(1)/2,mp.mpf(1),mp.mpf(3)/2]:
        x=mp.mpf('1e17'); S=1+4*x
        def parts(y):
            G=(1-y*y)*(a+b+(a-b)*y)/2
            Gp=((a-b)*(1-y*y)-2*y*(a+b+(a-b)*y))/2
            p=1+y+y*y;dp=1+2*y;hh0=-4*(nu+1)*p
            # Scale the form by x^nu at the evaluation sphere (not before differentiating).
            moment=-(nu+1)*S*p/x
            Av=(nu+1)*((nu+1)*S/x-4)*p
            H=moment+(Gp*dp+2*G)/x
            m2=(nu+1)**2*S*G*dp**2/x**2
            # (A_psi dpsi+A_phi dphi) wedge d A in the sphere orientation.
            helic=moment*H+G*dp/x*((nu+1)*S*dp/x)
            return ((Av**2-H**2)/4-(Av*H-m2)/6+helic/6,hh0**2)
        num=mp.quad(lambda y:parts(y)[0],[-1,1]);den=mp.quad(lambda y:parts(y)[1],[-1,1])
        limit=(3*nu-1)*(nu+1)/12
        assert abs(num/den-limit)<mp.mpf('1e-15')
        print('nu='+mp.nstr(nu,4)+' leading normalized flux='+mp.nstr(num/den,13))


if __name__=='__main__':
    species_tensor()
    radial_flux()
    boundary_powers()
