"""Checks for the component boundary and closed (1,1) form arguments."""

from itertools import combinations

import mpmath as mp
import sympy as sp


def stationary_norm():
    f, sr = sp.symbols("f s_r", real=True)
    B = sp.Matrix([1, 2, -1])
    gamma = sp.Matrix([[4, 1, 0], [1, 3, 1], [0, 1, 2]])
    angular = sp.Matrix(sp.symbols("a:3", real=True))
    metric = sp.zeros(5)
    metric[0, 0] = -f**2
    metric[0, 1] = metric[1, 0] = 1
    metric[2:, 0] = B
    metric[0, 2:] = B.T
    metric[2:, 2:] = gamma
    covector = sp.Matrix([0, sr, *angular])
    norm = (covector.T * metric.inv() * covector)[0]
    horizontal = angular - sr*B
    assert sp.expand(norm - f**2*sr**2 - (horizontal.T*gamma.inv()*horizontal)[0]) == 0

    x, eta = sp.symbols("x eta", positive=True)
    a, b = sp.symbols("a b", positive=True)
    G = (1-eta**2)*(a+b+(a-b)*eta)/2
    Q = 1-(a+b+3*(a-b)*eta)/2
    S = 1+4*x
    s = 12*x/(12*x+Q)
    log_norm = (x*S*s.diff(x)**2+G*s.diff(eta)**2/x)/s
    target = 12*(S*Q**2+G*Q.diff(eta)**2)/(12*x+Q)**3
    assert sp.factor(log_norm-target) == 0
    # Use numerical derivatives of log s at a near-horizon point and an axis.
    mp.mp.dps = 60
    am, bm = mp.mpf(5)/17, mp.mpf(8)/17
    for xm, ym in [(mp.mpf(10)**-9, mp.mpf(2)/7), (mp.mpf(3)/5, mp.mpf(1))]:
        def q(y):
            return 1-(am+bm+3*(am-bm)*y)/2

        def lapse(radius, y):
            return 12*radius/(12*radius+q(y))

        gm = (1-ym**2)*(am+bm+(am-bm)*ym)/2
        dr = mp.diff(lambda radius: mp.log(lapse(radius, ym)), xm)
        dy = mp.diff(lambda y: mp.log(lapse(xm, y)), ym)
        measured = lapse(xm, ym)*(xm*(1+4*xm)*dr**2+gm*dy**2/xm)
        expected = 12*((1+4*xm)*q(ym)**2+gm*(3*(am-bm)/2)**2)/(12*xm+q(ym))**3
        assert abs(measured-expected) < mp.mpf(10)**-48
    print("The full stationary inverse metric gives (169), also at f=0. "
          "The model bound (170) agrees symbolically and at two numerical sites.")


def contact_flux():
    x, y = sp.symbols("x y", real=True)
    S = 1+4*x
    G = (1-y**2)*(11-2*y)/20
    potential = x*(1+2*y)/(1+x)**2
    A = S*x*potential.diff(x)
    B = G*potential.diff(y)
    e, d = x*A.diff(x), A+B.diff(y)
    ell, w = -A.diff(y), x*B.diff(x)
    density = A*d-B*A.diff(y)
    determinant = e*d-G*ell**2/S
    assert sp.factor(w+G*ell/S) == 0

    def avg(expr):
        return sp.factor(sp.integrate(sp.expand(expr), (y,-1,1))/2)

    H = avg(density)
    assert sp.factor(x*H.diff(x)-2*avg(determinant)) == 0
    assert sp.factor(x*avg(d).diff(x)-avg(e)) == 0
    assert sp.limit(H,x,0) == 0 and sp.limit(H,x,sp.oo) == sp.Rational(112,3)
    assert {sp.sign(determinant.subs({x:sp.Rational(1,4),y:z})) for z in (-1,0,1)} == {-1,1}

    # A separate integration uses the potential and numerical differentiation.
    mp.mp.dps = 55
    def primitive(radius, y):
        p = lambda r, u: r*(1+2*u)/(1+r)**2
        ang = (1-y*y)*(11-2*y)/20
        return ((1+4*radius)*radius*mp.diff(lambda r: p(r,y),radius),
                ang*mp.diff(lambda u: p(radius,u),y))

    def helicity(r):
        def integrand(u):
            a,b = primitive(r,u)
            au,bu = [mp.diff(lambda v: primitive(r,v)[i],u) for i in range(2)]
            return (a*(a+bu)-b*au)/2
        return mp.quad(integrand,[-1,1])

    def wedge(r):
        def integrand(u):
            a,b = primitive(r,u)
            ar,br = [mp.diff(lambda v: primitive(v,u)[i],r) for i in range(2)]
            au,bu = [mp.diff(lambda v: primitive(r,v)[i],u) for i in range(2)]
            return r*(ar*(a+bu)-br*au)
        return mp.quad(integrand,[-1,1])

    radial = mp.mpf(4)/7
    assert abs(radial*mp.diff(helicity,radial)-wedge(radial)) < mp.mpf('1e-45')
    # Nonconstant basic rank-one forms at the inner end, including a sign cut.
    for profile,segment in [(y+sp.Rational(1,3),(-1,1)),
                            (y+sp.Rational(1,3),(-sp.Rational(1,3),1))]:
        mean = sp.integrate(profile,(y,*segment))/2
        # A smooth-at-both-axes primitive has mean*sigma plus a horizontal
        # primitive whose derivative is (profile - mean)*d sigma.
        assert sp.integrate(profile*mean,(y,*segment))/2 == mean**2
        assert sp.integrate(profile**2,(y,*segment))/2 > mean**2
    print("The slice helicity and contact moment acquire precisely the two "
          "radial fluxes in (171). Independent quadrature passes. A signed "
          "determinant control takes both signs and reaches helicity 112/3.")


