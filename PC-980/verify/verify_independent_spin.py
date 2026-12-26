"""Causal evolution for a prescribed spin source and checks of the contour proof.

The time solver uses the round angular collocation operator. The real
inverse shoots the two homogeneous radial columns for each spheroidal level.
The same prescribed forcing is applied separately in both spin equations.
"""
import argparse

import numpy as np
import sympy as sp
from scipy.integrate import quad, simpson, solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import eig, eigh, solve
from scipy.special import j1, roots_jacobi, roots_legendre

from verify_causal_evolution import (
    frequency_nodes, outside_source_kernel, round_polynomials,
)
from verify_scattering import angular_L2, jost


SOURCE_START, SOURCE_END = .34, 1.24
CENTERS = np.array([-15., 16., 32.])
TEST_HALF_WIDTH = 1.35
TEST_BOXES = 8
TEST_FREQUENCY = .42


def bump(arg):
    arg = np.asarray(arg)
    out = np.zeros_like(arg, dtype=float)
    mask = abs(arg) < 1
    out[mask] = np.exp(1 - 1 / (1 - arg[mask]**2))
    return out


def forcing_time(t):
    return bump((t - 3) / 3) * (1 + .25j * np.sin(1.5*t))


def forcing_space(y, mu):
    """Spin component divided by its regular factor (1 - spin*cos(theta))."""
    y = np.asarray(y)[:, None]
    radial = bump((2*y - SOURCE_START - SOURCE_END)/(SOURCE_END - SOURCE_START))
    return radial * (1 + .36j*mu + .29*np.cos(3*y)*(1 - 2*mu**2))


def algebra():
    x, z, m, s, mu, lam = sp.symbols('x z m s mu lam', nonzero=True)
    a = x + 2 + 2/x
    k = z*a - m/x
    stationary = (k*k + 2*sp.I*s*x*sp.diff(k,x) - lam
                  - z**2*(1 - mu**2) - 2*s*z*mu + 2*m*z)
    a2 = a*a - 1 + mu**2
    a1 = -2*m*a/x + 2*m - 2*s*mu + 2*sp.I*s*(x - 2/x)
    a0 = m**2/x**2 + 2*sp.I*s*m/x
    assert sp.expand(stationary - (a2*z**2 + a1*z + a0 - lam)) == 0

    t, b, d, gamma, spin = sp.symbols('t b d gamma spin', nonzero=True)
    q = t + b + d/t
    phase = t + b*sp.log(t) - d/t
    assert sp.simplify(t*sp.diff(phase,t) - q) == 0
    derived = (gamma+sp.I*q)**2 + sp.I*t*sp.diff(q,t) + q**2 + 2*sp.I*spin*(t-d/t)
    expected = gamma**2 + 2*sp.I*gamma*(b+2*d/t)
    assert sp.simplify((derived-expected).subs(gamma,-sp.Rational(1,2)-spin)) == 0
    nu = sp.I*b-sp.Rational(1,2)-spin
    slow = (nu+sp.I*t)**2+sp.I*t+q**2+2*sp.I*spin*(t-d/t)
    assert sp.simplify(slow - nu**2 - b**2 - 2*d - 2*d*(b-sp.I*spin)/t - (d/t)**2) == 0
    print('Time operator and both signed end gauges: symbolic identities passed.')


def anticausal():
    errors = []
    for c in (.2, 1.7, 4.1):
        for z in (-.82-.61j, -.16j, .41-.34j, 1.41-1.13j):
            def integrand(u):
                return np.exp(-1j*z*u)*np.sqrt(c/u)*j1(2*np.sqrt(c*u))
            integral = sum(factor*quad(lambda u: part(integrand(u)), 0, np.inf,
                                       epsabs=2e-13, epsrel=2e-13, limit=400)[0]
                           for factor, part in ((1., np.real), (1j, np.imag)))
            errors.append(abs(1-integral-np.exp(1j*c/z)))
    from math import factorial
    for c in (.07, .4, 2.1):
        for u in (.01, .4, 3.2):
            direct = np.sqrt(c/u)*j1(2*np.sqrt(c*u))
            series = sum((-1)**j*c**(j+1)*u**j/(factorial(j)*factorial(j+1))
                         for j in range(40))
            assert abs(series-direct) < 2e-14
    assert max(errors) < 2e-12
    print(f'Anti-causal Bessel transform: 12 Laplace quadratures, '
          f'maximum absolute error {max(errors):.3e}.')


