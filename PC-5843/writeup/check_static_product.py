"""Check the static product horizon, its variational shift and its scalar detector."""

from itertools import product
from unittest.mock import patch

import numpy as np
import sympy as sp

import check_horizon_casimir as variational


def minimal_balance():
    z, ell = sp.symbols("z ell", positive=True)
    nu = sp.Symbol("nu", real=True)
    u = z**3
    dot = z**2*(nu+ell*z/2)
    poly = 1-z*(nu+ell*z/2)**2
    grad_u_sq = (6/ell)**2*u*(u-dot**2)
    assert sp.factor(grad_u_sq/(3*z**2)**2 - 4*z**2*poly/ell**2) == 0
    assert sp.factor((u-dot**2)*u**(-sp.Rational(4,3))-poly/z) == 0
    speed_sq = 4*z**2*poly/ell**2 * sp.diff(poly/z,z)**2/(4*poly/z)
    assert sp.factor(speed_sq-z*(sp.diff(poly,z)-poly/z)**2/ell**2) == 0
    # For a cubic with roots a<b<c, the endpoint derivative ratio is independent
    # of the leading coefficient. Check the two physical endpoints at b,c.
    a,b,c = sp.symbols("a b c", positive=True)
    cubic = -(z-a)*(z-b)*(z-c)
    ratio = cubic.diff(z).subs(z,c)/cubic.diff(z).subs(z,b)
    assert sp.factor(ratio+(c-a)/(b-a)) == 0
    # Cubics that actually have three positive roots and the physical interval.
    gaps = []
    for parameter in (-3., -5., -8.):
        all_roots = np.roots([-.25,-parameter,-parameter**2,1.])
        assert np.max(abs(all_roots.imag)) < 1e-12
        roots = sorted(all_roots.real)
        lo,hi = roots[1:]
        derivative = lambda t: -.75*t*t-2*parameter*t-parameter**2
        ratio_num = np.sqrt(hi/lo)*abs(derivative(hi)/derivative(lo))
        assert ratio_num > 1
        gaps.append(ratio_num)
    print("Minimal product alternatives and endpoint speeds checked; example speed ratios",
          [round(float(x),9) for x in gaps])


def static_arrays(y):
    """The original AdS3 x S2 magnetic data, with the free and auxiliary trials."""
    scalars = np.array([.5, .5, 4.])
    total = scalars.sum()
    curvature = total**2-4*(scalars[0]*scalars[1]+scalars[1]*scalars[2]+scalars[2]*scalars[0])
    assert curvature > 0
    g,A,phi = (
        np.zeros((10,5,5), np.result_type(y,float)),
        np.zeros((10,3,5), np.result_type(y,float)),
        np.zeros((10,3), np.result_type(y,float)))
    x = y-1.5
    warp = 1/total**2
    gamma = np.diag([1/(curvature*(1-x*x)),1,(1-x*x)/curvature])
    g[0,2:,2:] = gamma
    g[0,0,1] = g[0,1,0] = warp
    g[0,0,3] = g[0,3,0] = -1/total
    A[0,:,4] = -scalars*(total-2*scalars)*x/curvature
    phi[0] = np.log(scalars)
    w = (y-1)**2*(2-y)**2
    g[1,2,3] = g[1,3,2] = w
    g[1,3,3] = w
    g[1,2,2] = -w*gamma[0,0]/gamma[1,1]
    A[2,:,2:] = w*np.array([[1,2,-1],[-1,1,3],[2,-1,1]])
    phi[3,:] = w*np.array([1,-2,1])
    for j in range(3):
        g[4+j,0,2+j] = g[4+j,2+j,0] = w
        A[7+j,j,0] = w
    return g,A,phi


