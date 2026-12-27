"""Separate the complete charged, fixed-complex-structure curvature variation."""
from math import comb

import mpmath as mp
import sympy as sp

from check_linearized_geometry import moment_gauge
from check_homogeneous_sizes import grav_polynomial


def operator_factorization():
    """Finite Laurent-polynomial comparison before any frequency substitution."""
    # r=1/S, b=(m/C)^2, l=L/C, u=1-1/C. Strip off all powers of x and C.
    r,n,u,l,b=sp.symbols("r n u l b")
    ex=sp.expand
    def E(weight,v):
        return ex(weight*v-r*(1-r)*sp.diff(v,r))
    def V(weight,v,charge=b):
        return ex(E(weight,E(weight,v)/r)-charge*r*v)
    def H(weight,v,ell=l):
        return ex(E(weight,v)/r-ell*v)
    def lap(weight,v):
        return ex(V(weight,v)+H(weight,v))

    a=-3*(1/r-1)/2
    ah=a-u
    R=2*(a+ah)
    W=-6*(1/r-1)**2-3*u*(1/r-1)
    rv,rh=V(-1,R,0), H(-1,R,0)
    wv,wh=V(-2,W,0), H(-2,W,0)

    s=1+n
    v,h=V(s,sp.Integer(1)), H(s,sp.Integer(1))
    tr=ex(v+h)
    da=ex(-V(s-1,tr)/2-a*v)
    db=ex(-H(s-1,tr)/2-ah*h)
    dr=ex(2*(da+db))
    dw=ex((lap(s-2,dr)-rv*v-rh*h)/2-sp.Rational(8,3)*(ah*da+a*db))
    gradient=ex((E(-1,R)*E(s-2,dr)-E(-1,R)**2*v/2)/r)
    eq=ex(-2*(lap(s-3,dw)-wv*v-wh*h+a*V(s-2,dr)+ah*H(s-2,dr)
             +rv*(da-a*v)+rh*(db-ah*h)+gradient))
    cone=sp.Poly(eq.subs(r,1),n)
    assert cone.degree()==8 and cone.LC()==1
    assert all(i%2==0 for (i,),v in cone.terms())

    basis=sp.Integer(1)
    synthesized=sp.Integer(0)
    for i in range(5):
        synthesized+=cone.nth(2*i)*basis
        if i<4:
            basis=ex(E(n,E(n,basis)/r)+b*(1-r)*basis)
    assert ex(synthesized-eq)==0

    G,T=sp.symbols("g T")
    highest=sp.factor(sum(cone.nth(2*i)*T**i for i in range(5)).subs({l:G,b:G**2}))
    q2=sp.cancel(highest/((T-G**2)*(T-(G-1)**2)))
    assert sp.factor(q2.subs(T,(G-1)**2)+12*G*(u-2*G-1))==0
    assert sp.factor(q2.subs(T,(G+1)**2)+4*u*G/3)==0
    print("The full charged curvature equation and the quartic in one second-order operator agree as Laurent polynomials in five independent variables.")
    # The neutral traceless STU Maxwell equation in the *unshifted* magnetic potential.
    def neutral_lap(weight,f):
        return ex(V(weight,f,0)+H(weight,f))
    def radial(f):
        return V(n,f,0)
    first=neutral_lap(n,sp.Integer(1))+(1/r-1)
    matter=neutral_lap(n-1,first)+2*u*radial(sp.Integer(1))/3
    expected=radial(radial(sp.Integer(1))-2*l)+l*l-(1-2*u/3)*radial(sp.Integer(1))
    assert ex(matter-expected)==0
    print("The separate STU magnetic equation has the same second-order radial eigenfunctions after removing the metric factor x.")


