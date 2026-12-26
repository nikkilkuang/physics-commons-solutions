"""Horizontal Gauss correction from an independently evolved penetrating datum.

The evolution uses the finite-time Maxwell solver in verify_penetrating_evolution.
The first comparison here uses the unconstrained horizontal Maxwell equation.
The second computes a divergence on a separate radial/angle interpolation grid.
"""
import numpy as np
from scipy import sparse
from scipy.integrate import simpson
from scipy.interpolate import BarycentricInterpolator, CubicSpline
from scipy.sparse.linalg import splu
from scipy.special import roots_legendre
from verify_penetrating_evolution import maxwell_grid, X_OBS

M_AZ = 1
W = 1.7 + .23j
STOP = .30


def cutoff_prime(t):
    # Smooth bump, supported inside the interval; its scale is unimportant.
    u = np.asarray(t) / STOP
    v = np.zeros_like(u)
    inside = (u > 0) & (u < 1)
    v[inside] = np.exp(4 - 1/(u[inside]*(1-u[inside]))) / STOP
    return v


def regular_electric(x, z, b):
    """i_T F on tau=v-r, in the spatial coordinates (x,theta,psi)."""
    r = 1 + x
    sn = np.sqrt(1-z*z)
    H = r*r + z*z
    A = r*r + 1
    F = 2*r/H
    shift = F/(1+F)
    br, bt, bp = b
    factor = -1j/((H+2*r)*sn)
    return np.array([factor*(1+F)*(br-sn**2*bp),
                     factor*H*bt + shift*bp,
                     factor*sn**2*(-(1+F)*br+(A+F*sn**2)*bp)-shift*bt])


def optical_electric(x, z, b):
    """i_T F, computed independently from the BL conformal spatial Hodge star."""
    r = 1+x
    sn = np.sqrt(1-z*z)
    H = r*r+z*z
    B = (r*r+1)**2-x*x*sn*sn
    omega = 2*r/B
    h = np.array([B/x**4, B/x**2, B**2*sn**2/(x*x*H**2)])
    return (-1j*h*b/np.sqrt(h[0]*h[1]*h[2])
            + np.array([-omega*b[1], omega*b[0], np.zeros_like(b[0])]))


