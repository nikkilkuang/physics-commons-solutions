"""One-horizon reconstruction. Check the moments, all root types and independent spacetime data."""
import mpmath as mp
import sympy as sp

from check_numeric import curvature


def intrinsic_identities():
    c, b, t, lam, q = sp.symbols("c B t lambda q", real=True)
    eta = 1-lam*b
    jtot = b*eta*t/2
    B0 = 1+eta*t**2
    X = b*(1-c**2)*(B0+lam*b*t*t*c*c)/(1+t*t*c*c)
    f = 3*c-c**3+t*t*c*(1-c*c)**2/(1+t*t*c*c)
    j = jtot*f.diff(c)/(4*b)
    Z = eta*(1+t*t)**2/(b*(1+sp.I*t*c)**3)
    real, imag = sp.expand_complex(Z).as_real_imag()
    assert sp.factor(-X.diff(c,2)/(2*b*b)-lam-real)==0
    assert sp.factor(4*j.diff(c)/b-imag)==0
    assert sp.factor(3*Z*Z.diff(c,2)-4*Z.diff(c)**2)==0
    assert all(sp.factor(X.diff(c).subs(c,i)+2*i*b)==0 and
               sp.factor(j.subs(c,i))==0 for i in (-1,1))
    prim0 = -1/(2*q*(1+q*c)**2)
    prim1 = -1/(q*q*(1+q*c))+1/(2*q*q*(1+q*c)**2)
    def jump(expr):
        return expr.subs(c,1)-expr.subs(c,-1)
    assert sp.factor(prim0.diff(c)-(1+q*c)**-3)==0
    assert sp.factor(prim1.diff(c)-c*(1+q*c)**-3)==0
    assert sp.factor(jump(prim0)-2/(1-q*q)**2)==0
    assert sp.factor(jump(prim1)+q*jump(prim0))==0
    assert sp.factor(jtot*(f.subs(c,1)-f.subs(c,-1))/4-jtot)==0
    r2 = b/B0
    xi = 1+lam*t*t*r2
    assert sp.factor(xi-(1+t*t)/B0)==0
    assert sp.factor((1-lam*r2)-eta*(1+t*t)/B0)==0
    mkerr_a = t*r2*(1+t*t)*(1-lam*r2)/2
    assert sp.factor(mkerr_a/xi**2-jtot)==0
    # An infinitesimal polar-regular distortion at fixed area and angular momentum fails the test.
    distorted_X_term=(1-c*c)**2
    deltaZ=-distorted_X_term.diff(c,2)/(2*b)
    test=3*(deltaZ*Z.diff(c,2)+Z*deltaZ.diff(c,2))-8*Z.diff(c)*deltaZ.diff(c)
    assert sp.simplify(test.subs({b:1,t:0,lam:-1,c:0}))==-72
    print("PASS curvature and flux profiles, complex latitude moments, inverse parameters and fixed-charge distortion")


def model_identities():
    r,b,a,lam,eps,rho,c = sp.symbols("r b a lambda epsilon rho c", nonzero=True, real=True)
    def radial(rval, spin2):
        mass=(b*b+spin2)*(1-lam*b*b)/(2*b)
        return (rval*rval+spin2)*(1-lam*rval*rval)-2*mass*rval
    R=radial(r,a*a)
    deriv=R.diff(r).subs(r,b)
    assert sp.factor(deriv/b-(1-a*a/b**2-lam*(3*b*b+a*a)))==0
    V=R.diff(r,2).subs(r,b)/2
    assert sp.factor(V-(1-lam*a*a-6*lam*b*b))==0
    spin2=a*a-eps*b/(1+lam*b*b)
    series=sp.Poly(sp.expand(radial(b+eps*rho,spin2)),eps)
    assert sp.factor(series.nth(1)-deriv*rho)==0
    assert sp.factor(series.nth(2)-rho-V*rho*rho)==0
    # In the multiple-root case the actual limiting Komar density of (41) recovers (38).
    t=sp.symbols("t",nonzero=True,real=True)
    extlam=(1-t*t)/(b*b*(3+t*t))
    a=t*b
    xi=1+extlam*a*a
    B=(b*b+a*a)/xi
    sig=b*b+a*a*c*c
    P=(1-c*c)*(1+extlam*a*a*c*c)
    X=B**2*P/sig
    k0=2*a*b*xi/(b*b+a*a)
    J=t*B*(1-extlam*B)/2
    f=3*c-c**3+t*t*c*(1-c*c)**2/(1+t*t*c*c)
    assert sp.factor(k0*X/(8*sig)-J*f.diff(c)/(4*B))==0
    triple=-3+2*sp.sqrt(3)
    assert sp.simplify((1-(1-t*t)*(t*t+6)/(3+t*t)).subs(t**2,triple))==0
    # Radial and tangential Ricci eigenvalues of dr^2/f + r^2 dOmega^2.
    mass=sp.symbols("M",nonzero=True)
    f=1-2*mass/r-lam*r*r
    er=-f.diff(r)/r
    et=(1-f-r*f.diff(r)/2)/r**2
    assert sp.factor((er-2*lam)**2+2*(et-2*lam)**2-6*mass**2/r**6)==0
    print("PASS simple-root slope, near-horizon scaling, limiting Komar density, triple root and static Ricci invariant")