def species_projection():
    c1,c2,k1,k2,v,h,norm,x = sp.symbols("c1 c2 k1 k2 v h M x")
    c = sp.Matrix([c1,c2,-c1-c2])
    k = sp.Matrix([k1,k2,-k1-k2])
    one = sp.ones(3,1)
    d = one.cross(c)
    c_sq = c.multiply_elementwise(c)
    kc = k.multiply_elementwise(c)
    individual = sp.Matrix([c[i]*v*(k[i]/x+c[i]*h)-c[i]**2*norm for i in range(3)])
    coefficient = d.dot(c_sq)
    assert sp.expand(d.dot(individual)-coefficient*(v*h-norm)-d.dot(kc)*v/x) == 0
    vandermonde = sp.prod(c[j]-c[i] for i,j in combinations(range(3),2))
    assert sp.expand(coefficient-vandermonde) == 0
    assert sp.expand(d.dot(individual).subs(c2,c1) - (d.dot(k)*c1*v/x).subs(c2,c1)) == 0
    print("The nonlinear projection (172) is exact. Its determinant "
          "coefficient is the Vandermonde of the three direction components; "
          "the two-equal case reduces to the vertical component.")


def soliton_energy():
    x,y = sp.symbols("x y",positive=True)
    a0,a1,a2 = sp.symbols("a_0 a_1 a_2",positive=True)
    P = y**3+a2*y**2+a1*y+a0
    F = 4*a0*(1-x**2)
    G = 4*y*(y**2+(a0+a2)*y+a1)
    scalar_R = -sp.factor((F.diff(x,2)+G.diff(y,2))/(y-x))
    s = -24/scalar_R
    assert sp.factor(s-(y-x)/(y+a2/3)) == 0
    f = (y-x)/P**sp.Rational(1,3)
    def base_norm(phi):
        return (G*phi.diff(y)**2+F*phi.diff(x)**2)/(y-x)
    norm_f = sp.cancel(f*base_norm(f))
    assert sp.factor(norm_f.subs(y,x)) == 4
    volume = y-x
    # Work from the source's positive base metric on the side y>x.
    energy = sp.factor(volume*base_norm(s)/(4*s))
    leading = sp.factor(sp.cancel((y-x)*energy).subs(y,x))
    assert sp.factor(leading-P.subs(y,x)/(x+a2/3)) == 0
    rate = sp.factor(sp.cancel(base_norm(scalar_R)/(-scalar_R)**5).subs(y,x))
    assert sp.factor(rate-4*P.subs(y,x)/(24*x+8*a2)**3) == 0
    # Direct quadrature of the energy in a moving log-radial interval.
    # These are local sample parameters, given by P(y)=(y+1)(y+2)(y+4).
    mp.mp.dps = 65
    x0 = mp.mpf(1)/3
    def integrand(logsep):
        sep = mp.exp(logsep)
        Y = x0+sep
        fpoly = 32*(1-x0*x0)
        gpoly = 4*Y*(Y*Y+15*Y+14)
        def log_lapse_base(X,Y):
            return mp.sqrt((Y-X)/(Y+mp.mpf(7)/3))
        dy = mp.diff(lambda Yv: log_lapse_base(x0,Yv),Y)
        dx = mp.diff(lambda Xv: log_lapse_base(Xv,Y),x0)
        return sep*(gpoly*dy*dy+fpoly*dx*dx)
    measured = mp.quad(integrand,[-34,-30])/4
    target = (x0+1)*(x0+2)*(x0+4)/(x0+mp.mpf(7)/3)
    assert abs(measured-target) < mp.mpf('1e-12')
    print("At the gauged soliton sheet the physical lapse-gradient limit "
          "is exactly 4, and both the quintic curvature growth and critical "
          "logarithmic energy agree with (170b) and independent quadrature.")


if __name__ == "__main__":
    stationary_norm()
    contact_flux()
    species_projection()
    soliton_energy()