def isometries_and_action():
    v,r,y,t,phi = labels = sp.symbols("v r y t phi", real=True)
    T = sp.Symbol("T", positive=True)
    metric = sp.diag(0,0,1/(1-y*y),1,1-y*y)
    metric[0,1] = metric[1,0] = 1/T**2
    metric[0,3] = metric[3,0] = -r/T
    field = sp.Matrix([v*v,-2*(v*r+1),0,-2*v/T,0])
    diff = field.jacobian(labels)
    lie = diff.T*metric+metric*diff+sum((c*metric.diff(x) for c,x in zip(field,labels)),sp.zeros(5))
    assert lie.applyfunc(sp.expand) == sp.zeros(5)
    mag = sp.Matrix([0,0,0,0,y])
    assert diff.T*mag+mag.jacobian(labels)*field == sp.zeros(5,1)
    assert sp.factor(metric.det()+T**-4) == 0
    with patch.object(variational,"arrays",static_arrays):
        _,first = variational.action_hessian(3,24,radius=.009)
        _,previous = variational.action_hessian(2,24,radius=.012)
        _,adj = variational.action_hessian(-4,24,radius=.011)
        norm = variational.kinetic_form(32)
    freq = -variational.MOMENTA[0]/5
    scale = np.linalg.norm(first)
    shift_error = np.linalg.norm(first-previous-(3-1j*freq)*norm)/scale
    adj_error = np.linalg.norm(first.conj().T-adj)/scale
    imag_error = np.linalg.norm((first-first.conj().T)/(2j)+3.5*freq*norm)/scale
    assert min(np.diag(norm)) > 0 and max(shift_error,adj_error,imag_error) < 1e-7
    print("Direct five-dimensional magnetic product action at zero electric field:",
          "relative shift, reflected adjoint and imaginary errors",
          *(f"{x:.8g}" for x in (shift_error,adj_error,imag_error)))


def laplacian_on_sphere():
    x,y,z,r,t = sp.symbols("x y z r t", real=True)
    xyz = (x,y,z)
    u = x*x-y*y
    def sphere_lap(poly):
        return sp.expand(sum(sp.diff(poly,a,2)-2*a*sp.diff(poly,a) for a in xyz)
                         -sum(a*b*sp.diff(poly,a,b) for a,b in product(xyz,repeat=2)))
    assert sp.expand(sphere_lap(u)+6*u) == 0
    D = lambda p: sp.expand(sphere_lap(p)+60*p)
    w0,w1,w2 = u**2,D(u**2),D(D(u**2))
    for sign in (-1,1):
        pole = {x:0,y:0,z:sign}
        assert (w0.subs(pole),w1.subs(pole),w2.subs(pole)) == (0,0,32)
    # Independently use the inverse Lorentz metric, not the embedding Laplacian.
    # r is affine; the physical sign-changing profile f=r^2 u is test data
    # sharing the exact leading resonance. The full metric includes -f^2 dv^2.
    z,phi = sp.symbols("z phi",real=True)
    # On the longitude phi=0 it is not valid to drop phi derivatives in advance.
    # Use Fourier polynomials cos(4phi) in u^2 to retain both sectors.
    exact_metric = sp.diag(0,0,1/(1-z*z),1-z*z,1)
    exact_metric[0,1] = exact_metric[1,0] = 1
    exact_metric[0,4] = exact_metric[4,0] = -r*sp.sqrt(3)
    exact_metric[0,0] = -r**4*(1-z*z)**2*sp.cos(2*phi)**2
    exact_inverse = exact_metric.inv()
    assert sp.simplify(exact_metric.det()+1) == 0
    assert sp.simplify(exact_inverse[1,1]-3*r**2+exact_metric[0,0]) == 0
    coords = (r,z,phi,t)
    # Only the coefficient at order r^4 is needed after each application.
    # The extra r^4 term multiplying two radial derivatives raises that order.
    principal = exact_inverse[1:,1:].copy()
    principal[0,0] = principal[0,0]+exact_metric[0,0]
    q = 4
    for freq in (0,4):
        amp = (1-z*z)**2/2
        for expected in (w1,w2):
            rad = r**q*amp
            grad = sp.Matrix([rad.diff(k) if k!=phi else sp.I*freq*rad for k in coords])
            flux = principal*grad
            value = sum(comp.diff(k) if k!=phi else sp.I*freq*comp for comp,k in zip(flux,coords))
            amp = sp.factor(value/r**q)
            # At phi=0 both Fourier terms have positive phase; extract by sampling.
            base = expected.subs({x:sp.sqrt(1-z*z),y:0})
            mid = expected.subs({x:sp.sqrt((1-z*z)/2),y:sp.sqrt((1-z*z)/2)})
            assert sp.simplify(amp-(base+mid if freq==0 else base-mid)/2) == 0
    print("Quadrupole double zeros at both poles: the first three leading invariants are 0, 0, 32.")