def sample_evolution(nnear, nang):
    z, _, op, state, _ = maxwell_grid(nnear, nang, outer=8.)
    nr = state.size//(3*nang)
    x = 3*np.sinh(np.arange(nr)*np.arcsinh(X_OBS/3)/nnear)
    keep = x < 2.7
    xx, zz = np.meshgrid(x[keep], z, indexing='ij')
    sn = np.sqrt(1-zz**2)
    times = np.linspace(0, STOP, 73)
    dt = times[1]
    eye = sparse.eye(op.shape[0], format='csc', dtype=complex)
    one = splu((eye-dt/(3+1j*np.sqrt(3))*op).tocsc())
    two = splu((eye-dt/(3-1j*np.sqrt(3))*op).tocsc())
    forms = []
    for t in times:
        v, a, c = state.reshape(3, nr, nang)[:, keep]
        b = np.array([sn**2*v, 1j*sn*((1-zz)*a-(1+zz)*c)/2,
                      ((1-zz)*a+(1+zz)*c)/2])
        forms.append(b)
        if t != times[-1]:
            state += dt*(op @ two.solve(one.solve(state)))
    forms = np.array(forms)
    phase = np.exp(1j*W*times)
    weight = phase*cutoff_prime(times)
    j = simpson(forms*weight[:,None,None,None], x=times, axis=0)
    # Integrate the independently evolved field on a compact time window.
    # A primitive of a difference of two translated bumps has compact support.
    w = cutoff_prime(2*times) - cutoff_prime(2*times-STOP)
    from scipy.integrate import cumulative_simpson
    chi = cumulative_simpson(w, x=times, initial=0)
    assert abs(chi[-1]) < 1e-12
    j2 = simpson(forms*(phase*w)[:,None,None,None], x=times, axis=0)
    cut = simpson(forms*(phase*chi)[:,None,None,None], x=times, axis=0)
    if nnear > 30:
        contour_from_evolution(times, chi*forms[:,0,nnear,nang//2])
    return x[keep], z, j, j2, cut


def contour_from_evolution(times, signal):
    """All sides use the time moments of the evolved normal component."""
    observation = .19
    height = 1.3
    def integrand(z,radius):
        wave=np.exp(1j*z[:,None]*(times-observation))
        return (1-(z/radius)**2)**2*simpson(wave*signal, x=times, axis=1)
    horiz,wh=roots_legendre(104)
    vert,wv=roots_legendre(25)
    sides=[]
    for radius in (24.,48.,96.,192.):
        z=radius*horiz
        bottom_top=radius*np.dot(wh,integrand(z,radius)-integrand(z+1j*height,radius))
        v=(vert+1)*height/2
        left=integrand(-radius+1j*v,radius)
        right=integrand(radius+1j*v,radius)
        side=1j*height/2*np.dot(wv,left-right)
        variation=height/2*np.dot(wv,abs(left)+abs(right))
        error=abs(bottom_top-side)
        print(f'evolved normal component, rectangle R={radius:g}: '
              f'vertical absolute integral {variation:.4e}, contour residual {error:.2e}')
        assert error<3e-14
        sides.append(variation)
    assert sides[-1]<sides[0]/500


class Table:
    def __init__(self, x, z, values):
        weights = np.array([1-z*z, np.sqrt(1-z*z), np.ones_like(z)])
        self.xs = CubicSpline(x, values/weights[:,None,:], axis=1)
        self.z = z

    def __call__(self, x, z):
        # Remove the known m=1 pole factors before angular interpolation.
        arr = self.xs(x)
        value = BarycentricInterpolator(self.z, arr, axis=-1, rng=12)(z)
        return value*np.array([1-z*z, np.sqrt(1-z*z), 1.])


def background(x):
    return 2/x-2*np.log(x), -2/x**2-2/x, -1/x, 1/x**2


def factor(x):
    h, _, p, _ = background(x)
    return np.exp(1j*(W*h+M_AZ*p))


def b0_and_s(x, z, j):
    _, dh, _, dp = background(x)
    b = j(x,z)
    b0 = np.array([0j, 0j, -dh*b[0]/(1j*M_AZ)])
    s = b.copy()
    s[2] -= dp*b[0]
    return factor(x)*b0, factor(x)*s


def derivative(fun, q, step):
    return (fun(q-2*step)-8*fun(q-step)+8*fun(q+step)-fun(q+2*step))/(12*step)


def curl(fun, x, z):
    ex, et, ep = fun(x,z)
    dx = derivative(lambda r: fun(r,z), x, 1e-4)
    dt = -np.sqrt(1-z*z)*derivative(lambda k: fun(x,k), z, 1e-4)
    return np.array([dt[2]-1j*M_AZ*et, 1j*M_AZ*ex-dx[2], dx[1]-dt[0]])


def divergence(fun, x, z):
    dx = derivative(lambda r: fun(r,z)[0], x, 4e-4)
    dt = -np.sqrt(1-z*z)*derivative(lambda k: fun(x,k)[1], z, 4e-4)
    return dx+dt+1j*M_AZ*fun(x,z)[2]


def tests(nnear,nang):
    xs, zs, inp, inp2, cut = sample_evolution(nnear,nang)
    j, j2, c = (Table(xs,zs,a) for a in (inp,inp2,cut))
    def corrected(x,z):
        b0,s = b0_and_s(x,z,j)
        e0 = lambda r,k: optical_electric(r,k,b0_and_s(r,k,j)[0])
        return s+curl(e0,x,z)+1j*W*b0
    def raw_b(x,z):
        b = c(x,z)
        er,et,ep = regular_electric(x,z,b)
        _,dh,_,dp = background(x)
        return factor(x)*np.array([b[0], b[1]+dh*ep, b[2]-dp*b[0]-dh*et])
    def closed_b(x,z):
        return raw_b(x,z)-b0_and_s(x,z,j2)[0]
    def independent_source(x,z):
        e = lambda r,k: optical_electric(r,k,closed_b(r,k))
        return -1j*W*closed_b(x,z)-curl(e,x,z)
    gauss = []
    closures = []
    evolution = []
    missing = []
    for x,z in ((.44,.14),(.62,-.31),(.97,.23),(1.13,-.43)):
        b0,s = b0_and_s(x,z,j)
        _,dh,_,_ = background(x)
        q = -dh*factor(x)*j(x,z)[0]
        q_num = divergence(lambda r,k:b0_and_s(r,k,j)[0],x,z)
        gauss.append(abs(q_num-q))
        closures.append(abs(divergence(corrected,x,z)))
        b02,s2 = b0_and_s(x,z,j2)
        e02 = lambda r,k: optical_electric(r,k,b0_and_s(r,k,j2)[0])
        c2 = s2+curl(e02,x,z)+1j*W*b02
        evolution.append(np.linalg.norm(c2-independent_source(x,z)))
        missing.append(abs(divergence(lambda r,k:b0_and_s(r,k,j)[1],x,z)))
    trace=abs(j(0.,.19)[0])
    print(f'grid {nnear}/{nang}: horizon normal trace moment {trace:.8g}, '
          f'max |d b0-q| {max(gauss):.3e}, max |d S_c| {max(closures):.3e}, '
          f'min |d s| {min(missing):.3e}, physical evolution residual {max(evolution):.3e}')
    assert trace > .1 and max(gauss)<1e-10 and min(missing)>.07
    return max(closures), max(evolution)


def vertical_weight():
    # Integrate the sharp radial majorant using two different variables.
    from scipy.integrate import quad
    from scipy.special import roots_laguerre
    nodes,w = roots_laguerre(128)
    for v in (.03,.003,.0003,.00003):
        def integrand(q):
            r=1+q/(2*v)
            return ((v*r)**2/2)*np.exp(-2*v)*r**(-4*v)
        lag = np.dot(w, integrand(nodes))
        direct = quad(lambda s:s*s*np.exp(-2*s)*(s/v)**(-4*v),v,40.,
                      epsabs=1e-13,epsrel=1e-12)[0]
        print(f'v={v:g}, v^3 integral R^2 exp(-2v(R+2log R)) dR = {direct:.9f}')
        assert abs(lag-direct)<2e-7
    assert abs(direct-.25)<.001
    # Squaring the contour factor leaves v^(-1/2), integrable.
    for radius in (7.,29.,113.):
        val=quad(lambda t:abs(1-(1+1j*t*t/radius)**2)**2*t**(-5)*2*t,0,1)[0]
        # Algebraically the integrand equals 8/R^2+2*t^4/R^4.
        assert abs(val-(8/radius**2+2/(5*radius**4)))<2e-11


if __name__=='__main__':
    coarse=tests(20,16)
    fine=tests(44,24)
    assert fine[0]<4e-6 and fine[1]<6e-6
    assert max(fine) < max(coarse)/2
    vertical_weight()
