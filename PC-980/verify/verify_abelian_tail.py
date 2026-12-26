"""Check the dipole Laplace obstruction and localized Maxwell tail coefficients.

The two shooting procedures use different angular matrices, radial equations,
asymptotic gauges and starting radii. The prediction uses Whittaker functions
only at the exactly synchronous frequency. A separate local test integrates
the Cauchy source directly and after transfer of its derivatives to the
stationary testing field.
"""
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eig, eigh
from scipy.special import eval_jacobi, roots_jacobi, roots_legendre

from verify_compact_lower import right_column
from verify_compact_tail import matching_constants
from verify_scattering import angular_matrix
from verify_threshold_arcs import angular, signed_terms


def end_data(side, frequency, detuning, eigenvalue, t, original):
    offset = 2 * frequency
    product = frequency * detuning
    if original:
        # Retain only exp(it) t**power in the prefactor. The powers of 1/t
        # in the full potential then give a four-term recurrence.
        power = 1j * offset - .5 - side
        series = [1 + 0j]
        for j in range(23):
            term = ((power - j)**2 + offset**2 + 2*product - eigenvalue) * series[j]
            if j >= 1:
                term += 2*product*(offset-1j*side)*series[j-1]/t
            if j >= 2:
                term += product**2*series[j-2]/t**2
            series.append(term/(2j*(j+1)*t))
        log_derivative = 1j*t + power
    else:
        series = signed_terms(side, 1, frequency, detuning, eigenvalue, t, 18)
        log_derivative = 1j*(t + offset + product/t) - .5 - side
    value = sum(series)
    slope = side*(log_derivative*value - sum(j*c for j,c in enumerate(series)))
    return [value, slope-1.5*value if original else slope]


def kernel(scale, original, x1, x2):
    frequency = .5 + 1j/scale
    detuning = 2j/scale
    lam = angular(1, 1, 1, frequency, 36 if original else 29, original)
    radius = 86 if original else 58

    def rhs(y, state):
        x = np.exp(y)
        if original:
            K = frequency*((1+x)**2+1)-1 if x > .01 else frequency*x*(2+x)+detuning
            potential = (K/x)**2 - 2j*K/x + 4j*frequency*(1+x)-lam+2.25
            return state[1], -3*state[1]-potential*state[0]
        k = frequency*x + 2*frequency + detuning/x
        return state[1], (lam-k*k-2j*(frequency*x-detuning/x))*state[0]

    columns = []
    for side, start in ((-1, abs(detuning)/radius), (1, radius/abs(frequency))):
        t = detuning/start if side < 0 else frequency*start
        initial = end_data(side, frequency, detuning, lam, t, original)
        shot = solve_ivp(rhs, (np.log(start), np.log(x1)), initial,
                         method='DOP853', rtol=3e-12, atol=2e-14, dense_output=True)
        assert shot.success

        def trace(x):
            value, slope = shot.sol(np.log(x))
            if original:
                return x**1.5*np.array([value, slope+1.5*value])
            return np.array([value, slope])

        columns.append(trace(x1))
        if side > 0:
            outer_value = trace(x2)[0]
    left, right = columns
    wronskian = left[0]*right[1] - left[1]*right[0]
    return left[0]*outer_value/wronskian


def local_source_coefficients():
    """Heaviside source for the m component of b=d(P(x)Y(z) exp(im phi)dtheta)."""
    x, z, m = sp.symbols('x z m', real=True)
    w = sp.Symbol('w')
    p, dp, ddp, y, dy = sp.symbols('p dp ddp y dy')
    r, sn = 1+x, sp.sqrt(1-z*z)
    H, A, delta = r*r+z*z, r*r+1, x*x
    big = A*A-delta*sn**2
    shift = 2*r/big

    def radial(v):
        return sp.diff(v,x)+dp*sp.diff(v,p)+ddp*sp.diff(v,dp)

    def polar(v):
        return -sn*(sp.diff(v,z)+dy*sp.diff(v,y))

    def electric(b):
        return (-sp.I*H*b[0]/(big*sn)-shift*b[1],
                -sp.I*delta*H*b[1]/(big*sn)+shift*b[0],
                -sp.I*delta*sn*b[2]/H)

    def field(b):
        er, et, ep = electric(b)
        v = A/delta*(et+sp.I*ep/sn)-sp.I*sn*(er+ep/delta)-b[0]/delta-sp.I*b[1]/sn+b[2]
        return x**sp.Rational(3,2)*v/(2*sp.sqrt(2)*(r+sp.I*z))

    b = [-sp.I*m*p*y, 0, dp*y]
    assert sp.simplify(radial(b[0])+polar(b[1])+sp.I*m*b[2]) == 0
    er, et, ep = electric(b)
    time_b = [polar(ep)-sp.I*m*et, sp.I*m*er-radial(ep), radial(et)-polar(er)]
    a2 = (x+2+2/x)**2-1+z*z
    a1 = 2*(sp.I*(x-2/x)-z)-m*(4/x+4/x**2)
    source = a2*(sp.I*w*field(b)-field(time_b))+sp.I*a1*field(b)
    orders = [(0,0), (1,0), (2,0), (0,1), (1,1)]
    rows = []
    for i,j in orders:
        values = {v: int(k==i) for k,v in enumerate((p,dp,ddp))}
        values.update({v: int(k==j) for k,v in enumerate((y,dy))})
        rows.append(source.subs(values))
    assert source.subs({p:0, dp:0, ddp:1, y:0, dy:1}) == 0
    return orders, sp.lambdify((x,z,m,w), rows, 'numpy', cse=True)


