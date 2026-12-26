"""Round angular compression, the sign change of the radial constant, and the merging roots.

Compare the original Teukolsky equation shot on real radii, the equation for
the end correction integrated on complex contours, and explicit formulas.
The small-index synchronous tests allow a prescribed real separation level.
"""
import mpmath as mp
import numpy as np
import sympy as sp
from fractions import Fraction
from math import isqrt
from scipy.integrate import simpson, solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import eigh, expm_frechet
from scipy.special import roots_jacobi, roots_legendre

from verify_causal_evolution import frequency_nodes, outside_source_kernel, round_polynomials
from verify_independent_spin import bump, end_gauge
from verify_scattering import angular_matrix, jost


def exact_checks():
    z, w = sp.symbols("z w", real=True)
    density = 3*(1-z)**2/8
    moments = [sp.integrate(z**j*density, (z, -1, 1)) for j in range(3)]
    assert moments == [1, -sp.Rational(1, 2), sp.Rational(2, 5)]
    lam = sp.Rational(9, 4) + w**2*(1-moments[2]) + 2*w*(moments[1]-1)
    constant = (lam-sp.Rational(1, 4))**2 + 4*w*(1-w)
    polynomial = sp.Poly(25*constant, w)
    assert polynomial.all_coeffs() == [9, -90, 185, -200, 100]
    assert constant.subs(w, 2) == -sp.Rational(136, 25)
    isolations = polynomial.intervals(eps=sp.Rational(1, 10**10))
    assert len(isolations) == 2 and all(n == 1 for _, n in isolations)
    roots = [float((a+b)/2) for (a,b), _ in isolations]
    assert 1 < roots[0] < 2 < roots[1] < 8
    for omega in (0., .5, 1., 2., 6., 8.):
        val = float(lam.subs(w, omega))
        for quad in (True, False):
            assert abs(angular_matrix(1, omega, 1, 1, quad)[0,0]-val) < 2e-13

    x, m, d0 = sp.symbols("x m d0", nonzero=True, real=True)
    k = w*x + 2*w + (2*w-m)/x
    dy = lambda f: x*sp.diff(f, x)
    h = k-d0/(2*k)
    radial_c = d0**2+4*w*(m-w)
    u, du = sp.symbols("u du")
    for s in (-1, 1):
        logarithmic = dy(k)/(2*k)-sp.I*s*h
        potential = k**2-d0-sp.Rational(1,4)+2*sp.I*s*dy(k)
        assert sp.cancel(dy(logarithmic)+logarithmic**2+potential+radial_c/(4*k**2)) == 0
        v = (d0-2*k*k-sp.I*s*dy(k))*u+2*sp.I*s*k*du
        derivative = dy(v)+sp.diff(v,u)*du-sp.diff(v,du)*potential*u
        assert sp.cancel(derivative-dy(k)*v/(2*k)-sp.I*s*(h*v+radial_c*u/(2*k))) == 0
    print("Exact round moments, quartic, C(2)=-136/25, companion and factorized residual passed.")
    print("Two simple real roots in", isolations)
    return [float(r) for r in sp.nroots(polynomial, n=25) if r.is_real]


def raw_column(m, w, detuning, s, end, level, y):
    return jost(m, None, s, end, end, level, True, y, 4., 19,
                frequency_pair=(w, -detuning), include_phase=True)


def contour_column(m, w, detuning, s, end, level, y):
    t = (w*np.exp(y)) if end == 1 else (detuning*np.exp(-y))
    # Here w and detuning are positive, so this is also the real normalization.
    u, du = end_gauge(complex(w), m, s, end, np.array([[level]]), complex(t), end == -1)
    return np.array([u.item(), du.item()])


def det(left, right):
    return left[0]*right[1]-left[1]*right[0]


