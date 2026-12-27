"""Quadratic Fredholm compatibility for the exchange-odd STU magnetic mode."""
from fractions import Fraction

import numpy as np
import sympy as sp
from numpy.polynomial import Legendre, Polynomial
from scipy.linalg import eigh
from scipy.special import roots_legendre


def adjoint_tests():
    A,B,d,t,z=sp.symbols("A B d t z")
    angular=(B**2-z**2)*(A+z)
    coeff=(1+2*A)/3+4*d+2*z

    def lap(f):
        return -sp.diff(angular*sp.diff(f,z),z).expand()

    def operators(f):
        second=lap(lap(f))
        return (second-2*t*lap(f)+t*t*f-t*coeff*f,
                (3*second-2*t*lap(f)-(t*t-t)*f)/6)

    columns=[operators(z**j)[i] for i in range(2) for j in range(3)]
    matrix=sp.Matrix([[sp.expand(y).coeff(z,i) for y in columns] for i in range(5)])
    cof=[]
    for j in range(6):
        minor=matrix[:,[i for i in range(6) if i!=j]]
        cof.append(sp.Poly((-1)**j*minor.det(method='domain-ge'),t))
    assert [x.degree() for x in cof]==[6,5,4,6,5,4]
    assert [x.LC() for x in cof]==[sp.Rational(740,9),-sp.Rational(200,3),-1440,
                                     sp.Rational(1480,3),-sp.Rational(4160,3),2880]
    # Evaluate the symbolic cofactors, then build the derivative rows anew at
    # fixed parameters using polynomial differentiation in eta (not B*eta).
    params={A:sp.Rational(3,10),B:sp.Rational(1,1000),d:-sp.Rational(2,75),t:64}
    vals=[p.as_expr().subs(params) for p in cof]
    eta=sp.symbols("eta")
    u=sum(vals[j]*(params[B]*eta)**j for j in range(3))
    g=sum(vals[j+3]*(params[B]*eta)**j for j in range(3))
    metric=(1-eta**2)*(params[A]+params[B]*eta)
    f0=(1+2*params[A])/3+2*params[B]*eta+4*params[d]
    v=params[t]
    def L(f):
        return -sp.diff(metric*sp.diff(f,eta),eta)
    Mu=L(L(u))-2*v*L(u)+v*v*u-v*f0*u
    Gg=(3*L(L(g))-2*v*L(g)-(v*v-v)*g)/6
    assert sp.expand(Mu+Gg)==0
    print("Six cofactor degrees and leading coefficients:",[(p.degree(),str(p.LC())) for p in cof])
    return (A,B,d,t), cof


def scalar_inequalities():
    r,t=sp.symbols("r t",real=True)
    # Lower bound 1/12 relative to both squared diagonal entries on [-1,0].
    f=(1-r*r)/4-r/6-(1+r*r)/12
    assert sp.expand(6*f+(r+1)*(2*r-1)) == 0
    lhs=((t*t+r*r+1)**2-4*t*t)-4*r*r
    assert sp.factor(lhs-(t*t+r*r-1)**2)==0
    # At the homogeneous limiting data the mean test is strictly positive for both signs.
    n,s=sp.symbols("n s",real=True)
    d= -sp.Rational(2,75)
    Cpar=sp.Rational(32,75)
    Bns=(4*n*n-2*n*s-3*s*s+2*s-1
         +4*(1+2*n)*d*(1-2*n-2*s)/(4*n*n-Cpar))
    print("Homogeneous mean coefficients at order one:",
          [sp.factor(Bns.subs({n:1,s:val})) for val in (sp.Rational(-4,5),sp.Rational(4,5))])
    for sign in (-1,1):
        num=sp.factor((4*n*n-Cpar)*Bns.subs(s,sign*sp.Rational(4,5)))
        assert all(c>0 for c in sp.Poly(num.subs(n,n+1),n).all_coeffs())
    assert all((1+4*2*sign*sp.sqrt(Cpar)+3*Cpar).is_nonzero for sign in (-1,1))


