"""Check the auxiliary Bianchi gauge, meridian coordinates and compact horizon equations."""
import sympy as sp

from check_ads_fredholm import metric_symbol, ricci_point


def compact_equations():
    # Work in the rational coordinates tan(x/2), tan(y/2). This tests all jets
    # in the meridian Einstein equations without numerical trigonometry.
    u,v,scale,omega = sp.symbols("u v scale omega",positive=True)
    sin_x, cos_x = 2*u/(1+u*u),(1-u*u)/(1+u*u)
    sin_y, cos_y = 2*v/(1+v*v),(1-v*v)/(1+v*v)
    def dx(f):
        return (1+u*u)*f.diff(u)/2
    def dy(f):
        return (1+v*v)*f.diff(v)/2
    k,V,n,h = [sp.Function(name)(u,v) for name in ("k","V","n","h")]
    def dot(f,g):
        return scale*dx(f)*dx(g)+dy(f)*dy(g)
    def lap(f):
        return scale*dx(dx(f))+dy(dy(f))
    def rod(f,m):
        return lap(f)+m*(scale*cos_x/sin_x*dx(f)+cos_y/sin_y*dy(f))
    logW = sp.log(sin_x)+sp.log(sin_y)+k
    logQ = sp.log(sin_y)-sp.log(sin_x)+V
    w = omega*(1-cos_x)/2+sin_x**2*h
    E = sin_y**2*sp.exp(2*V)*(scale*(omega/2+2*cos_x*h+sin_x*dx(h))**2
                              +sin_x**2*dy(h)**2)
    expressions = [
        lap(logW)+dot(logW,logW)-(rod(k,2)+dot(k,k)-scale-1),
        lap(logQ)+dot(logW,logQ)+sp.exp(2*logQ)*dot(w,w)
          -(rod(V,1)+dot(k,V)-scale*cos_x/sin_x*dx(k)+cos_y/sin_y*dy(k)+scale-1+E),
        (dot(logW,logW)-dot(logQ,logQ)+sp.exp(2*logQ)*dot(w,w))/2
          -((dot(k,k)-dot(V,V)+E)/2
             +scale*cos_x/sin_x*(dx(k)+dx(V))+cos_y/sin_y*(dy(k)-dy(V))),
        (lap(w)+dot(logW+2*logQ,w))/sin_x**2
          -(rod(h,3)-2*scale*h+dot(k+2*V,h)
             +scale*(omega/(2*sin_x)+2*cos_x/sin_x*h)*dx(k+2*V))]
    # Expand the residual in independent smooth-field jets before cancellation.
    for residual in expressions:
        atoms = sorted(residual.atoms(sp.Derivative), key=str)
        free = dict(zip(atoms,sp.symbols('d:'+str(len(atoms)))))
        assert sp.factor(residual.xreplace(free)) == 0
    print("PASS four regular rectangle operators in independent arbitrary meridian jets")


def bianchi_symbol():
    w,b = sp.symbols("w b",real=True)
    k = sp.Matrix([[2,1,0,0],[1,3,0,0],[0,0,7,0],[0,0,0,5]])
    covector = sp.Matrix([1,2,3,b])
    transform = sp.eye(4)
    transform[2,3] = -sp.I*w
    sheared = transform*k*transform.T
    raised = k.inv()*covector
    for i in range(4):
        for j in range(i,4):
            h = sp.zeros(4)
            h[i,j]=h[j,i]=1
            trace = (k.inv()*h).trace()
            sym_div = (covector*(h*raised).T + h*raised*covector.T
                       -trace*covector*covector.T)/2
            expected = raised.dot(covector)*h/2
            assert (metric_symbol(k,covector,h)+sym_div-expected).applyfunc(sp.factor)==sp.zeros(4)
            symbol = transform.inv()*metric_symbol(sheared,covector,transform*h*transform.T)*transform.inv().T
            diff = (symbol+sym_div-expected).applyfunc(sp.factor)
            assert diff.subs(b,0) == sp.zeros(4)
    print("PASS full real Bianchi principal symbol and angular factor on every tensor polarization")


def companion_ricci():
    r,z,t,phi = coords = sp.symbols("r z t phi",real=True)
    lam,spin,mass = -sp.Integer(1),sp.Rational(1,2),sp.Rational(5,4)
    xi = 1+lam*spin**2
    sigma = r*r+spin**2*z*z
    radial = (r*r+spin**2)*(1-lam*r*r)-2*mass*r
    angle = (1-z*z)*(1+lam*spin**2*z*z)
    gram = (r*r+spin**2)**2*angle/(1-z*z)-spin**2*(1-z*z)*radial
    X = gram*(1-z*z)/(xi**2*sigma)
    N2 = radial*(1+lam*spin**2*z*z)*sigma/gram
    w = spin*xi*((r*r+spin**2)*(1+lam*spin**2*z*z)-radial)/gram
    k = sp.diag(sigma/radial,sigma/angle,N2,X)
    point = {r:sp.Rational(9,8),z:sp.Rational(2,5),t:0,phi:0}
    raw = ricci_point(k,coords,point)
    g = k.subs(point)
    dw = sp.Matrix([w.diff(c).subs(point) for c in coords])
    grad2 = (dw.T*g.inv()*dw)[0]
    xh,nn = g[3,3],g[2,2]
    pred = 3*lam*g-xh/(2*nn)*dw*dw.T
    pred[2,2] -= xh*grad2/2
    pred[3,3] += xh**2*grad2/(2*nn)
    assert (raw-pred).applyfunc(sp.factor) == sp.zeros(4)
    # Add the angular correction used to invert the vector gauge operator.
    potential = -raw + grad2/(2*nn)*g[:,3]*g[:,3].T
    assert (potential+3*lam*g).is_positive_semidefinite
    print("PASS four-dimensional Kerr-AdS companion Ricci tensor and coercive meridional gauge")


def coordinates_and_rods():
    r,z,phi,a,lam,mass = sp.symbols("r z phi a lambda M",real=True,nonzero=True)
    xi = 1+lam*a**2
    sigma = r*r+a*a*z*z
    delta = (r*r+a*a)*(1-lam*r*r)-2*mass*r
    theta = 1+lam*a*a*z*z
    X = (1-z*z)*((r*r+a*a)**2*theta-a*a*(1-z*z)*delta)/(xi**2*sigma)
    for pole in (-1,1):
        assert sp.factor(X.diff(r).subs(z,pole))==0
        assert sp.factor(X.diff(z).subs(z,pole)+2*pole*(r*r+a*a)/xi)==0
    # The orientation is taken in (r,theta,phi) order, which is reversed in z.
    f = sp.Function("f", positive=True)(r)
    q = sp.diag(1/f,r*r/(1-z*z),r*r*(1-z*z))
    one_form = q[:,2]
    rotation_r = sp.diff(one_form[2],z)-sp.diff(one_form[1],phi)
    signed_curl = -rotation_r*q[0,0]/(2*sp.sqrt(q.det())*sp.sqrt(q[0,0]))
    assert sp.simplify(signed_curl-z)==0
    print("PASS curvature radius and smooth angular coordinate through the Schwarzschild equator")


if __name__ == "__main__":
    compact_equations()
    bianchi_symbol()
    companion_ricci()
    coordinates_and_rods()
