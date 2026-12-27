"""Independent component tests for the finite conformal response theorem."""

import mpmath as mp
import numpy as np
import scipy.linalg as la
import sympy as sp


def indicial_einstein():
    # Lower indices 0 and 1 denote radial and boundary time. Compute the
    # first variation of the full five-dimensional Christoffels and Ricci.
    m = sp.symbols("m")
    flat = sp.diag(1,-1,1,1,1)
    seed = sp.Matrix([[2,1,3,-2],[1,-1,1,2],[3,1,4,-1],[-2,2,-1,1]])
    delta = sp.zeros(5)
    delta[1:,1:] = seed
    delta_inv = -flat*delta*flat

    def angular_metric_derivative(i,j,k,which):
        if k != 0:
            return 0
        if which == 0:
            return -2*flat[i,j]
        return (m-2)*delta[i,j]

    def christoffel(k,i,j,which):
        result = 0
        for row in range(5):
            for degree in range(which+1):
                inv = flat if degree == 0 else delta_inv
                d = which-degree
                result += inv[k,row]*(angular_metric_derivative(row,j,i,d)
                                      +angular_metric_derivative(i,row,j,d)
                                      -angular_metric_derivative(i,j,row,d))
        return sp.expand(result/2)

    G0, G1 = ({(k,i,j):christoffel(k,i,j,d) for k in range(5)
                for i in range(5) for j in range(5)} for d in (0,1))
    result = sp.zeros(5)
    for i in range(5):
        for j in range(5):
            # G1 has radial weight m-1, all tangential partials are zero.
            val = (m-1)*G1[0,i,j]
            if j == 0:
                val -= (m-1)*sum(G1[k,i,k] for k in range(5))
            for k in range(5):
                for row in range(5):
                    val += (G0[k,k,row]*G1[row,i,j]+G1[k,k,row]*G0[row,i,j]
                            -G0[k,j,row]*G1[row,i,k]-G1[k,j,row]*G0[row,i,k])
            result[i,j] = sp.factor(val+4*delta[i,j])
    trace = sp.trace(flat[1:,1:]*seed)
    tangential = m*((4-m)*seed+trace*flat[1:,1:])/2
    assert (result[1:,1:]-tangential).applyfunc(sp.factor) == sp.zeros(4)
    assert sp.factor(result[0,0]+m*(m-2)*trace/2) == 0
    assert result[0,1:] == sp.zeros(1,4)
    assert sp.trace(flat[1:,1:]*tangential).subs(m,8) == 0
    assert result[0,0].subs(m,8) != 0
    z = sp.symbols("z", positive=True)
    radial_potential = z**m
    maxwell = z**3*sp.diff(sp.diff(radial_potential,z)/z,z)
    scalar = z**5*sp.diff(sp.diff(radial_potential,z)/z**3,z)+4*radial_potential
    assert sp.simplify(maxwell/z**m-m*(m-2)) == 0
    assert sp.simplify(scalar/z**m-(m-2)**2) == 0
    print("All five-dimensional Ricci rows agree with (175), including "
          "the independent normal trace at order eight. Maxwell and BF "
          "scalar radial operators give m(m-2) and (m-2)^2.")


def physical_response():
    # Exact homogeneous unequal-charge STU example in the radial x chart.
    # Compute its geodesic defining coordinate by quadrature, keeping the
    # arbitrary common boundary scale x*z^2 -> 1 for this check.
    mp.mp.dps = 65
    hs = [mp.mpf(2)/7,mp.mpf(4)/13,mp.mpf(7)/10]
    C = 1+4*sum(hs)
    def radial_difference(u):
        if u == 0 or abs(u) < mp.mpf('1e-45'):
            return sum(hs)/12-C/16
        return (mp.fprod(1+h*u for h in hs)**(mp.mpf(1)/6)/mp.sqrt(4+C*u)
                -mp.mpf(1)/2)/u
    w = mp.mpf('1e-14')
    z = mp.sqrt(w)*mp.exp(mp.quad(radial_difference,[0,w]))
    H = [1+h*w for h in hs]
    lapse = mp.fprod(H)**(-mp.mpf(1)/3)
    scalars = [1/(lapse*u) for u in H]
    # These samples come from V^2, the contraction of the gauge potential
    # relative to its boundary value, and the independent physical scalars.
    gamma4_KK = (1-lapse**2)/z**2
    currents = [(1/u-1)/z**2 for u in H]
    scalar2 = [mp.log(u)/z**2 for u in scalars]
    assert abs(gamma4_KK-2*sum(hs)/3) < mp.mpf('1e-12')
    for j,phi,h in zip(currents,scalar2,hs):
        assert abs(j+h) < mp.mpf('1e-12')
        assert abs(j+gamma4_KK/2-phi) < mp.mpf('1e-12')
        assert abs(phi-j+sum(currents)/3) < mp.mpf('1e-12')
    print("An independent geodesic-radius quadrature on the unequal-charge "
          "equal-spin STU metric gives the three scalar contractions (174) "
          "to better than 1e-12.")


def orbit_geometry():
    # Full global AdS in coordinates rotating with the Hopf boundary field.
    r = sp.symbols("r", positive=True)
    R = sp.sinh(r)
    spatial = sp.diag(R**2,R**2,R**2)
    time_cross = sp.Matrix([0,0,R**2])
    orbit = spatial+time_cross*time_cross.T
    shape = (orbit.inv()*orbit.diff(r)/2).applyfunc(sp.simplify)
    goals = [sp.coth(r),sp.coth(r),sp.coth(r)+sp.tanh(r)]
    assert all(sp.simplify(sp.expand_trig(shape[i,i]-goals[i])) == 0 for i in range(3))
    assert [sp.limit(e,r,sp.oo) for e in goals] == [1,1,2]

    # Perturb every type of tangential component of the compactified metric.
    # This tests the geometry of the end, not the bulk field equations.
    beta = np.array([[.16,-.23,.18,.31],[-.23,.29,.11,-.08],
                     [.18,.11,-.04,.15],[.31,-.08,.15,-.21]])
    def metric(z):
        radius = 1/z-z/4
        full = np.diag([-1.,radius**2,radius**2,radius**2]).astype(
            np.result_type(z, float))
        full[0,3] = full[3,0] = radius**2
        full += z*z*beta
        return full[1:,1:]-np.outer(full[1:,0],full[0,1:])/full[0,0]
    for z in (.1,.01,.001):
        # Complex-step derivative of the full quotient matrix, in fixed angles.
        derivative = -z*np.imag(metric(z+1e-25j))/1e-25
        weights = np.diag([z,z,z*z])
        eig = la.eigvalsh(weights@derivative@weights/2,weights@metric(z)@weights)
        assert np.max(np.abs(eig-[1,1,2])) < 3*z*z
        assert eig.min() > .98
    print("The Hopf quotient of global AdS has exact limiting curvatures "
          "1,1,2. The anisotropic shape test with off-diagonal normalizable "
          "terms passes at defining radii 0.1, 0.01 and 0.001.")


if __name__ == "__main__":
    indicial_einstein()
    physical_response()
    orbit_geometry()