def constant_crossings(roots):
    diagnostics = []
    exact_errors = []
    kernel_ratios = []
    m = 1
    for omega in [roots[0]-.014, roots[0], roots[0]+.025, 2., 4.,
                  roots[1]-.03, roots[1], roots[1]+.03]:
        d = 2*omega-m
        level = 2.25-3*omega+.6*omega**2
        d0 = level-.25
        c = d0*d0+4*omega*(m-omega)
        kmin = 2*omega+2*np.sqrt(omega*d)
        for spin in (-1, 1):
            y1, y2 = -.37, .54
            values = []
            for method in (raw_column, contour_column):
                left = method(m,omega,d,spin,-1,level,y1)
                right = method(m,omega,d,spin,1,level,y1)
                wr = det(left,right)
                source = method(m,omega,d,spin,1,level,y2)
                values.append(np.array([wr,left[0]*source[0]/wr,left[1]*source[0]/wr]))
            errors = abs(values[0]/values[1]-1)
            diagnostics.extend(errors)
            wr, kernel, _ = values[1]
            if omega in roots:
                gamma = 2*np.sqrt(omega*(omega-m))
                phase = 2*omega*np.log(omega*d) + np.sign(d0)*np.arctan2(gamma,2*omega)
                exact_errors.append(abs(wr/(2j*np.exp(1j*phase))-1))
            if c < -1e-8:
                floor = 2/np.sqrt(1+(-c)/(2*kmin*kmin-d0)**2)
                assert floor-2e-8 <= abs(wr) <= 2+2e-8
                k = lambda y: omega*np.exp(y)+2*omega+d*np.exp(-y)
                ratio = abs(kernel)*kmin**2/np.sqrt(k(y1)*k(y2))
                kernel_ratios.append(ratio)
                assert ratio < 4
            elif c > 1e-8:
                assert abs(wr) >= 2-2e-8
    assert max(diagnostics) < 2e-7 and max(exact_errors) < 1e-8
    print(f"16 spin/frequency pairs across both roots. Maximum relative discrepancy of "
          f"Wronskian, kernel and its observation derivative {max(diagnostics):.3e}.")
    print(f"Explicit C=0 complex Wronskian error {max(exact_errors):.3e}; "
          f"maximum observed dimensionless C<0 kernel {max(kernel_ratios):.7f}.")
    # The coincident special roots gamma=d0=0 allow no division by gamma.
    endpoint_errors = []
    for spin in (-1, 1):
        cols = [raw_column(1,1.,1.,spin,e,.25,.2) for e in (-1,1)]
        endpoint_errors.append(abs(det(*cols)/(2j)-1))
    assert max(endpoint_errors) < 1e-8
    # Stress the reduction at its smallest admitted k_min. The choice of d0
    # maximizes the rotation for fixed gamma and k_min.
    low_m, low_k = -5, 1.
    w = low_k**2/(2*(np.hypot(low_k-low_m,low_k)+low_k-low_m))
    d = 2*w-low_m
    assert abs(2*w+2*np.sqrt(w*d)-low_k) < 1e-14
    gamma2 = 4*w*(w-low_m)
    d0 = gamma2/(2*low_k**2)
    floor = 2/np.sqrt(1+(gamma2-d0**2)/(2*low_k**2-d0)**2)
    results = []
    for method in (raw_column,contour_column):
        cols = [method(low_m,w,d,-1,e,.25+d0,0.) for e in (-1,1)]
        results.append(det(*cols))
    assert floor < abs(results[0]) < 2+1e-9
    assert abs(results[0]/results[1]-1) < 1e-8
    print(f"Coincident special roots, complex error {max(endpoint_errors):.3e}; "
          f"k_min=1 stress test gives |W|={abs(results[0]):.8f}, floor {floor:.8f}.")


def merged_coefficients(m, spin, end, side, mu):
    p = 1 if end == 1 else side
    z = mp.mpc(0,-2*p)
    kap = 1j*m-end*spin
    v = mp.mpf('.5')-kap
    if mu == 0:
        b = -z**v/mp.gamma(v)
        return b*(mp.log(z)+mp.digamma(v)+2*mp.euler), b
    plus = z**(v+mu)*mp.gamma(-2*mu)/mp.gamma(v-mu)
    minus = z**(v-mu)*mp.gamma(2*mu)/mp.gamma(v+mu)
    return plus+minus, mu*(plus-minus)


