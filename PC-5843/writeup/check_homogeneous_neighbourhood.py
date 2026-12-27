"""Checks on the moving inner complex marking and the two-end metric estimate."""
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp

from check_charged_modes import cone_polynomial
from check_homogeneous_sizes import grav_polynomial
from check_linearized_base import C, D, L, s, curvature_linearization


def cone_frequency():
    t, w, j, d = sp.symbols("t w j d", real=True)
    poly = grav_polynomial(C, (d+sp.I*t*w)**2, t*j*(t*j+1))
    assert sp.factor(sp.Poly(poly,t).nth(8)-3*(j*j+C*w*w)**4) == 0
    assert grav_polynomial(6, 1, 6) == 0
    assert grav_polynomial(6, Fraction(1, 16), 6) != 0
    # The displayed numerical ratios are a sampling control on the cone
    # estimate, evaluated with the unshifted complex-plane formula.
    original = sp.lambdify((s,L),cone_polynomial(s,6,0,L),"numpy")
    lowest = np.inf
    for j0 in range(37):
        ell = j0*(j0+1)
        freq = np.linspace(0,25,201)
        n = 0.25+1j*freq
        value = 3*original(1+n,ell)
        assert np.allclose(value,grav_polynomial(6,n*n,ell),rtol=4e-13,atol=1e-9)
        lowest = min(lowest,float(np.min(abs(value)/(1+ell+freq**2)**4)))
    assert lowest > 1e-5
    print(f"Shifted cone sample minimum at C=6, Re(n)=1/4: {lowest:.9g}; the unshifted first-order quadrupole is exactly singular.")


def marking():
    n, rho, delta, c, slope = sp.symbols("n rho delta c slope", positive=True)
    potential = -sp.log(1-rho**c)/slope
    x = sp.factor(rho*potential.diff(rho))
    U = x*(c+slope*x)
    pulled = -sp.log(1-rho**c*(1+delta*n)**c)/slope
    assert sp.factor(pulled.diff(delta).subs(delta,0)-x*n) == 0
    assert sp.factor(pulled.diff(delta,2).subs(delta,0)-(U-x)*n*n) == 0
    # The unremoved finite marking has a degree-two term of order x at the
    # tip even for a pure infinitesimal dipole in its Hermitian matrix.
    y=sp.symbols("y")
    assert sp.integrate(y*y*sp.legendre(2,y),(y,-1,1)) == sp.Rational(4,15)
    # Independent full Ricci computation from a nonunitary linear pullback.
    mp.mp.dps=45
    def test(c0,d0):
        p,q=mp.mpf("1.11"),mp.mpf("0.84")
        a,b=mp.mpf("0.14"),mp.mpf("0.31")
        def phi(a,b):
            return -mp.log1p(-(p*a+q*b)**c0)/d0
        def entries(a,b):
            return (mp.diff(phi,(a,b),(1,0))+a*mp.diff(phi,(a,b),(2,0)),
                    mp.diff(phi,(a,b),(0,1))+b*mp.diff(phi,(a,b),(0,2)),
                    mp.sqrt(a*b)*mp.diff(phi,(a,b),(1,1)))
        def logdet(a,b):
            h,k,m=entries(a,b)
            return mp.log(h*k-m*m)
        h,k,m=entries(a,b)
        rv=mp.diff(logdet,(a,b),(1,0))+a*mp.diff(logdet,(a,b),(2,0))
        rh=mp.diff(logdet,(a,b),(0,1))+b*mp.diff(logdet,(a,b),(0,2))
        rm=mp.sqrt(a*b)*mp.diff(logdet,(a,b),(1,1))
        measured=-(k*rv+h*rh-2*m*rm)/(h*k-m*m)
        T=(p*a+q*b)**c0
        x0=c0*T/(d0*(1-T))
        assert abs(measured-(-6*d0+2*(1-c0)/x0)) < mp.mpf("1e-37")
    test(mp.mpf(6),mp.mpf(4))
    test(mp.sqrt(7),mp.mpf(4))
    print("The finite Hermitian change has an order-x quadrupole at second amplitude order; two full Hermitian determinant tests recover the pulled-back model curvature.")