def single_wave_radius():
    z,t=sp.symbols("z t",real=True)
    bounds=[]
    for J in (2,3,4,5):
        # Direct polar calculation for the sectoral harmonic Re(x+i y)^J.
        # Its square has azimuthal frequencies 0 and 2J only. On the sphere
        # z=cos(theta); the upper frequency sits in degree 2J.
        A=10*J*(J+1)  # p=2, K=1, and |H|^2=J(J+1)/2
        mean=(1-z*z)**J/2
        for _ in range(J):
            mean=sp.expand((1-z*z)*mean.diff(z,2)-2*z*mean.diff(z)+A*mean)
        oscill=(A-2*J*(2*J+1))**J*(1-z*z)**J/2
        angle_min=sp.Poly(sp.expand(mean-oscill),z)
        poly=sp.Poly(sum(c*(1-t)**(d[0]//2) for d,c in angle_min.terms()),t)
        assert all(d[0]%2==0 for d,c in angle_min.terms())
        assert all(c>0 for c in poly.all_coeffs())
        sharp=2**(2*J-1)*sp.factorial(J)**2
        assert poly.eval(0)==sharp
        independent_mean=sp.integrate((1-z*z)**J/4,(z,-1,1))
        assert sp.factorial(2*J+1)*independent_mean==sharp
        bounds.append(int(sharp))
    x,y=sp.symbols("x y",real=True)
    u=sp.cos(x)-sp.cos(y)
    op=lambda expr: expr.diff(x,2)+expr.diff(y,2)+10*expr
    grad=u.diff(x)**2+u.diff(y)**2
    hess=sum(u.diff(a,b)**2 for a,b in product((x,y),repeat=2))
    diff=op(op(u*u))-(64*u*u+32*grad+4*hess)
    assert sp.trigsimp(diff)==0 and op(op(u*u)).subs({x:0,y:0})==8
    print("Single positive spherical iterates, exact minima for degrees 2--5:",bounds,
          "; flat torus at a double zero: 8.")


def circle_quotient_cohomology():
    presentations=0
    for genus in range(4):
        for cone_data in ((),((2,1),(2,1)),((3,1),(3,1),(3,1)),
                          ((2,1),(4,1),(4,1)),((2,1),(3,1),(6,1)),
                          ((7,2),(5,3),(9,4))):
            for integer_twist in (-2,-1,0,1):
                count=len(cone_data)
                # Abelianize the Seifert presentation on 2g surface cycles,
                # one meridian at each cone point, and the oriented fiber.
                relations=sp.zeros(count+1,2*genus+count+1)
                for i,(order,twist) in enumerate(cone_data):
                    relations[i,2*genus+i]=order
                    relations[i,-1]=twist
                    relations[-1,2*genus+i]=1
                relations[-1,-1]=-integer_twist
                rational_euler=integer_twist+sum(sp.Rational(b,a) for a,b in cone_data)
                first_betti=relations.cols-relations.rank()
                assert first_betti==2*genus+int(rational_euler==0)
                presentations+=1
    for n in (1,2,3,4,6):
        angle=2*sp.pi/n
        holonomy=sp.Matrix([[sp.cos(angle),-sp.sin(angle),0],
                            [sp.sin(angle),sp.cos(angle),0],[0,0,1]])
        assert len((holonomy-sp.eye(3)).nullspace())==(3 if n==1 else 1)
    print("First Betti number checked from",presentations,
          "abelianized circle-fibration presentations and five flat holonomy actions.")


if __name__ == "__main__":
    minimal_balance()
    isometries_and_action()
    laplacian_on_sphere()
    single_wave_radius()
    circle_quotient_cohomology()