def merging_indices():
    mp.mp.dps = 75
    m = 1
    match_errors, asymptotic_errors = [], []
    products = []
    scenarios = [(25.,0.), (32.,1.e-6), (42.,.025), (85.,.06),
                 (np.pi/.045,.045j), (np.pi/.02-.8,.02j)]
    for S0, index in scenarios:
        for side, spin in [(-1,-1),(1,1)]:
            eps = mp.exp(-S0)
            # Preserve the small detuning separately, including below machine epsilon.
            d = side*4*eps/(mp.sqrt(m*m+8*side*eps)+m)
            w_mp = (m+d)/2
            w, detuning = float(w_mp), float(d)
            mu = mp.mpc(index)
            level = float(mp.re(m*m+mu**2 + mp.mpf('.37')*d))
            ymatch = float(mp.log(abs(d)/w_mp)/2)
            raw = [raw_column(m,w,detuning,spin,e,level,ymatch) for e in (-1,1)]
            log = [jost(m,None,spin,e,e,level,False,ymatch,5.,16,
                        frequency_pair=(w,-detuning),include_phase=True) for e in (-1,1)]
            w_raw, w_log = det(*raw), det(*log)
            # The two real end phases use the same positive radial variable.
            match_errors.append(abs(w_raw/w_log-1))
            al, bl = merged_coefficients(m,spin,-1,side,mu)
            ar, br = merged_coefficients(m,spin,1,side,mu)
            S = -mp.log(abs(w_mp*d))
            sinhc = mp.sinh(mu*S)/mu if mu else S
            predicted = (al*br+bl*ar)*mp.cosh(mu*S)-(bl*br+mu**2*al*ar)*sinhc
            asymptotic_errors.append(float(abs(w_raw/predicted-1)))
            products.append(complex(mu*S))
            al0, bl0 = merged_coefficients(m,spin,-1,side,mp.mpf(0))
            ar0, br0 = merged_coefficients(m,spin,1,side,mp.mpf(0))
            imaginary = mp.im(al0/bl0+ar0/br0)
            assert abs(imaginary+mp.pi*((side+1)/2+mp.tanh(mp.pi*m))) < mp.mpf('1e-65')
    assert max(match_errors) < 1e-7 and max(asymptotic_errors) < 2e-5
    print(f"Twelve merged-index radial models, real mu*S in "
          f"{sorted(set(z.real for z in products if not z.imag))} and imaginary parts "
          f"{sorted(set(z.imag for z in products if z.imag))}. "
          f"Maximum independent complex discrepancy {max(match_errors):.3e}; "
          f"maximum relative error against matched determinant {max(asymptotic_errors):.3e}.")


CENTERS = np.array([-9., 8.4, 16.1])
WIDTH, BOXES, CARRIER = 1.15, 6, 1.95
ROW = np.array([1., .2j, -.35])


def time_pulse(t):
    return bump((t-2.5)/2.5)*np.exp(-1j*CARRIER*t)


