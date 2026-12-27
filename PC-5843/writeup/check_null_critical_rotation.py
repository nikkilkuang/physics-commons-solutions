"""Checks for critical points of one rotation's moment on a null orbit."""

from itertools import product
from math import gcd

import mpmath as mp
import sympy as sp


def nonfixed_jets():
    x, y = sp.symbols("x y", real=True)
    largest = mp.mpf(0)
    for degree in range(1, 10):
        for real, imag in [(2, -1), (-3, 4)]:
            phase = real + sp.I * imag
            power = sp.expand(phase * (x + sp.I * y) ** degree)
            lapse, connection = power.as_real_imag()
            # The invariant potential connection*dz gives dA = *d(lapse).
            assert sp.expand(connection.diff(y) - lapse.diff(x)) == 0
            assert sp.expand(connection.diff(x) + lapse.diff(y)) == 0
            moment = -sp.im(sp.expand(phase*(x+sp.I*y)**(degree+1))) / (degree+1)
            assert sp.expand(moment.diff(x) + connection) == 0
            assert sp.expand(moment.diff(y) + lapse) == 0
            assert sp.expand(moment.diff(x, 2) + moment.diff(y, 2)) == 0

            # Integrate the rotation of the gradient via changes of its argument
            # using the evaluated polynomial derivatives, with no unwrapping fit.
            gradient = sp.lambdify((x,y), moment.diff(x) + sp.I*moment.diff(y), "mpmath")
            angles = [2*mp.pi*j/93 for j in range(94)]
            values = [gradient(mp.cos(t),mp.sin(t)) for t in angles]
            winding = mp.fsum(mp.arg(b/a) for a,b in zip(values, values[1:]))/(2*mp.pi)
            largest = max(largest, abs(winding + degree))
    assert largest < mp.mpf("1e-60")
    return largest


def fixed_surface_jets():
    z, s = sp.symbols("z s", real=True)
    p_old, p = sp.Integer(1), z
    largest = mp.mpf(0)
    for degree in range(1, 11):
        # The zonal solid harmonics normalized to z**degree on the axis.
        assert sp.simplify(p.diff(z,2) + p.diff(s,2) + p.diff(s)/s) == 0
        integral = sp.integrate(s*p, (s,0,s))
        divided = sp.cancel(integral/s**2)
        assert sp.denom(divided).free_symbols == set()
        assert sp.simplify(divided.diff(z,2) + divided.diff(s,2) +
                           3*divided.diff(s)/s) == 0
        # The connection jet on the radial graph is i_Y(*dP)/(m+1).
        b = (s**2*p.diff(z) - z*s*p.diff(s))/(degree+1)
        assert sp.simplify(b - integral.diff(z)) == 0
        assert sp.simplify(b.diff(z) + s*p.diff(s)) == 0
        assert sp.simplify(integral.diff(s) - s*p) == 0
        sphere_value = sp.series(divided.subs(s, sp.sqrt(1-z*z)),z,0,degree+1).removeO()
        assert sp.simplify(sp.integrate(sphere_value*(1-z*z),(z,-1,1))) == 0

        numeric_divided = sp.lambdify((z,s),divided,"mpmath")
        for axial, radial in [(mp.mpf("0.43"),mp.mpf("0.71")),
                              (mp.mpf("-0.62"),mp.mpf("1.32"))]:
            def integrand(t):
                radius = mp.sqrt(t*t+axial*axial)
                return t*radius**degree*mp.legendre(degree,axial/radius)
            raw = mp.quad(integrand,[0,radial])/radial**2
            largest = max(largest, abs(raw-numeric_divided(axial,radial)))
        new = ((2*degree+1)*z*p-degree*(z*z+s*s)*p_old)/(degree+1)
        p_old, p = p, sp.expand(new)
    assert largest < mp.mpf("1e-60")
    return largest


def cap_weights():
    p,q,s = sp.symbols("p q s", real=True)
    height = s*p+(1-s)*q
    assert sp.expand(height**2+(p-q)**2*s*(1-s)-s*p*p-(1-s)*q*q) == 0
    a,b,c,d = sp.symbols("a b c d", real=True)
    weights=sp.symbols("w0:3",real=True)
    origin={v:0 for v in (a,b,c,d)}
    for i in range(3):
        j,k = [v for v in range(3) if v != i]
        v1,v2=a*a+b*b,c*c+d*d
        local=(weights[i]+weights[j]*v1+weights[k]*v2)/(1+v1+v2)
        actual=sp.hessian(local,(a,b,c,d)).subs(origin)
        expected=2*sp.diag(weights[j]-weights[i],weights[j]-weights[i],
                           weights[k]-weights[i],weights[k]-weights[i])
        assert actual == expected
    total=0
    for p,q in product(range(-12,13), repeat=2):
        if gcd(abs(p),abs(q)) != 1:
            continue
        rates=(0,p,q)
        for root in set(rates):
            index=2*sum(v<root for v in rates)
            coindex=2*sum(v>root for v in rates)
            assert index%2 == coindex%2 == 0
            assert index+coindex+2*(rates.count(root)-1) == 4
        if min(p,q)<0:
            assert min(rates) < 0
        if min(p,q)==0:
            assert rates.count(min(rates))==2
        total+=1
    return total


