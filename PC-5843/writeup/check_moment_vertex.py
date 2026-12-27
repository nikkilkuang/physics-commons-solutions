"""The regularity of a toric symplectic potential at a collapsed horizon."""

import math
import mpmath as mp
import sympy as sp


def root_and_angular_data():
    c, y = sp.symbols('C y')
    order, degree = 5, 10
    N, L = order**2, degree*(degree+1)
    d = L-c*N
    U = c*(c+2)
    pencil = 3*d*d*(d-2)**2-2*U*N*(5*d*d+2*(2*c-3)*d+2*c*c)+3*U*U*N*N
    coeff, poly = sp.Poly(pencil,c).primitive()
    expected=1278*c**4-24234*c**3+166705*c**2-493075*c+529254
    assert coeff==800 and poly.as_expr()==expected
    assert poly.set_modulus(13).degree()==4 and poly.set_modulus(13).is_irreducible
    assert poly.count_roots(6,7)==1 and poly.eval(6)*poly.eval(7)<0
    Y = sp.legendre(degree,y)
    assert sp.expand(sp.diff((1-y*y)*Y.diff(y),y)+L*Y)==0
    finite_difference = sum((-1)**(7-i)*math.comb(7,i)*Y.subs(y,sp.Rational(i,8))
                            for i in range(8))
    assert finite_difference==sp.Rational(2974997025,2147483648)
    # Any possible homogeneous Taylor polynomial of degree six has identically zero test.
    for j in range(7):
        assert sum((-1)**(7-i)*math.comb(7,i)*sp.Rational(i,8)**j for i in range(8))==0
    print('The (5,10) pencil has primitive quartic factor',expected,'with one root in (6,7) and irreducible reduction modulo 13.')
    print('Seventh angular difference of P10 on the eight test rays:',finite_difference)
    return Y,finite_difference


def smooth_moment_map():
    r,y,c,A,Ar,Ay=sp.symbols('r y C A Ar Ay',nonzero=True)
    # Contract the gradient of K=r/C+rA(r,y) with the primitive log-coordinate fields.
    Kr=1/c+A+r*Ar
    Ky=r*Ay
    moments=[]
    for sign in (-1,1):
        dr=c*(r+sign*y)
        dy=(r+sign*y)*((c-1)*y/r+sign)
        unit=1+c*(A+r*Ar)+((c-1)*y+sign*r)*Ay
        mu=dr*Kr+dy*Ky
        assert sp.factor(mu-(r+sign*y)*unit)==0
        moments.append(mu)
    assert sp.factor(sum(moments)/(2*r)-(1+c*(A+r*Ar+y*Ay)))==0


def legendre_check(Y, finite_difference):
    # Solve the exact Legendre transform for a potential truncated after its
    # first nonradial term. Higher field-equation terms play no role in this test.
    mp.mp.dps=85
    r=mp.mpf
    C=mp.findroot(lambda c:1278*c**4-24234*c**3+166705*c**2-493075*c+529254,
                  (r('6.5'),r('7.1')))
    y=next(iter(Y.free_symbols))
    harmonic=sp.lambdify(y,Y,'mpmath')
    derivative=sp.lambdify(y,Y.diff(y),'mpmath')

    def transform_difference(R, eta0):
        mu1=R*(1-eta0)
        mu2=R*(1+eta0)
        def moments(x,eta):
            common=6*C*harmonic(eta)
            angular=(1-eta*eta)*derivative(eta)
            return (x*(1-eta)+x**6*(common*(1-eta)-angular)-mu1,
                    x*(1+eta)+x**6*(common*(1+eta)+angular)-mu2)
        x,eta=mp.findroot(moments,(R,eta0))
        # Difference of mu.u-K at fixed physical primitive moments.
        du1=mp.log(x/R)/(2*C)+mp.log((1-eta)/(1-eta0))/2
        du2=mp.log(x/R)/(2*C)+mp.log((1+eta)/(1+eta0))/2
        return mu1*du1+mu2*du2-(x-R)/C-x**6*harmonic(eta)

    expected=-r(int(finite_difference.p))/int(finite_difference.q)
    errors=[]
    for R in [r('0.01'),r('0.001')]:
        diff=sum((-1)**(7-i)*math.comb(7,i)*transform_difference(R,r(i)/8)
                 for i in range(8))/R**6
        errors.append(abs(diff-expected))
    assert errors[0]<r('2e-5') and errors[1]<r('3e-10') and errors[1]<r('2e-5')*errors[0]
    print('Independent implicit moment inversion for the truncated input; scaled seventh-difference errors:',*[mp.nstr(e,5) for e in errors])


if __name__=='__main__':
    smooth_moment_map()
    polynomial,delta=root_and_angular_data()
    legendre_check(polynomial,delta)
