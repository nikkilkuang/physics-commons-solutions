"""Gaussian-null, spectral and single-point checks for the physical lapse two-form."""
from fractions import Fraction
from itertools import combinations

import mpmath as mp
import sympy as sp

from check_homogeneous_sizes import gravity_modes
from check_hopf_stu import gravitational_quartic


def gaussian_null_calculation():
    r, f, k, p = sp.symbols("r f k p", positive=True)
    h = sp.Matrix(sp.symbols("h0:3"))
    d = sp.Matrix(sp.symbols("d0:3", positive=True))
    gamma = sp.diag(*d)
    g = sp.zeros(5)
    g[0, 0], g[0, 1], g[1, 0] = -f**2, 1, 1
    g[0, 2:5] = r*h.T
    g[2:5, 0] = r*h
    g[2:5, 2:5] = gamma
    inverse = g.inv()
    fr = sp.symbols("f_r")
    angular = sp.Matrix(sp.symbols("w0:3"))
    df = sp.Matrix([0, fr, *angular])
    horizontal = angular-r*fr*h
    direct = (df.T*inverse*df)[0]
    assert sp.expand(direct - f**2*fr**2 - (horizontal.T*gamma.inv()*horizontal)[0]) == 0
    # Keep the raw angular dependence of the size of df and differentiate
    # before cancelling the terms proportional to the parallel horizon norm.
    x = sp.symbols("x")
    u = sp.Function("u")(x)
    Z = sp.Function("Z")(x)
    leading_f = r**p*u
    norm = r**(2*p)*(p**2*k**2*u*u+Z)
    wedge = leading_f.diff(r)*norm.diff(x)-leading_f.diff(x)*norm.diff(r)
    assert sp.simplify(wedge-p*r**(3*p-1)*(u*Z.diff(x)-2*Z*u.diff(x))) == 0
    print("The five-dimensional inverse and radial-angular coefficient p*r^(3p-1) agree exactly.")


def eigenfunction_integrals():
    # Integrate over the physical volume divided by its total. The first
    # control is a single flat Fourier mode, the second a genuine l=2 sphere mode.
    x = sp.symbols("x", real=True)
    cases = [
        ("flat", sp.cos(x), 1, sp.Integer(1), 0, 2*sp.pi, 1/(2*sp.pi)),
        ("sphere", sp.legendre(2,x), 6, 1-x*x, -1, 1, sp.Rational(1,2))
    ]
    mp.mp.dps = 65
    worst = mp.mpf(0)
    for name,u,lam,inverse,lo,hi,density in cases:
        du = u.diff(x)
        Z = inverse*du**2
        F = u*Z.diff(x)-2*Z*du
        def average(expr):
            return sp.simplify(density*sp.integrate(sp.expand_trig(expr), (x, lo, hi)))
        u2, u4, f2 = average(u*u), average(u**4), average(inverse*F**2)
        norm_gap = 1-u2**2/u4
        sharpened = sp.Rational(16,9)*lam**3*u2**3/norm_gap**2
        pairing = average(inverse*F*du)
        assert sp.simplify(pairing+3*average((Z-lam*u**2/3)**2)) == 0
        assert sp.simplify(average(u*u*Z)-lam*u4/3) == 0
        assert (f2 == sharpened) if name == "flat" else (f2 > sharpened)
        # Independent differentiation in angle coordinates for both examples.
        if name == "flat":
            axis = [0, mp.pi/2, mp.pi, 3*mp.pi/2, 2*mp.pi]
            U = mp.cos
            weight = lambda t: 1/(2*mp.pi)
        else:
            axis = [0, mp.pi/4, mp.pi/2, 3*mp.pi/4, mp.pi]
            U = lambda t: (3*mp.cos(t)**2-1)/2
            weight = lambda t: mp.sin(t)/2
        def measured(t):
            deriv = mp.diff(U,t)
            z = deriv**2
            return U(t)*mp.diff(lambda y:mp.diff(U,y)**2,t)-2*z*deriv
        numeric = mp.quad(lambda t:weight(t)*measured(t)**2,axis)
        wanted = mp.mpf(int(sp.numer(f2)))/int(sp.denom(f2))
        worst = max(worst,abs(numeric-wanted))
        print(name, "mean |F|^2 =", f2, "projected bound squared =", sharpened,
              "mean F.du =", pairing)
    assert worst < mp.mpf("1e-60")
    print("Independent angular quadratures, largest absolute discrepancy",mp.nstr(worst,10))
    # Check the two necessary constraints in the equality case by Bochner.
    a,b,lam,K,t = sp.symbols("a b Lambda K t")
    residual = sp.Poly((-b-K+lam)*(a-b*t)+b*lam*t-(b*b+(lam-b)**2)*t,t)
    assert residual.nth(0) == a*(-K-b+lam) or sp.expand(residual.nth(0)-a*(-K-b+lam)) == 0
    assert sp.factor(residual.nth(1).subs(K,lam-b)+(b-lam)*(2*b-lam)) == 0