def jensen_disk():
    """Check the full-circle mean and upper half-disk Poisson majorization."""
    phase = 2*np.pi*(np.arange(8192)+.5)/8192
    circle = np.exp(1j*phase)
    errors, margins = [], []
    for zeros, slope in (([.11-.018j, -.5-.37j], .9),
                         ([.76-.009j, -.87-.02j, -.22-.72j], -2.6)):
        roots = np.array(zeros)
        def logmod(w):
            w = np.asarray(w)
            return -slope*w.imag + np.sum(np.log(abs(w[...,None]-roots)), axis=-1)
        log_a = max(abs(slope)+np.sum(np.log1p(abs(roots))),
                    np.sum(-np.log(abs(roots.imag)))+1)
        upper = log_a - logmod(circle)
        at_zero = log_a-logmod(0j)
        errors.append(abs(np.mean(upper) - at_zero - np.sum(np.log(abs(roots)))))
        for w in (-.45+.01j, .13+.36j, .42+1.e-9j, -.04+.47j):
            majorant = 2*log_a + np.mean((1-abs(w)**2)/abs(circle-w)**2*upper)
            actual = log_a-logmod(w)
            margins.append(majorant-actual)
            assert actual <= 8*log_a and majorant >= actual
    assert max(errors) < 3e-13
    print(f'Jensen disks with nearby lower-half-plane zeros: mean error '
          f'{max(errors):.3e}, minimum tested majorant margin {min(margins):.3f}.')


def signed_log(t):
    return np.log(abs(t)) + 1j*(np.angle(-1j*t) + np.pi/2)


def end_gauge(z, m, spin, end, matrix, t0, vertical):
    """Normalized end matrix along an affine contour in the signed t-plane."""
    size = len(matrix)
    ident = np.eye(size, dtype=complex)
    b, d = 2*z, z*(2*z-m)
    es = end*spin
    gamma, nu = -.5-es, -.5-es+1j*b
    direction = 1j if vertical else 1j + .58*np.sign(t0.real)
    length = 73. if vertical else 91.
    t = t0 + length*direction
    terms = [ident]
    for j in range(21 if vertical else 24):
        if vertical:
            value = (((nu-j)**2+b*b+2*d)*ident-matrix)@terms[j]
            if j:
                value += 2*d*(b-1j*es)*terms[j-1]/t
            if j >= 2:
                value += d*d*terms[j-2]/t**2
        else:
            value = (((gamma-j)**2+2j*b*(gamma-j))*ident-matrix)@terms[j]
            if j:
                value += 2j*d*(2*gamma-j+1)*terms[j-1]/t
        terms.append(value/(2j*(j+1)*t))
    initial = np.array([sum(terms), -sum(j*v for j,v in enumerate(terms))])
    def equation(rho, state):
        f, df = state.reshape(2,size,size)
        t = t0 + rho*direction
        if vertical:
            drift = 2*(nu+1j*t)
            potential = nu*nu+b*b+2*d+2*d*(b-1j*es)/t+(d/t)**2
        else:
            drift = 2*(gamma+1j*(t+b+d/t))
            potential = gamma*gamma+2j*gamma*(b+2*d/t)
        ddf = -drift*df-potential*f+matrix@f
        return direction/t*np.array([df,ddf]).ravel()
    ans = solve_ivp(equation,(length,0.),initial.ravel(),method='DOP853',
                    rtol=2e-12,atol=3e-14)
    assert ans.success
    f, df = ans.y[:,-1].reshape(2,size,size)
    logt = signed_log(t0)
    if vertical:
        fac = np.exp(1j*t0+nu*logt)
        derivative = 1j*t0+nu
    else:
        fac = np.exp(1j*(t0+b*logt-d/t0)+gamma*logt)
        derivative = 1j*(t0+b+d/t0)+gamma
    return fac*f, end*fac*(df+derivative*f)


