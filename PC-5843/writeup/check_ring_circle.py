"""Check the circle reduction and the leading nodal sheets of a smooth STU ring.

The variable-coefficient metrics and test tensors below test coordinate and
operator identities. They are not asserted to solve supergravity.
"""

import itertools

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import roots_legendre


def exact_wave():
    r, theta = sp.symbols("r theta", positive=True)
    h, curvature = sp.symbols("h k", positive=True)
    b = sp.symbols("b", real=True)
    # Coordinates v,r,t,theta,phi. The affine near-horizon metric has H=h dt.
    metric = sp.diag(0, 0, 1, 1 / curvature, sp.sin(theta)**2 / curvature)
    metric[0, 1] = metric[1, 0] = 1
    metric[0, 2] = metric[2, 0] = r * h
    density = sp.sin(theta) / curvature
    cometric = metric.inv()
    assert sp.trigsimp(metric.det() + density**2) == 0
    # Coordinates of a circle-invariant field after straightening the square.
    jac = sp.Matrix([[0, 1/r, 0, 0, 0], [0, 0, 0, 1, 0],
                     [0, -b/(h*r), -b, 0, 1]])
    reduced = (jac * cometric * jac.T).applyfunc(sp.simplify)
    assert reduced == sp.diag(h**2, curvature, curvature/sp.sin(theta)**2)
    drifts = []
    for row in jac.tolist():
        flux = density * cometric * sp.Matrix(row)
        drift = (flux[1].diff(r) + flux[3].diff(theta)) / density
        drifts.append(sp.trigsimp(drift))
    assert drifts == [h**2, curvature/sp.tan(theta), 0]
    # If the line component is zero, ds + h dt descends and has zero norm.
    covector = sp.Matrix([0, 1/r, h, 0, 0])
    assert (covector.T * cometric * covector)[0].expand() == 0
    print("Exact reduced 5D scalar wave, affine radial transport and pure-axial null covector checked.")


def perturbed_wave():
    h, b, curvature = 2.5, -1.75, 1.8
    radii = (2e-3, 3e-5, 7e-7)
    errors, minima = [], []
    for r in radii:
        scaled_errors, local_minima = [], []
        for t, theta, phi in itertools.product((-.8,.3),(.08,.63,1.48,2.7),(-.5,1.1)):
            sn, cs = np.sin(theta), np.cos(theta)
            phase = phi-b*t
            # Restriction of a Cartesian linear function to the sphere,
            # and its differential at fixed t.
            shape = sn*np.cos(phase)
            grad = np.array([.0, cs*np.cos(phase), -sn*np.sin(phase)])
            vertical = np.array([1.,0.,0.])
            gamma0 = np.diag([1., 1/curvature, sn**2/curvature])
            gamma = (1+.2*r*shape)*gamma0 + .3*r*(np.outer(grad,vertical)+np.outer(vertical,grad))
            beta = (h+.1*r*shape)*vertical + .7*r*grad
            lapse = r*r*(cs*cs-1/3)
            metric = np.zeros((5,5))
            metric[0,0] = -lapse*lapse
            metric[0,1] = metric[1,0] = 1.
            metric[0,2:] = metric[2:,0] = r*beta
            metric[2:,2:] = gamma
            jac = np.array([[0.,1/r,0.,0.,0.],[0.,0.,0.,1.,0.],
                            [0.,-b/(h*r),-b,0.,1.]])
            full = jac @ np.linalg.solve(metric, jac.T)
            # Independently use the completed square of the full stationary symbol.
            log_coeff = np.array([1.,0.,-b/h])
            spatial = np.array([[0.,0.,0.],[0.,1.,0.],[-b,0.,1.]])
            shifted = spatial-np.outer(log_coeff,beta)
            gram = shifted @ np.linalg.solve(gamma, shifted.T)
            gram += (lapse/r)**2*np.outer(log_coeff,log_coeff)
            assert np.allclose(full, gram, rtol=3e-14, atol=1e-13)
            normalize = np.diag([1/h,1/np.sqrt(curvature),sn/np.sqrt(curvature)])
            normalized = normalize @ full @ normalize
            scaled_errors.append(np.linalg.norm(normalized-np.eye(3),2)/r)
            local_minima.append(np.linalg.eigvalsh(normalized)[0])
        errors.append(max(scaled_errors))
        minima.append(min(local_minima))
    assert max(errors) < 4 and min(minima) > .995
    print("Perturbed invariant metrics: maximum normalized cometric errors/r",
          [round(float(e),8) for e in errors], "minimum eigenvalues", [round(float(e),9) for e in minima])


def rotation(angle):
    ct, st = np.cos(angle), np.sin(angle)
    return np.array([[ct,-st,0.],[st,ct,0.],[0.,0.,1.]])


def sphere_frame(n, radius):
    # Columns are the three frame vectors; rows are t and ambient R^3.
    return np.vstack((n, (np.eye(3)-np.outer(n,n))/radius))