def local_nodes(size, center, width):
    u, weights = roots_legendre(size)
    nodes = center+width*u
    v = 1-u*u
    bump = np.exp(1-1/v)
    first_log = -2*u/(v*v)
    jets = (bump, bump*first_log/width,
            bump*(first_log**2-2/v**2-8*u*u/v**3)/width**2)
    bary = (-1.)**np.arange(size)*np.sqrt(v*weights)
    differences = nodes[:,None]-nodes[None,:]
    np.fill_diagonal(differences, 1.)
    derivative = bary[None,:]/bary[:,None]/differences
    np.fill_diagonal(derivative, 0.)
    np.fill_diagonal(derivative, -derivative.sum(axis=1))
    return nodes, width*weights, jets, derivative


def angular_test_factor(m, frequency, polar_offset, z, quadrature):
    dim = 33 if quadrature else 27
    matrix = angular_matrix(m,frequency,1,dim,quadrature)
    if np.isreal(frequency):
        values, vectors = eigh(matrix, subset_by_index=(polar_offset,polar_offset))
        lam, v = values[0], vectors[:,0]
    else:
        values, vectors = eig(matrix)
        index = np.argsort(values.real)[polar_offset]
        lam, v = values[index], vectors[:,index]
        v = v/np.sqrt(v@v)
    v *= np.sign(v[polar_offset].real)
    alpha, beta = m+1, m-1
    jacobi_z, jacobi_w = roots_jacobi(dim+2, alpha, beta)
    angular_factor = np.zeros(z.size, dtype=v.dtype)
    for j, c in enumerate(v):
        norm = np.sqrt(jacobi_w@eval_jacobi(j,alpha,beta,jacobi_z)**2)
        angular_factor += c*eval_jacobi(j,alpha,beta,z)/norm
    angular_factor *= (1-z)**(alpha/2)*(1+z)**(beta/2)
    return lam, angular_factor


def local_moment(m, adjoint, orders, coefficients, polar_offset=0, polar_center=.03,
                 scale=None, observer=None):
    # A small coordinate box strictly inside the equatorial ergoregion.
    size = 82 if adjoint else 112
    x, wx, p, dx = local_nodes(size, .41, .075)
    z, wz, y, dz = local_nodes(size, polar_center, .095)
    frequency = m/2 if scale is None else m/2+1j/scale
    lam, angular_factor = angular_test_factor(m,frequency,polar_offset,z,adjoint)
    assert lam.real < m*m
    if scale is not None:
        assert m == 1 and polar_offset == 0 and observer < min(x)
        radial = kernel(scale, adjoint, observer, x)
    elif adjoint:
        # Solve for the synchronous outgoing column from large radius.
        frequency, start = m/2, 137.
        t0 = frequency*start
        c = signed_terms(1,1,frequency,0,lam,t0,22)
        amp = t0**(-1.5)*np.exp(1j*(t0+m*np.log(t0)))
        initial = amp*np.array([sum(c),(-1.5+1j*(t0+m))*sum(c)-sum(i*a for i,a in enumerate(c))])
        def rhs(logx,u):
            t = frequency*np.exp(logx)
            return u[1], (lam-(m+t)**2-2j*t)*u[0]
        shot = solve_ivp(rhs, (np.log(start),np.log(min(x))), initial, method='DOP853',
                         rtol=5e-13, atol=5e-16, dense_output=True)
        assert shot.success
        radial = shot.sol(np.log(x))[0]
    else:
        radial = np.array([right_column(1+a,lam,False,m) for a in x])
    result = 0j
    for (i,j), entry in zip(orders,coefficients(x[:,None],z[None,:],m,frequency)):
        factor = (radial/x)[:,None]*angular_factor[None,:]*entry
        if adjoint:
            for _ in range(i):
                factor = -dx@factor
            for _ in range(j):
                factor = -factor@dz.T
            result += (wx*p[0])@factor@(wz*y[0])
        else:
            result += (wx*p[i])@factor@(wz*y[j])
    theta, weights, shape, _ = local_nodes(size, 0., .06)
    return result*np.dot(weights*shape[0], np.exp(-1j*m*theta))/(2*np.pi)