def matrix_w(z, m, spin, matrix, vertical):
    left, dl = end_gauge(z,m,spin,-1,matrix,2*z-m,vertical)
    right, dr = end_gauge(z,m,spin,1,matrix,z,vertical)
    return left@dr-dl@right


def real_boundary_normalization():
    """Compare the full complex Wronskians with the absolute phases restored."""
    radius, magnitude = sp.symbols('radius magnitude', positive=True)
    b, product = sp.symbols('b product', real=True)
    for ray in (-1, 1):
        upper_log = sp.log(radius) + sp.I*sp.pi*int(ray < 0)
        for power in (sp.Rational(-3, 2), sp.Rational(1, 2)):
            signed = sp.I*(ray*radius + b*upper_log - product/(ray*radius)) + power*upper_log
            real = sp.I*(ray*radius + b*sp.log(radius) - ray*product/radius) + power*sp.log(radius)
            factor = sp.exp(sp.expand(signed - real + sp.pi*b*int(ray < 0)))
            assert sp.simplify(factor - sp.I**int(ray < 0)) == 0
    for frequency_sign in (-1, 1):
        for horizon_sign in (-1, 1):
            negatives = int(frequency_sign < 0) + int(horizon_sign < 0)
            omega = magnitude*frequency_sign
            assert sp.expand(2*omega*(1-negatives) - magnitude - omega*horizon_sign) == 0

    cases = (
        (1, .23, 1, 1), (1, .81, 2, -1), (-1, -.23, 1, -1), (-1, -.81, 2, 1),
        (0, .18, 1, -1), (0, -.18, 1, 1),
        (2, .99997, 2, 1), (-2, -.99997, 2, -1),
        (2, 1.00003, 2, 1), (-2, -1.00003, 2, -1),
    )
    maximum = 0.
    for m, omega, ell, spin in cases:
        signed_node = angular_L2(m, ell, omega, spin, 28, True)
        signed_w = matrix_w(complex(omega), m, spin, np.array([[signed_node]]), True)[0, 0]
        # The original radial equation uses positive real end variables.
        # Simultaneous reversal gives the negative-frequency columns by conjugation.
        ref_m = m if omega > 0 else -m
        ref_omega = abs(omega)
        ref_h = ref_m - 2*ref_omega
        real_node = angular_L2(ref_m, ell, ref_omega, spin, 34, False)
        left, right = [
            jost(ref_m, None, spin, end, end, real_node, True, 0., 4., 19,
                 frequency_pair=(ref_omega, ref_h), include_phase=True)
            for end in (-1, 1)
        ]
        real_w = left[0]*right[1] - left[1]*right[0]
        if omega < 0:
            real_w = real_w.conjugate()
        detuning = 2*omega - m
        negatives = int(omega < 0) + int(detuning < 0)
        predicted = 1j**negatives * np.exp(np.pi*(abs(omega) + omega*np.sign(detuning)))
        measured = np.exp(2*np.pi*omega)*signed_w/real_w
        error = abs(measured/predicted - 1)
        maximum = max(maximum, error)
        print(f'm={m:+d}, omega={omega:+.5f}, ell={ell}, spin={spin:+d}, '
              f'negative end rays={negatives}, relative complex error {error:.3e}.')
    assert maximum < 2e-8
    print(f'Exact branch and sign identities. Maximum relative complex Wronskian error {maximum:.3e}.')