def frame_and_transport():
    radius, b, h = .71, 1.37, 2.1
    n = np.array([2.,1.,3.])/np.sqrt(14.)
    fn = sphere_frame(n,radius)
    frame_error = 0.
    for theta in (0.,.65,1.9,-1.64):
        action = rotation(theta)
        lifted = np.eye(4)
        lifted[1:,1:] = action
        error = np.linalg.norm(lifted @ fn - sphere_frame(action@n,radius) @ action)
        frame_error = max(frame_error,error)
        inner = sphere_frame(action@n,radius).T @ np.diag([1.]+[radius**2]*3) @ sphere_frame(action@n,radius)
        assert np.allclose(inner,np.eye(3),atol=3e-15)
    # A rank-two object with nonconstant components in the equivariant frame.
    # It depends on both t and s and has no separate t or axial invariance.
    matrix = np.array([[2.,3.,-1.],[0.,1.,4.],[-2.,-3.,.5]])
    def field(s,t,p):
        Q = rotation(b*(t+s/h))
        x = Q.T @ p
        u = (1+.1*s)*matrix+np.outer(matrix@x,x)
        return Q @ u @ Q.T
    s,t = -.9,.23
    dx = 2e-5
    ds = (field(s+dx,t,n)-field(s-dx,t,n))/(2*dx)
    dt = (field(s,t+dx,n)-field(s,t-dx,n))/(2*dx)
    Q = rotation(b*(t+s/h))
    # h*d_s - d_t should differentiate only the untwisted radial dependence.
    expected = .1*h*Q @ matrix @ Q.T
    transport_error = np.linalg.norm(h*ds-dt-expected)
    assert frame_error < 2e-15 and transport_error < 2e-8
    print("Equivariant triad and tensor transport errors:", f"{frame_error:.3g}", f"{transport_error:.3g}")


def multiplicities():
    # Number of copies of a given spin on S^2 with tensor component representation
    # V_a. Compute independently by subtracting successive axial weight dimensions.
    checks = 0
    for a in range(7):
        for J in range(17):
            copies = 0
            for ell in range(J+a+1):
                weights = [i+k for i in range(-ell,ell+1) for k in range(-a,a+1)]
                copies += weights.count(J)-weights.count(J+1)
            expected = sum(abs(ell-a)<=J<=ell+a for ell in range(J+a+1))
            assert copies == expected <= 2*a+1
            checks += 1
    print("Uniform spin block dimensions checked in",checks,"tensor/total-spin pairs.")


def nodal_sheets():
    mp.mp.dps = 65
    max_root_error = mp.mpf(0)
    min_slope = mp.inf
    for j in (2,3,4,7,12,21):
        points,_ = roots_legendre(j)
        for point in points:
            root=mp.findroot(lambda z:mp.legendre(j,z),mp.mpf(str(point)),
                             tol=mp.mpf("1e-58"),verify=True)
            max_root_error=max(max_root_error,abs(root-float(point)))
            min_slope=min(min_slope,abs(mp.diff(lambda z:mp.legendre(j,z),root)))
        # High-order cyclic monodromy projects onto m=0 only for q>j.
        N=j+1
        for m in range(-j,j+1):
            project=sum(mp.exp(2j*mp.pi*m*k/N) for k in range(N))/N
            assert abs(project-int(m==0))<mp.mpf('1e-58')
        # Guard against substituting q>=j for the strict threshold.
        assert abs(sum(mp.exp(2j*mp.pi*j*k/j) for k in range(j))/j-1)<mp.mpf('1e-58')
    x = sp.symbols("x", real=True)
    for j in range(2,16):
        degree=j*(j+1)
        P=sp.legendre(j,x)
        energy=P**2+(1-x**2)*P.diff(x)**2/degree
        assert sp.expand(energy.diff(x)-2*x*P.diff(x)**2/degree)==0
        m=j//2
        central=(sp.binomial(2*m,m)/4**m)**2
        predicted=central if j%2==0 else central*sp.Rational(j,j+1)
        assert energy.subs(x,0)==predicted
        # Direct action of the full scalar Laplacian on f squared in the product.
        p=2
        h_squared=sp.Rational(degree,p*(p-1))
        lapse_sq=P**2
        wave=(1-x**2)*lapse_sq.diff(x,2)-2*x*lapse_sq.diff(x)+2*p*(2*p+1)*h_squared*lapse_sq
        assert sp.expand(wave-2*degree*energy-6*p*h_squared*P**2)==0
        if j%2:
            assert wave.subs(x,0)==2*degree*predicted
    print("First wave-iterate zonal bounds checked in degrees 2 through 15, including odd-degree equality.")
    assert max_root_error < mp.mpf("1e-14") and min_slope > 1
    print("Simple zonal latitudes, cyclic projection and the q=j exception checked.",
          "Largest double-precision latitude error", mp.nstr(max_root_error,7))


if __name__ == "__main__":
    exact_wave()
    perturbed_wave()
    frame_and_transport()
    multiplicities()
    nodal_sheets()