def localized_tests(nu, lam, dilation, residue, ratio):
    orders, coefficients = local_source_coefficients()
    rows = []
    for m in (1,2):
        direct = local_moment(m, False, orders, coefficients)
        adjoint = local_moment(m, True, orders, coefficients)
        discrepancy = abs(adjoint/direct-1)
        print(f'Local exact data m={m}: Q={direct:.10g}, '
              f'direct/formal-adjoint relative difference={discrepancy:.3e}')
        assert abs(direct)>1e-9 and discrepancy<2e-7
        rows.append(direct*np.exp(-1j*m*np.array([.21,.52])))
        if m == 1:
            dipole = direct
    matrix = np.array(rows)
    normalized = abs(np.linalg.det(matrix))/(abs(matrix[0,0])*abs(matrix[1,0]))
    assert abs(normalized-2*np.sin(.31/2))<2e-13
    print(f'Local two-mode moment matrix determinant divided by row amplitudes: {normalized:.9g}')
    # Exchanging azimuthal translates cannot separate two levels at the
    # same m. Put the two input bumps at distinct polar angles instead.
    matrices = []
    for adjoint in (False, True):
        matrices.append(np.array([
            [local_moment(6, adjoint, orders, coefficients, offset, center)
             for center in (-.045,.09)] for offset in (0,1)]))
    fractions = [abs(np.linalg.det(a))/np.prod(np.linalg.norm(a,axis=1)) for a in matrices]
    entry_difference = np.max(abs(matrices[0]/matrices[1]-1))
    assert min(fractions)>.01 and entry_difference<1e-6
    print(f'm=6, ell=6,7: normalized local determinant {fractions[0]:.9g}, '
          f'maximum independent moment discrepancy {entry_difference:.3e}')
    # Use the same compact constrained datum as the input of the full
    # inhomogeneous radial inverse at two nonreal frequencies.
    observer = .215
    constant = dipole*residue*right_column(1+observer,lam,False)/(2j)
    for scale in (1e6,1e10):
        phase = mp.exp(mp.pi*nu+2j*nu*mp.log(scale))
        predicted = complex(-2*constant*phase/(1-(ratio*phase)**2))
        measurements = []
        for adjoint in (False,True):
            def measure(t):
                return local_moment(1, adjoint, orders, coefficients, scale=t, observer=observer)
            measurements.append(measure(float(dilation)*scale)-measure(scale))
        discrepancy = abs(measurements[1]/measurements[0]-1)
        error = abs(measurements[0]/predicted-1)
        assert discrepancy < 2e-6 and (scale < 1e10 or error < 2e-6)
        print(f'Localized physical dipole T={scale:.0e}: |Laplace difference|={abs(measurements[0]):.10g}, '
              f'complex prediction error {error:.3e}, independent discrepancy {discrepancy:.3e}')


def main():
    z, q = sp.symbols('z q')
    assert sp.cancel(-z/(1+q*z) - z/(1-q*z) + 2*z/(1-q**2*z**2)) == 0
    mp.mp.dps = 50
    lam = angular(1, 1, 1, .5, 43, False).real
    nu = mp.sqrt(1-lam)
    dilation = mp.exp(mp.pi/(2*nu))
    mass = mp.quad(lambda t: (mp.exp(-t/dilation)-mp.exp(-t))/t, [0, 1, dilation, mp.inf])
    assert abs(mass-mp.log(dilation)) < mp.mpf('1e-45')
    _, residue, ratio = matching_constants(1j*nu)
    x1, x2 = .84, 1.36
    multiplier = residue*right_column(1+x1, lam, False)*right_column(1+x2, lam, False)/(2j)
    zabs = mp.exp(mp.pi*nu)
    lower = 2*abs(multiplier)*zabs/(1+abs(ratio)**2*zabs**2)
    print(f'Dipole index {float(nu):.11f}, dilation {float(dilation):.9f}, '
          f'kernel difference lower bound {float(lower):.9g}, '
          f'Frullani quadrature residual {float(abs(mass-mp.log(dilation))):.3e}')
    for scale in (1e4, 1e7, 1e10, 1e13):
        phase = zabs*mp.exp(2j*nu*mp.log(scale))
        predicted = complex(-2*multiplier*phase/(1-(ratio*phase)**2))
        assert abs(predicted) >= float(lower)*(1-1e-12)
        pair = [kernel(float(dilation)*scale, original, x1, x2)
                - kernel(scale, original, x1, x2) for original in (False, True)]
        error = abs(pair[0]/predicted-1)
        agreement = abs(pair[1]/pair[0]-1)
        print(f'T={scale:.0e}, |difference|={abs(pair[0]):.10g}, '
              f'complex prediction relative error={error:.3e}, '
              f'two-shooting relative discrepancy={agreement:.3e}', flush=True)
        assert agreement < 3e-7
        if scale >= 1e10:
            assert error < 2e-6
    localized_tests(nu, lam, dilation, residue, ratio)


if __name__ == '__main__':
    main()