def time_pairings(size, ny):
    # Solve with the inverse of the compressed mass for each radius.
    # The independent radial inverse below builds the pencil by a recurrence.
    nodes, weights = roots_jacobi(size+3, 2, 0)
    polynomials = round_polynomials(nodes,size)
    z = (polynomials*(weights*nodes))@polynomials.T
    z2 = (polynomials*(weights*nodes**2))@polynomials.T
    z2vals, basis = eigh(z2)
    z = basis.T@z@basis
    angular = (basis.T*np.arange(1.5,1.5+size)**2)@basis
    y = np.linspace(-4.4,4.4,ny)
    x = np.exp(y)[:,None]
    dy = y[1]-y[0]
    mass_inv = 1/((x+2+2/x)**2-1+z2vals)
    drift = 1j*(-4/x-4/x**2+2j*(x-2/x))
    static = 1/x**2+2j/x
    space = bump((y-.75)/.37)[:,None]*(basis.T@ROW[:size])
    def acceleration(t,u,v):
        second = np.zeros_like(u)
        second[3:-3] = ((u[:-6]+u[6:])/90-.15*(u[1:-5]+u[5:-1])
                        +1.5*(u[2:-4]+u[4:-2])-49/18*u[3:-3])/dy**2
        return mass_inv*(second+static*u-u@angular+drift*v-2j*(v@z)-time_pulse(t)*space)
    stop = CENTERS[-1]+BOXES*WIDTH
    times = np.linspace(0,stop,1+int(np.ceil(stop/(1.4*dy))))
    dt = times[1]
    signal = np.empty(len(times),complex)
    u, v = np.zeros((2,ny,size),complex)
    for j, t in enumerate(times):
        signal[j] = np.dot(basis[0],u[ny//2])
        if j+1 == len(times):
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
    spline = BSpline.basis_element(np.arange(BOXES+1),extrapolate=False)
    pairs = []
    for tau in CENTERS:
        delay = tau-times
        weight = np.nan_to_num(spline((delay/WIDTH+BOXES)/2))/(2*WIDTH)
        pairs.append(simpson(signal*weight*np.exp(-1j*CARRIER*delay),x=times))
    return np.array(pairs)


def spectral_pairings(size, refined):
    radial, weights = roots_legendre(50 if refined else 35)
    y = .75+.37*radial
    radial_input = .37*weights*bump(radial)
    nodes, weights = roots_legendre(84 if refined else 60)
    times = 2.5*(1+nodes)
    w, dw = frequency_nodes(.375,10 if refined else 7,
                            10.5 if refined else 9.,36 if refined else 26)
    tf = np.exp(1j*np.outer(w,times))@(2.5*weights*time_pulse(times))
    samples = np.zeros(len(w),complex)
    for j, omega in enumerate(w):
        levels, vec = eigh(angular_matrix(1,omega,1,size,False))
        coefficients = vec.T@ROW[:size]
        for k, level in enumerate(levels):
            kernel = outside_source_kernel(omega,level,y,1,.30 if refined else .42)
            samples[j] += vec[0,k]*coefficients[k]*np.dot(kernel,radial_input)
    filt = np.sinc(WIDTH*(w-CARRIER)/np.pi)**BOXES
    return np.exp(-1j*np.outer(CENTERS,w))@(dw*tf*samples*filt)/(2*np.pi)


def causal_comparison():
    for size in (1,3):
        coarse = time_pairings(size,401)
        physical = time_pairings(size,651)
        freq_coarse = spectral_pairings(size,False)
        spectral = spectral_pairings(size,True)
        error = np.max(abs(physical-spectral))
        ref_time = np.max(abs(physical-coarse))
        ref_freq = np.max(abs(spectral-freq_coarse))
        assert error < 1e-6 and abs(spectral[0]) < 2e-7 and abs(physical[-1]) > 1e-7
        print(f"Round cutoff dimension {size}, positive-time modulus {abs(physical[1]):.7e}, "
              f"maximum time/radial inverse error {error:.3e}, refinements "
              f"{ref_time:.3e}, {ref_freq:.3e}, precursory pairing {abs(spectral[0]):.3e}.")


def calculus():
    errors = []
    gap = 2.**-44
    for omega, toy in [(1.1,False), (.5,True)]:
        def mat(w):
            if toy:
                return np.array([[2.,w-.5],[w-.5,2.+gap]])
            return angular_matrix(1,w,-1,4,True)
        # Independent fourth-order spectral finite difference and Gaussian
        # Fourier functional calculus using the Frechet derivative of exp.
        a = mat(omega)
        slope = (mat(omega+1)-mat(omega-1))/2
        width, shift = 3.2, .25
        def spectral(w):
            lam, q = eigh(mat(w))
            return (q*(np.exp(-.5*(lam/width)**2)*np.cos(shift*lam)))@q.T
        step = .001
        reference = (8*(spectral(omega+step)-spectral(omega-step))
                     -spectral(omega+2*step)+spectral(omega-2*step))/(12*step)
        nodes, weights = roots_legendre(192)
        integrated = np.zeros_like(a,dtype=complex)
        for xi, weight in zip(4*nodes,4*weights):
            fourier = width/(2*np.sqrt(2*np.pi))*sum(
                np.exp(-.5*width**2*(xi-sign*shift)**2) for sign in (-1,1))
            integrated += weight*fourier*expm_frechet(1j*xi*a,1j*xi*slope,compute_expm=False)
        errors.append(np.linalg.norm(integrated-reference,ord=2))
    assert max(errors) < 1e-8
    print(f"Angular functional calculus, compressed spin pencil and gap 2^-44, "
          f"maximum operator-norm derivative discrepancy {max(errors):.3e}.")


def dephasing_intervals():
    """Exact enclosures of pi*(delta_phys+delta_n)/(2*(lambda_n-lambda_phys))."""
    from verify_angular_enclosures import inertia
    Q = Fraction
    w = Q(1,2)
    lo = Q("0.85260844621473189195115763793245")
    hi = Q("0.85260844621473189195115763793246")
    assert inertia(w,lo,42,True) == 0 and inertia(w,hi,42,False) == 1
    scale = 10**45
    def sqrt_bounds(x):
        n = isqrt(x.numerator*scale**2//x.denominator)
        assert Q(n,scale)**2 <= x < Q(n+1,scale)**2
        return Q(n,scale), Q(n+1,scale)
    def atan_bounds(n):
        terms = [Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(49)]
        return sum(terms[:-1]), sum(terms)
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
    tangent = Q(1,5)
    for _ in range(2):
        tangent = 2*tangent/(1-tangent**2)
    assert (tangent-Q(1,239))/(1+tangent/239) == 1
    assert 3 < pi_lo < pi_hi < Q(22,7)
    dp_lo, dp_hi = sqrt_bounds(1-hi)[0], sqrt_bounds(1-lo)[1]
    # Rational hyperbolic bounds for the exact minimum of |f(z)-f(-z)|.
    def rounded(q, upper):
        fine = 10**21
        num = (q*fine).__ceil__() if upper else (q*fine).__floor__()
        return Q(num, fine)
    def hyp(x, odd, upper):
        order = int(odd)
        term = x if odd else Q(1)
        total = term
        for _ in range(28):
            term *= x*x/((order+1)*(order+2))
            order += 2
            total += term
        following = term*x*x/((order+1)*(order+2))
        ratio = x*x/((order+3)*(order+4))
        assert 0 < ratio < 1
        return rounded(total+following/(1-ratio) if upper else total,upper)
    pi0, pi1 = rounded(pi_lo,False), rounded(pi_hi,True)
    v0, v1 = rounded(dp_lo,False), rounded(dp_hi,True)
    cp0, cp1 = hyp(pi0*(1+v0),False,False), hyp(pi1*(1+v1),False,True)
    cm0, cm1 = hyp(pi0*(1-v1),False,False), hyp(pi1*(1-v0),False,True)
    def special_c(lam):
        return (lam-Q(1,4))**2+1
    def squared_floor(p,v,cp,cm,lam,other_p,other_m,upper):
        ex = hyp(p,False,upper)+hyp(p,True,upper)
        sh = hyp(2*p*v,True,upper)
        return ex**2*sh**2*special_c(lam)*cp*cm/(4*(other_p**2+other_m**2)**2)
    k_lo = squared_floor(pi0,v0,cp0,cm0,lo,cp1,cm1,False)
    k_hi = squared_floor(pi1,v1,cp1,cm1,hi,cp0,cm0,True)
    assert Q("0.58008123768")**2 < k_lo <= k_hi < Q("0.58008123769")**2
    za, zb, zc, zd, z = sp.symbols('a b c d z')
    f = lambda t: (za*t+zb)/(zc*t+zd)
    assert sp.cancel(f(z)-f(-z)-2*z*(za*zd-zb*zc)/(zd**2-zc**2*z**2)) == 0
    print("Exact Mobius identity and rational opposite-phase minimum in "
          "(0.58008123768, 0.58008123769).")
    out = []
    for dim in (1,2,3,4):
        lower, upper = Q(4,5), Q(19,20)
        # Avoid a zero pivot at the exact rank-one eigenvalue.
        if dim == 1:
            lower = upper = Q(9,10)
        else:
            assert inertia(w,lower,dim,False) == 0 and inertia(w,upper,dim,False) == 1
            for _ in range(123):
                mid = (lower+upper)/2
                if inertia(w,mid,dim,False):
                    upper = mid
                else:
                    lower = mid
        dn_lo, dn_hi = sqrt_bounds(1-upper)[0], sqrt_bounds(1-lower)[1]
        assert lower > hi
        left = pi_lo*(dp_lo+dn_lo)/(2*(upper-lo))
        right = pi_hi*(dp_hi+dn_hi)/(2*(lower-hi))
        dec_lo = (left*10**8).__floor__()
        dec_hi = (right*10**8).__ceil__()
        # Convert only after rounding outwards exactly.
        print(f"Round dimension {dim}: {dec_lo}/10^8 < S_n < {dec_hi}/10^8")
        out.append((dim,float((lower+upper)/2),float((left+right)/2),dec_lo,dec_hi))
    return float((lo+hi)/2), out


def angular_quadrature(dim):
    """Independent high-precision Jacobi quadrature in an orthonormal basis."""
    z, wt = mp.gauss_quadrature(dim+2,"jacobi",2,0)
    basis = mp.matrix(dim,dim+2)
    potential = []
    for k in range(dim+2):
        potential.append(wt[k]*((1-z[k]**2)/4+z[k]-1))
        for j in range(dim):
            basis[j,k] = mp.sqrt(mp.mpf(2*j+3)/8)*mp.jacobi(j,2,0,z[k])
    angular = basis*mp.diag(potential)*basis.T
    for j in range(dim):
        angular[j,j] += (j+mp.mpf('1.5'))**2
    return mp.eigsy(angular,eigvals_only=True)[0]


def reflection_coefficients(level):
    delta = mp.sqrt(1-mp.mpf(level))
    mu = 1j*delta
    def coeff(p, kap):
        z = mp.mpc(0,-2*p)
        v = mp.mpf('.5')-kap
        return (z**(v+mu)*mp.gamma(-2*mu)/mp.gamma(v-mu),
                z**(v-mu)*mp.gamma(2*mu)/mp.gamma(v+mu))
    al, bl = coeff(-1,1+1j)
    ai, bi = coeff(-1,1-1j)
    ao, bo = coeff(1,-1+1j)
    return -al*ai, bl*bi, al*ao, -bl*bo


def limiting_reflection(level, S):
    a,b,c,d = reflection_coefficients(level)
    zeta = mp.exp(-2j*mp.sqrt(1-mp.mpf(level))*S)
    return complex((a*zeta+b)/(c*zeta+d))


def direct_reflection(dim, S, *, trial_basis=None):
    # v=log(x/|d|) runs from 0 to S between unit end variables. Thus even
    # when exp(-S) underflows the two analytic end coordinates remain regular.
    eps = np.exp(-S)
    d = -4*eps/(1+np.sqrt(1-8*eps))
    w = (1+d)/2
    if trial_basis is not None:
        pencil = angular_matrix(1, w, 1, trial_basis.shape[0], False)
        compressed = trial_basis.T @ pencil @ trial_basis
        lam = eigh(compressed, eigvals_only=True, subset_by_index=[0, 0])[0]
    elif dim is None:
        lam = eigh(angular_matrix(1,w,1,24,True),eigvals_only=True,subset_by_index=[0,0])[0]
    else:
        lam = eigh(angular_matrix(1,w,1,dim,False),eigvals_only=True,subset_by_index=[0,0])[0]
    matrix = np.array([[lam]])
    def trace(spin, end, argument, vertical):
        u, du = end_gauge(complex(w),1,spin,end,matrix,complex(argument),vertical)
        return np.array([u.item(),du.item()])
    left = trace(1,-1,-1,True)
    right_out = trace(1,1,1,False)
    right_in = np.conj(trace(-1,1,1,True))
    def ode(v,state):
        tl, tr = np.exp(-v), np.exp(v-S)
        k = 2*w+tr-tl
        return state[1], -(k*k-lam+2j*(tr+tl))*state[0]
    result = solve_ivp(ode,(0,S),left,method='DOP853',rtol=2e-12,atol=3e-14)
    assert result.success
    observed = result.y[:,-1]
    return -det(observed,right_in)/det(observed,right_out)


def synchronous_cutoff():
    mp.mp.dps = 70
    physical, cases = dephasing_intervals()
    lam = mp.mpf("0.852608446214731891951157637932455")
    quad_node = angular_quadrature(18)
    assert abs(quad_node-lam) < mp.mpf('5e-33')
    for dim, _, _, lower, upper in cases:
        node = angular_quadrature(dim)
        length = mp.pi*(mp.sqrt(1-quad_node)+mp.sqrt(1-node))/(2*(node-quad_node))
        assert lower < length*10**8 < upper
    print("Independent 70-digit Jacobi quadrature verifies all four rational log-length intervals.")
    a,b,c,d = reflection_coefficients(lam)
    floor = 2*abs(a*d-b*c)/(abs(c)**2+abs(d)**2)
    zeta = 1j*(d/abs(d))/(c/abs(c))
    f = lambda z: (a*z+b)/(c*z+d)
    assert abs(floor-abs(f(zeta)-f(-zeta))) < mp.mpf('1e-65')
    assert mp.mpf('0.58008123768') < floor < mp.mpf('0.58008123769')
    print("Independent gamma evaluation at the angular bracket midpoint:",mp.nstr(floor,22))
    for dim, truncated, S, _, _ in cases[:2]:
        outputs = [direct_reflection(None,S), direct_reflection(dim,S)]
        predictions = [limiting_reflection(physical,S), limiting_reflection(truncated,S)]
        errs = np.abs(np.array(outputs)-predictions)
        gap = abs(outputs[0]-outputs[1])
        print(f"Dimension {dim} first opposite phase, original radial reflection "
              f"difference {gap:.9f}, maximum complex matched-coefficient error {max(errs):.3e}.")
        assert gap > .01 and max(errs) < 3e-5


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--synchronous-cutoff"]:
        synchronous_cutoff()
    elif not sys.argv[1:]:
        constant_crossings(exact_checks())
        merging_indices()
        causal_comparison()
        calculus()
    else:
        raise SystemExit("Use verify_galerkin.py or verify_galerkin.py --synchronous-cutoff")