def explicit_bounds():
    R=Fraction
    A,B=R(3,10),R(1,1000)
    clo,chi=R(8,15)-R(12,100),R(8,15)-R(14,150)
    for j in range(5):
        lo=(A-B)*j*(j+1)
        hi=(A+B)*j*(j+1)
        sq=[(lo-4)**2,(hi-4)**2]
        bounds=min(sq)-4*chi,max(sq)-4*clo
        gap=min(abs(bounds[0]),abs(bounds[1]))
        assert bounds[0]*bounds[1]>0 and gap>R(7,5)
        assert (1+hi)/gap < 5
    # Above j=4, in lambda, the scalar graph-norm ratio decreases.
    assert 2*((A-B)*20-4)*(1+(A-B)*20) > ((A-B)*20-4)**2
    assert R(8,1000)/R(7,5)<R(1,100)
    assert R(12,100)*43*3 < 16
    assert 14*R(1,12)-R(8,1000)*16>R(12,100)
    # For the complex-P branch prove the simple phase and weight cutoffs.
    assert R(1,1000)**2*5/R(3,5)**2 < R(4,1000)**2
    pmin=R(490003,1000000)-R(18,100)**2
    pmax=R(490003,1000000)-R(14,100)**2
    h=2*B
    assert h*(pmin+6*A)>R(4,1000)
    assert (A-B)*(pmin-3*h)-9*h*(pmax+6*A) > R(9,100)
    print("Exact explicit resolvent, charge, Fourier and quadratic-mean margins passed.")


def uniform_arc_bounds(symbols, cofactors):
    A,B,d,t=symbols
    R=sp.Rational
    mean, anisotropy=R(3,10),R(1,1000)
    dmin,dmax=-R(3,100),-R(7,300)
    c0=(1+2*mean)/3
    # On this whole rectangle clear denominators and test positive coefficients.
    v,k=sp.symbols('v k',nonnegative=True)
    coeffs=[p.as_expr().subs({A:mean,B:anisotropy}) for p in cofactors]
    base=coeffs[3]
    checks=[base]+[base/2+sgn*coeffs[i] for sgn in (-1,1) for i in (0,1,2,4,5)]
    minimum=None
    for expression in checks:
        poly=sp.Poly(expression,t,d)
        deg=poly.degree(d)
        lifted=sum(c*(196+v)**i*(dmin+dmax*k)**j*(1+k)**(deg-j)
                   for (i,j),c in poly.terms())
        expanded=sp.Poly(lifted,v,k)
        assert expanded.coeff_monomial(1)>0
        assert expanded.coeff_monomial(k**deg)>0
        smallest=min(expanded.coeffs())
        assert smallest>0
        minimum=smallest if minimum is None else min(minimum,smallest)
    # Root enclosure failure for orders 2 to 6 in the trivial character.
    max_j=16
    for n in range(2,7):
        target_lo=(c0-4*dmax-2*anisotropy)*n*n
        target_hi=(c0-4*dmin+2*anisotropy)*n*n
        for j in range(max_j+1):
            lo=(mean-anisotropy)*j*(j+1)-n*n
            hi=(mean+anisotropy)*j*(j+1)-n*n
            low_sq=min(lo**2,hi**2) if lo*hi>0 else 0
            high_sq=max(lo**2,hi**2)
            assert high_sq < target_lo or low_sq > target_hi
        assert lo>0 and lo**2>target_hi
    # Norm constants in the averaged quadratic test for n >= 7.
    r=R(27,100)
    evmin=R(1,6)-r/3-r*r/4
    evabs=R(1,6)+r/3+r*r/4
    ehabs=R(1,6)+2*r/3+r*r/4
    assert evmin-R(1,1000)*evabs>R(55,1000)
    assert (1+R(1,1000))*ehabs+R(1,1000)<R(38,100)
    assert (1+R(1,1000))/6+R(1,1000)<R(18,100)
    assert 4*abs(dmin)*R(501,1000)*(1+r)+ehabs/1000 < R(10,100)
    assert 4*abs(dmin)*R(501,1000)+R(1,6000) < R(8,100)
    for p2,p1,p0 in [(R(55,1000),R(38,100),R(10,100)),
                     (R(16,100),R(18,100),R(8,100))]:
        assert p2*13**2-p1*13-p0>0 and 26*p2-p1>0
    assert R(1,2)*R(5,1000)+6*anisotropy < R(19,1000)*(R(4576,10000)-6*anisotropy)
    assert (1-R(19,1000)**2-R(5,1000)**2)>R(9995,10000)
    assert (R(19,1000)**2+R(1001,1000)*R(66,100))<R(82,100)**2
    assert (R(1001,1000)+R(82,100))/(7*R(9995,10000))<r
    print("Eleven exact positive-coefficient tests passed for every N^2 >= 196."
          " Orders 2 through 6 have empty neutral spectral brackets.")