def marginal_spheres():
    # Lie derivatives restricted to the sphere for the metric (14a), using actual unit normals.
    tau, phi, r, p = sp.symbols("tau phi r p", real=True)
    base = sp.Function("H", positive=True)(p)
    P = sp.Function("P", positive=True)(p)
    R = sp.Function("R", positive=True)(r)
    shift = sp.Function("w")(r)
    X = P/base
    metric = sp.diag(-base*R, X, base/R, base/P)
    metric[0,0] += X*shift**2
    metric[0,1] = metric[1,0] = -X*shift
    coords=(tau, phi, r, p)
    ntime=sp.Matrix([1,shift,0,0])/sp.sqrt(base*R)
    nrad=sp.Matrix([0,0,sp.sqrt(R/base),0])
    for normal in (ntime+nrad,ntime-nrad):
        assert sp.simplify((normal.T*metric*normal)[0])==0
        for i in (1,3):
            assert sp.simplify((metric*normal)[i])==0
            for j in (1,3):
                lie=sum(normal[k]*metric[i,j].diff(coords[k])
                        +metric[k,j]*normal[k].diff(coords[i])
                        +metric[i,k]*normal[k].diff(coords[j]) for k in range(4))
                assert sp.simplify(lie)==0
    print("PASS both full null second fundamental forms on the rotating equal-area spheres")


def spacetime_horizon_checks(lam,rh,a):
    """No intrinsic rational formula is used to form K, j or the dual shift."""
    mass=(rh**2+a*a)*(1-lam*rh**2)/(2*rh)
    xi=1+lam*a*a
    B=(rh*rh+a*a)/xi
    def R(r):
        return (r*r+a*a)*(1-lam*r*r)-2*mass*r
    deriv=mp.diff(R,rh)
    orientation=mp.sign(deriv)
    kappa=abs(deriv)/(2*(rh*rh+a*a))
    omega=a*xi/(rh*rh+a*a)
    def gram(r,c):
        sig=r*r+a*a*c*c
        P=(1-c*c)*(1+lam*a*a*c*c)
        tt=(-R(r)+a*a*P)/sig
        tp=(a*(1-c*c)*R(r)-a*(r*r+a*a)*P)/(xi*sig)
        pp=(-a*a*(1-c*c)**2*R(r)+(r*r+a*a)**2*P)/(xi*xi*sig)
        return tt,tp,pp
    def shift(r,c):
        _,tp,pp=gram(r,c)
        return -tp/pp
    def X(c):
        return gram(rh,c)[2]
    def j(c):
        # A*w_x dy/(B dc) with sign set by orientation of the horizon side.
        P=(1-c*c)*(1+lam*a*a*c*c)
        return -orientation*xi*X(c)**2*mp.diff(lambda r:shift(r,c),rh)/(8*B*P)
    def Z(c):
        return -mp.diff(X,c,2)/(2*B**2)-lam+4j*mp.diff(j,c)/B
    c=mp.mpf(1)/3
    def cross(r):
        _,tp,pp=gram(r,c)
        return tp+omega*pp
    def norm(r):
        tt,tp,pp=gram(r,c)
        return tt+2*omega*tp+omega**2*pp
    dual=-kappa*mp.diff(cross,rh)/mp.diff(norm,rh)
    residual=abs(3*Z(c)*mp.diff(Z,c,2)-4*mp.diff(Z,c)**2)
    measured_J=B*mp.quad(j,[-1,0,1])
    assert abs(measured_J-orientation*mass*a/xi**2)<mp.mpf('1e-44')
    assert abs(dual-4*j(c))<mp.mpf('1e-44')
    assert residual<mp.mpf('1e-43')
    print(f"BL root r={float(rh):g}, a={float(a):g}, lambda={float(lam):+.7f}, "
          f"radial sign={int(orientation):+}, mass sign={int(mp.sign(mass)):+}, "
          f"horizon ODE residual {mp.nstr(residual,4)}")


def near_horizon_ricci(t):
    rh=mp.mpf(1)
    a=t
    lam=(1-t*t)/(3+t*t)
    xi=1+lam*a*a
    B=(1+a*a)/xi
    k0=2*a*xi/(1+a*a)
    V=1-lam*a*a-6*lam
    def metric(r,theta):
        sig=1+a*a*mp.cos(theta)**2
        dt=1+lam*a*a*mp.cos(theta)**2
        X=B**2*mp.sin(theta)**2*dt/sig
        F=r+V*r*r
        G=mp.matrix(4)
        G[0,0]=-sig*F+X*(k0*r)**2
        G[0,1]=G[1,0]=X*k0*r
        G[1,1]=X
        G[2,2]=sig/F
        G[3,3]=sig/dt
        return G
    r=mp.mpf(1)/4
    th=mp.pi/3
    ric,_=curvature(metric,4,r,th)
    G=metric(r,th)
    err=max(abs(ric[i,j]-3*lam*G[i,j]) for i in range(4) for j in range(4))
    assert err<mp.mpf('1e-43')
    vkind='zero' if abs(V)<mp.mpf('1e-43') else ('positive' if V>0 else 'negative')
    print(f"near-horizon t={float(t):.8f}, V {vkind}, 4D Ricci residual {mp.nstr(err,4)}")


if __name__=="__main__":
    intrinsic_identities()
    model_identities()
    marginal_spheres()
    mp.mp.dps=48
    m=mp.mpf
    for lam,rh,a in [(m(1)/36,m(2),m(1)/2),(-m(1)/36,m(2),m(1)/2),
                     (m(1)/36,m(5),m(1)/2),(-m(1)/36,m(2)/5,m(3)/4),
                     (m(1)/36,m(7),m(2)/5)]:
        spacetime_horizon_checks(lam,rh,a)
    for t in (m(1)/2,m(3)/4,m(3)/2,mp.sqrt(2*mp.sqrt(3)-3)):
        near_horizon_ricci(t)