def end_identities():
    x=sp.symbols("x", positive=True)
    a,b=sp.symbols("a b", positive=True)
    # Directly integrate the *mixed* boundary pairing for two bounded
    # functions with different leading boundary values. They have a scale or
    # dipole coefficient at the tip, which the cutoffs must allow.
    p=x*(2+3*x)/(1+x)**2
    v=x*(1+2*x+x*x/3)/(1+x)**3
    size,slope=sp.Integer(6),sp.Integer(4)
    u=lambda f: sp.factor(x*(size+slope*x)**2*f.diff(x,2))
    p_u,v_u=u(p),u(v)
    bstar=4*(size+2)*x/(3*(size+slope*x))
    wstar=4*size*(size+2)/(3*x*(size+slope*x)**2)
    radial=(x**3*p_u.diff(x,2)*v_u.diff(x,2)+bstar*p_u.diff(x)*v_u.diff(x)+
            wstar*p_u*v_u)
    def integ(expr):
        primitive=sp.integrals.rationaltools.ratint(sp.factor(expr),x)
        return sp.simplify(sp.limit(primitive,x,sp.oo)-sp.limit(primitive,x,0))
    powers=curvature_linearization()
    E=lambda f:sp.factor(x*f.diff(x))
    derivatives=[p]
    for _ in range(8): derivatives.append(E(derivatives[-1]))
    for angular in (0,2):
        value=0
        for k,poly in enumerate(powers):
            terms=sp.Poly(poly.subs({C:size,L:angular}),s).terms()
            value+=slope**k*x**(k-3)*sum(coeff*derivatives[deg[0]] for deg,coeff in terms)
        rhs=radial
        if angular:
            # Extract the independently centered-row coefficients. The
            # third row uses derivatives of orders two and three.
            t=sp.symbols("t")
            for k in range(3):
                difference=(powers[k].subs(L,angular)-powers[k].subs(L,0)).subs(C,size)
                centered=sp.Poly(difference.subs(s,t+1-sp.Rational(k,2)),t)
                z1,z2=x**(sp.Rational(k,2)-1)*p,x**(sp.Rational(k,2)-1)*v
                for i in range(4):
                    rhs+=slope**k*(-1)**i*centered.nth(2*i)*z1*z2/x
                    z1,z2=E(z1),E(z2)
            rhs+=slope**3*angular*(8*E(E(p))*E(E(v))+4*E(E(E(p)))*E(E(E(v))))
        assert integ(v*value-rhs) == 0
    # In the monopole the two Hardy integrations can be checked separately
    # on finite test functions by integrating each exact derivative identity.
    t=sp.symbols("t",real=True)
    g=sp.Function("g")(t)
    assert sp.simplify(sp.exp(t)*(g.diff(t)-g)**2-
                       ((sp.exp(t/2)*g).diff(t))**2-sp.Rational(9,4)*sp.exp(t)*g*g
                       +sp.Rational(3,2)*(sp.exp(t)*g*g).diff(t)) == 0
    assert sp.simplify((sp.exp(-t)*g*g).diff(t)-
                       sp.exp(-t)*(2*g*g.diff(t)-g*g)) == 0
    print("Independent radial and dipole mixed pairings have zero endpoint flux for two different finite boundary values; both radial Hardy identities are exact.")


def long_tip_cutoff():
    # Exact cone energy (77)-(78) for p=x*chi(t/R) supported on -2R<t<-R.
    z,inv=sp.symbols("z inv",real=True)
    chi=z**5*(1-z)**5
    d=lambda f: inv*f.diff(z)
    size,ell=sp.Integer(6),sp.Integer(2)
    u=size**2*(d(chi)+d(d(chi)))
    density=(d(d(u))-d(u))**2 + 4*(size+2)/(3*size)*(d(u)**2+u**2)
    coeff=[0,2*size*ell*(4*size**2+5*size*ell+2*size+6*ell**2-8*ell)/3,
           2*size**2*ell*(10*size+9*ell+2)/3,4*size**3*ell]
    term=chi
    for h in coeff:
        density+=h*term**2
        term=d(term)
    energy=sp.Poly(sp.integrate(sp.Poly(density,z).as_expr(),(z,0,1))/inv,inv)
    assert energy.nth(0)==0 and energy.nth(1)>0
    observed=[]
    for width in (10,100,1000):
        observed.append(float(width*energy.eval(sp.Rational(1,width))))
    assert abs(observed[-1]-float(energy.nth(1))) < 1e-4
    print("Cone dipole test, R times cutoff energy at R=10,100,1000:", [round(v,9) for v in observed])
    print("Exact limiting positive coefficient:",energy.nth(1))


if __name__=="__main__":
    cone_frequency()
    marking()
    end_identities()
    long_tip_cutoff()