def mixed_hessian_control():
    """Derive the weak test entries from the four real Christoffel symbols."""
    t,psi,y,phi=sp.symbols("t psi y phi",real=True)
    coords=(t,psi,y,phi)
    point={t:0,psi:0,y:sp.Rational(2,7),phi:0}
    A,B,m=sp.Rational(3,10),sp.Rational(1,1000),-13
    G=(1-y*y)*(A+B*y)
    dt,dp,dy,df=[sp.eye(4)[:,j] for j in range(4)]
    sigma=dp+y*df
    metric=sp.exp(t)*(dt*dt.T+sigma*sigma.T+dy*dy.T/G+G*df*df.T)
    inverse=metric.subs(point).inv()
    b=1+y/3+y**2/7
    test=sp.exp(m*t)*b
    raised=inverse*sp.Matrix([test.diff(v).subs(point) for v in coords])
    def entry(i,j):
        connection=sum(raised[k]*(metric[k,i].diff(coords[j])+metric[k,j].diff(coords[i])
                                   -metric[i,j].diff(coords[k])).subs(point) for k in range(4))/2
        return test.diff(coords[i],coords[j]).subs(point)-connection
    hessian=sp.Matrix(4,4,entry)
    g=G.subs(point)
    frame=sp.Matrix.hstack(dt,dp,sp.sqrt(g)*dy,(df-point[y]*dp)/sp.sqrt(g))
    h=frame.T*hessian*frame
    assert sp.simplify(h[0,0]+h[1,1]-m*m*b.subs(point))==0
    assert sp.simplify(h[2,2]+h[3,3]-(m*b+sp.diff(G*b.diff(y),y)).subs(point))==0
    assert sp.simplify(h[0,2]+h[1,3]-m*sp.sqrt(g)*b.diff(y).subs(point))==0
    assert sp.simplify(h[0,3]-h[1,2])==0
    print("Full coordinate Hessian checks both diagonal and both mixed Hermitian test entries.")


def direct_second_order():
    # Test the incompatibility by solving the order-two Maxwell equation and
    # separately integrating the gravitational equation with a radial test.
    A,B=0.3,0.001
    y,ww=roots_legendre(50)
    w=ww/2
    basis=[Legendre.basis(j)*np.sqrt(2*j+1) for j in range(16)]
    V=np.column_stack([p(y) for p in basis])
    D=np.column_stack([p.deriv()(y) for p in basis])
    G=(1-y*y)*(A+B*y)
    angular=D.T@((w*G)[:,None]*D)
    c=(1+2*A)/3+2*B*y
    ncol=15
    ident=np.eye(16,ncol)
    def mat(n,charge_term):
        lifted=angular[:,:ncol]-n*n*ident
        return lifted.T@lifted-n*n*(V[:,:ncol].T@((w*(c+charge_term))[:,None]*V[:,:ncol]))
    vals,vec=eigh(mat(1,0.0))
    charge=-1.5*vals[1]
    u=V[:,:ncol]@vec[:,1]
    du=D[:,:ncol]@vec[:,1]
    d_h=u-V@(angular[:,:ncol]@vec[:,1])
    determinant=u*d_h-G*du*du
    d=charge/6
    forced=V[:,:ncol]@np.linalg.solve(mat(2,4*d),-4*d*V[:,:ncol].T@(w*determinant))
    tmean=np.sum(w*(u*u-d_h*d_h))/2
    residual=tmean-2*np.dot(w,forced)
    assert 0.21 < residual < 0.23
    print("Order-two neutral gravitational residual after the Maxwell solve: %.12g"%residual)


if __name__=='__main__':
    symbols,cofactors=adjoint_tests()
    uniform_arc_bounds(symbols,cofactors)
    scalar_inequalities()
    explicit_bounds()
    mixed_hessian_control()
    direct_second_order()