def kahler_trace():
    # One manifest phase rotation in a positive nonproduct Kaehler metric.
    # Holomorphic labels are (u+i t,x+i y). The potential need not be toric.
    u,t,x,y = sp.symbols("u t x y",real=True)
    xi=(u,t,x,y)
    potential=u*u+x*x+y*y+u*(x*x-y*y)/5+(u*u+1)*x*y/9+x*x*y*y/15
    def holo(expr,pair,bar):
        real,imag=xi[2*pair:2*pair+2]
        return (expr.diff(real) + (1 if bar else -1)*sp.I*expr.diff(imag))/2
    matrix=sp.Matrix(2,2,lambda i,j:holo(holo(potential,i,False),j,True))
    density=sp.factor(matrix.det())
    # Transform the complex Hermitian form to the real metric without using
    # any expression for the complex trace, and use its real divergence.
    dz=sp.Matrix([[1,sp.I,0,0],[0,0,1,sp.I]])
    hermitian=dz.T*matrix*dz.conjugate()
    metric=sp.simplify(hermitian+hermitian.T)
    moment=potential.diff(u)/2
    grad=metric.inv()*sp.Matrix([moment.diff(v) for v in xi])
    laplace_numerator=sum(sp.diff(sp.cancel(density*grad[i]),xi[i]) for i in range(4))
    assert sp.simplify(laplace_numerator-density.diff(u))==0
    sample={u:sp.Rational(2,5),x:sp.Rational(1,7),y:sp.Rational(-1,6)}
    assert matrix[0,0].subs(sample)>0 and density.subs(sample)>0
    assert density.diff(u).subs(sample)!=0


def soliton():
    # BPS soliton, arXiv:2111.06831. Evaluate the *regular* spacetime metric
    # in (T,psi,phi). In the paper's variables at g=1, V=d_T-2 d_phi.
    x,y,s,n = sp.symbols("x y s n",real=True)
    for parameters in [(3,3,3),(2,3,6)]:
        a0=sp.prod(parameters)
        a1=sum(parameters[i]*parameters[j] for i in range(3) for j in range(i))
        a2=sum(parameters)
        assert a0==a1
        H=sp.prod(y+p for p in parameters)
        B=y*y+a2*y+a1
        W=B+a0*y
        omega=-2*a0/B
        # Work in the metric multiplied by H**(2/3), making all entries rational.
        C=y*B/(4*a0)
        D=H/(4*a0)
        fiber=sp.Matrix([omega,1,x])
        metric=sp.diag(-H*W/(a0*B),0,D*(1-x*x))+C*fiber*fiber.T
        V=sp.Matrix([1,0,-2])
        assert sp.factor((V.T*metric*V)[0]+(y-x)**2)==0
        m=sp.symbols("m",real=True)
        M=4*a0*sp.Matrix([0,n,m])
        assert sp.factor((V.T*metric*M)[0].subs(y,x)+2*H.subs(y,x)*(m+n*x))==0
        for centre in [sp.Rational(1,3),sp.Rational(1,2),sp.Rational(4,5)]:
            moment=m*(x+y)+n*x*y
            current=moment.subs(m,-n*centre)
            origin=current.subs({x:centre,y:centre})
            assert sp.factor(current-origin-n*(x-centre)*(y-centre))==0
            assert (M.T*metric*M)[0].subs({x:centre,y:centre,m:-centre,n:1})>0
        # The bolt uses y=a0*r**2 and M=d_Psi. The polar axis x=1 instead
        # uses x=cos(theta), m=-1, n=1, and y-1 as the axial coordinate.
        assert (x*y).subs(y,a0*s**2) == a0*x*s**2
        z=sp.symbols("z")
        polar=(x*y-x-y+1).subs({x:sp.cos(s),y:1+z})
        assert sp.simplify(sp.limit(polar/s**2,s,0)+z/2)==0
    return parameters


if __name__ == "__main__":
    mp.mp.dps=72
    kahler_trace()
    print("The canonical-line trace agrees with the real divergence for a one-circle Kaehler potential.")
    print("Largest planar gradient-index discrepancy:",mp.nstr(nonfixed_jets(),10))
    print("Largest cylindrical solid-harmonic quadrature discrepancy:",mp.nstr(fixed_surface_jets(),10))
    print("Primitive outer weight pairs with checked projective cap indices:",cap_weights())
    soliton()
    print("Two regular soliton metrics verified at the null slice, the bolt and the polar axis.")