def horizon_and_log():
    c,n,y=sp.symbols("C n y",positive=True)
    p=sp.Function('p')
    # Convert the shifted second-order equation into the Gauss equation.
    E=lambda w:y*sp.diff(w,y)
    w=y**n*p(y)
    lhs=E((1+y)*E(w))-n**2*w
    rhs=y**(n+1)*(y*(1+y)*sp.diff(p(y),y,2)+(2*n+1+(2*n+2)*y)*sp.diff(p(y),y)+n*(n+1)*p(y))
    assert sp.simplify(lhs-rhs)==0
    ell=sp.symbols('L',positive=True)
    result=grav_polynomial(c,n*n,c*(n-1)*(n-2))
    assert sp.factor(result-12*c*c*(c-1)*(n-1)**2*
                     (c*(13*n*n-16*n+4)-(n-2)**2))==0
    d=sp.symbols("D",positive=True)
    r1=c*(n*n-1)/(2*d)
    r2=r1*c*(n*n-4)/(6*d)
    assert sp.factor(c*ell/2+d*(2*c+ell)*r1+3*d*d*r2-
                     c*n*n*(2*ell+c*(n*n-1))/4)==0

    z=sp.symbols("z")
    for j in (1,2,5,9):
        M=sp.binomial(2*j,j)*j
        # Coefficient of the logarithm by division of Euler's rational integral.
        direct=sp.expand((z-1)**j*(1+y-z)**(j-1)).coeff(z,j-1)
        logpart=sp.expand(M*y**(1-j)*direct)
        assert logpart.coeff(y,0)==-j*M
        for k in range(j):
            assert sp.expand((k+1)*(k+2)*logpart.coeff(y,-1-k)
                             -(j*j-(k+1)**2)*logpart.coeff(y,-k))==0

    x=sp.symbols("x",positive=True)
    c,d,ell=map(sp.Integer,(6,4,6))
    f=3*x-sp.Rational(9,2)*sp.log(1+d*x/c)
    assert moment_gauge(c,d,ell,f,x)==0
    U=x*(c+d*x)
    v=lambda f:sp.diff(U*f.diff(x),x)
    h=lambda f:(U*f.diff(x)-ell*f)/x
    eigen=sp.factor(-v(v(f)+h(f))/2+3*d*v(f)/2)
    assert sp.simplify(eigen+108-54/x+81*sp.log(1+d*x/c)/x**2)==0
    assert sp.limit(eigen,x,0)==-90
    print("The cone log polynomial, nonzero highest coefficient and exact leading Ricci log pass. In the independent moment gauge the C=6 radial residual is identically zero.")


def numerical_radials():
    mp.mp.dps=55
    c=mp.findroot(lambda C: C**3-10*C*C+22*C-6,7)
    for n,j,size in [(1,2,mp.mpf(6)),(2,2,c),(5,10,mp.findroot(lambda a:grav_polynomial(a,25,110),7))]:
        def analytic(y):
            return y**(n+1)*mp.hyp2f1(n,n+1,2*n+1,-y)
        M=n*comb(2*n,n)
        for y in [mp.mpf('0.16'),mp.mpf('1.7'),mp.mpf(12)]:
            via_integral=y**(n+1)*M*mp.quad(lambda t:t**n*(1-t)**(n-1)/(1+t*y)**n,[0,1])
            assert abs(analytic(y)-via_integral)<mp.mpf('1e-46')
        assert abs(grav_polynomial(size,n*n,j*(j+1)))<mp.mpf('1e-38')
    # A separated charged solution in the ground-state sector must be a
    # pluriharmonic potential. Check its finite-radius differential equation.
    for g in (mp.mpf('1.25'),mp.mpf('2.7')):
        for y in (mp.mpf('.25'),mp.mpf('1.2')):
            v=lambda t:mp.exp((g-1)*t)/(1+mp.exp(t))**g
            t=mp.log(y)
            lhs=mp.diff(lambda t:(1+mp.exp(t))*mp.diff(v,t),t)+g*g*y/(1+y)*v(t)
            assert abs(lhs-(g-1)**2*v(t))<mp.mpf('1e-49')
    print("Euler integral and independent Gauss evaluations agree at three physical metric resonances; both charged lowest modes pass their second-order equations.")


if __name__=='__main__':
    operator_factorization()
    horizon_and_log()
    numerical_radials()