def nodal_and_angular_jets():
    x,y,z = sp.symbols("x y z",real=True)
    # At a node the radial contraction of the leading F is -2 P |grad P|^2,
    # so the exact angular order is 3m-3 for every nonzero plane harmonic.
    for m in range(1,9):
        P = sp.re((x+sp.I*y)**m).expand(complex=True)
        Z = sum(P.diff(t)**2 for t in (x,y))
        F = [P*Z.diff(t)-2*Z*P.diff(t) for t in (x,y)]
        assert sp.expand(x*F[0]+y*F[1]+2*P*Z) == 0
        assert sp.Poly(F[0],x,y).total_degree() == 3*m-3
    v = sp.Matrix(sp.symbols("v0:3"))
    coeff = sp.symbols("c0:5")
    C = sp.Matrix([[coeff[0],coeff[1],coeff[2]],[coeff[1],coeff[3],coeff[4]],
                   [coeff[2],coeff[4],-coeff[0]-coeff[3]]])
    p = sp.Matrix([x,y,sp.sqrt(1-x*x-y*y)])
    Y = (p.T*C*p)[0]
    jet = sp.Matrix([Y.diff(x),Y.diff(y),Y.diff(x,2),Y.diff(x,y),Y.diff(y,2)])
    jac = jet.subs({x:0,y:0}).jacobian(coeff)
    assert jac.rank()==5
    n=1
    A=sp.Rational(1,6)
    L=A*2*3
    r=2*(A-1)
    F=(n*(n+1)-L)*((n+1)*(n+2)-L)-r*L
    T=(2*n+1)*F+r*n*(n+1)
    assert gravity_modes(Fraction(6))==[(1,2)]
    assert gravitational_quartic(L-n*n,L,0,1+2*A)==0 and T/r==-10
    print("Eight nodal orders checked. At size C=6 the sole angular pair is (1,2), "
          "T/r=-10 and the quadrupole gradient-Hessian determinant is",jac.det())
    checks=0
    for size in (1,2,3):
        for degrees in combinations(range(1,8),size):
            predicted = 2*size
            for m in range(0,max(degrees)+1):
                present = [j for j in degrees if j>=m]
                k=len(present)
                t0 = int(m==0)
                M=sp.Matrix([[sp.diff(sp.legendre(j,z),z,m+t).subs(z,1)
                              for j in present] for t in range(t0,t0+k)])
                assert M.det()!=0
                predicted=max(predicted,m+2*(t0+k-1))
                checks+=1
            assert predicted <= 2*max(degrees)
    print("Independent exact derivative matrices for",checks,"spherical stabilizer-weight lists.")


if __name__=="__main__":
    gaussian_null_calculation()
    eigenfunction_integrals()
    nodal_and_angular_jets()