def defective_blocks():
    """Compare a third-order Jordan matrix to Cauchy derivatives of scalar shots."""
    radius = .28
    points = np.exp(2j*np.pi*np.arange(14)/14)
    cases = ((.17-.018j,1,1),(.74+.22j,1,-1),(-.64-.031j,-1,-1))
    errors, det_errors = [], []
    for z, m, spin in cases:
        lam = 2.41+.21j
        jordan = lam*np.eye(3) + np.diag(np.ones(2),1)
        w = matrix_w(z,m,spin,jordan,True)
        scalars = np.array([matrix_w(z,m,spin,np.array([[lam+radius*p]]),False)[0,0]
                            for p in points])
        coeff = [np.mean(scalars/points**j)/radius**j for j in range(3)]
        ref = sum(np.diag(np.full(3-j,coeff[j]),j) for j in range(3))
        errors.append(np.linalg.norm(w-ref)/np.linalg.norm(ref))
        det_errors.append(abs(np.linalg.det(w)/coeff[0]**3-1))
    assert max(errors) < 3e-9 and max(det_errors) < 3e-9
    print(f'Jordan Wronskians along vertical vs slanted contours: '
          f'matrix error {max(errors):.3e}, determinant error {max(det_errors):.3e}.')


def time_solution(ny, nang, spin):
    y = np.linspace(-5,5,ny)
    dy = y[1]-y[0]
    x = np.exp(y)[:,None]
    mu, weights = roots_jacobi(nang,2,0)
    basis = round_polynomials(mu,nang)
    angular = basis.T@((np.arange(nang)[:,None]+1.5)**2*basis*weights)
    force = forcing_space(y,mu)
    a = (x+2+2/x)**2-1+mu**2
    drift = 1j*(-4/x-4/x**2-2*mu+2j*spin*(x-2/x))
    potential = 1/x**2+2j*spin/x
    def acceleration(t,u,v):
        second = np.zeros_like(u)
        second[3:-3] = ((u[6:]+u[:-6])/90-.15*(u[5:-1]+u[1:-5])
                        +1.5*(u[4:-2]+u[2:-4])-(49/18)*u[3:-3])/dy**2
        return (second - np.einsum('ij,yj->yi',angular,u) + potential*u
                + drift*v - forcing_time(t)*force)/a
    stop = CENTERS.max()+TEST_BOXES*TEST_HALF_WIDTH
    steps = int(np.ceil(stop/(1.5*dy)))
    times = np.linspace(0,stop,steps+1)
    dt = times[1]
    u,v = np.zeros((2,ny,nang),complex)
    signal = np.empty(len(times),complex)
    for j,t in enumerate(times):
        signal[j] = np.sqrt(3/8)*np.dot(weights,u[ny//2])
        if j == steps:
            break
        a1 = acceleration(t,u,v)
        v2 = v+dt*a1/2
        a2 = acceleration(t+dt/2,u+dt*v/2,v2)
        v3 = v+dt*a2/2
        a3 = acceleration(t+dt/2,u+dt*v2/2,v3)
        v4 = v+dt*a3
        a4 = acceleration(t+dt,u+dt*v3,v4)
        u += dt*(v+2*v2+2*v3+v4)/6
        v += dt*(a1+2*a2+2*a3+a4)/6
    spline = BSpline.basis_element(np.arange(TEST_BOXES+1),extrapolate=False)
    out = []
    for center in CENTERS:
        shift = center-times
        weight = np.nan_to_num(spline((shift/TEST_HALF_WIDTH+TEST_BOXES)/2))/(2*TEST_HALF_WIDTH)
        out.append(simpson(signal*weight*np.exp(-1j*TEST_FREQUENCY*shift),x=times))
    complex_z = np.array([.31+.51j, .61+.59j, -.27+.57j])
    moments = [simpson(signal*np.exp(1j*z*times), x=times) for z in complex_z]
    return np.array(out), np.array(moments)


def frequency_solution(refined):
    modes, nr, order = (7,64,14) if refined else (5,46,10)
    nang = modes+10
    mu, weights = roots_jacobi(nang+6,2,0)
    basis = round_polynomials(mu,nang)
    amat = (basis*(weights*mu))@basis.T
    bmat = (basis*(weights*mu**2))@basis.T
    nodes, qweights = roots_legendre(nr)
    y = (SOURCE_START+SOURCE_END+(SOURCE_END-SOURCE_START)*nodes)/2
    spatial = ((forcing_space(y,mu)*weights)@basis.T
               * (qweights*(SOURCE_END-SOURCE_START)/2)[:,None])
    w,dw = frequency_nodes(.375,order,7.5 if refined else 6.0,38 if refined else 30)
    t, qt = roots_legendre(80 if refined else 58)
    t = 3*(1+t)
    tf = np.exp(1j*np.outer(w,t))@(3*qt*forcing_time(t))
    # Third column uses the opposite radiation conditions in spin +1.
    amplitudes = np.zeros((len(w),3),complex)
    step = .30 if refined else .38
    for j,omega in enumerate(w):
        mat = np.diag((np.arange(nang)+1.5)**2 + omega**2-2*omega) + 2*omega*amat-omega**2*bmat
        eigs, vec = eigh(mat,subset_by_index=[0,modes-1])
        inputs = spatial@vec
        for k, level in enumerate(eigs):
            ret = outside_source_kernel(omega,level,y,1,step)
            adv = outside_source_kernel(omega,level,y,-1,step)
            # Complex conjugation reverses both the imaginary spin potential
            # and the radial phases. The angular reflection was made in mu.
            kernels = np.array([ret,adv.conjugate(),adv])
            amplitudes[j] += vec[0,k]*(kernels@inputs[:,k])
    filt = np.sinc(TEST_HALF_WIDTH*(w-TEST_FREQUENCY)/np.pi)**TEST_BOXES
    return (np.exp(-1j*np.outer(CENTERS,w))@((dw*tf*filt)[:,None]*amplitudes))/(2*np.pi)


def complex_response(z, spin, size):
    """Test the unfiltered upper-plane transfer on a prescribed radial pulse."""
    mu, wt = roots_jacobi(2*size+3,2,0)
    basis = round_polynomials(mu,size)
    angular = (basis*(wt*(2*z*mu-z*z*mu**2)))@basis.T
    angular += np.diag((np.arange(size)+1.5)**2+z*z-2*z)
    levels, vectors = eig(angular)
    yq, wy = roots_legendre(64)
    ys = (SOURCE_START+SOURCE_END+(SOURCE_END-SOURCE_START)*yq)/2
    spatial = (forcing_space(ys,mu)*wt)@basis.T
    rhs = solve(vectors, spatial.T)
    nodes, wtime = roots_legendre(92)
    ts = 3*(1+nodes)
    source_factor = np.dot(3*wtime,forcing_time(ts)*np.exp(1j*z*ts))
    yend = SOURCE_END+.16
    d = 2*z-1
    result = 0j
    for k, lam in enumerate(levels):
        mat = np.array([[lam]])
        left, dl = end_gauge(z,1,spin,-1,mat,d,True)
        right, dr = end_gauge(z,1,spin,1,mat,z*np.exp(yend),False)
        def equation(y,state):
            x = np.exp(y)
            K = (z*x+2*z+d/x)**2-lam+2j*spin*(z*x-d/x)
            return state[1], -K*state[0]
        sol = solve_ivp(equation,(yend,0.),[right.item(),dr.item()],dense_output=True,
                        method='DOP853',rtol=1.4e-12,atol=2e-14)
        assert sol.success
        r, rd = sol.sol(0.)
        wr = left.item()*rd-dl.item()*r
        kernel = left.item()*sol.sol(ys)[0]/wr
        result += vectors[0,k]*np.dot(wy*(SOURCE_END-SOURCE_START)/2,kernel*rhs[k])
    return source_factor*result


def round_weights():
    """Angular bandwidth and two integral powers used for the Hardy bound."""
    from verify_scattering import angular_matrix
    levels_checked = 0
    differences = []
    for m, spin, omega in ((1,1,.50),(1,-1,-1.04),(8,-1,3.89),(24,1,12.2)):
        size = 45
        ell = np.arange(max(abs(m),1),max(abs(m),1)+size)
        c = 16*(1+omega**2)
        a = angular_matrix(m,omega,spin,size,False) + c*np.eye(size)
        ref = angular_matrix(m,omega,spin,size,True) + c*np.eye(size)
        edges = abs(np.subtract.outer(ell,ell)) > 2
        assert np.max(abs(a[edges])) < 1e-12
        lams, S = eigh(ref)
        assert np.min(lams) > 0
        # Probe low columns at least 22 levels below the truncation edge.
        for k in (0,3,9):
            q = 1+ell[k]+.5-1j*omega
            v = np.eye(size,dtype=complex)[:,k]
            # Iterating the symmetric banded matrix independently avoids
            # contamination of low columns by powers of remote eigenvalues.
            a11 = v.copy()
            for _ in range(11):
                a11 = (a@a11)/abs(q)**2
            once = ref@a11
            eform = np.vdot(a11,once).real/abs(q)**2
            spec = np.dot(abs(S.T.conjugate()@a11)**2,lams)/abs(q)**2
            differences.append(abs(spec/eform-1))
            assert np.max(abs(a11[abs(ell-ell[k])>22]),initial=0) == 0
            levels_checked += 1
    assert max(differences) < 5e-13
    print(f'Angular powers for upper-plane estimate: {levels_checked} columns, '
          f'largest quadratic-form discrepancy {max(differences):.3e}.')


def cauchy_test():
    coarse = [time_solution(451,7,s) for s in (1,-1)]
    fine = [time_solution(901,10,s) for s in (1,-1)]
    time_coarse = np.array([a[0] for a in coarse]).T
    time_fine = np.array([a[0] for a in fine]).T
    freq_coarse = frequency_solution(False)
    freq_fine = frequency_solution(True)
    print('Test centers:', CENTERS)
    print('Time integrals of prescribed sources, columns +1,-1:', time_fine)
    print('Real inverse integrals, columns +1,-1,advanced +1:', freq_fine)
    err = np.max(abs(time_fine-freq_fine[:,:2]))
    et = np.max(abs(time_fine-time_coarse))
    ef = np.max(abs(freq_fine-freq_coarse))
    print(f'Time vs frequency {err:.3e}, time refinement {et:.3e}, '
          f'frequency refinement {ef:.3e}.')
    assert err < 2e-6 and et < 5e-6 and ef < 5e-6
    assert np.max(abs(freq_fine[0,:2])) < 5e-7
    assert abs(freq_fine[0,2]) > 1e-4 and abs(freq_fine[-1,2]) < 5e-7
    points = (.31+.51j, .61+.59j, -.27+.57j)
    laplace = np.array([[complex_response(z,s,8) for z in points] for s in (1,-1)])
    time_moments = np.array([a[1] for a in fine])
    err_complex = np.max(abs(laplace-time_moments))
    refine_complex = np.max(abs(time_moments-np.array([a[1] for a in coarse])))
    print('Complex transfer vs finite-time Laplace at three heights: '
          f'maximum absolute discrepancy {err_complex:.3e}, time refinement {refine_complex:.3e}.')
    assert err_complex < 1e-7 and refine_complex < 2e-6


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--real-normalization', action='store_true',
                        help='compare the signed-contour and positive-radius Wronskians')
    if parser.parse_args().real_normalization:
        real_boundary_normalization()
    else:
        algebra()
        anticausal()
        jensen_disk()
        defective_blocks()
        round_weights()
        cauchy_test()
