"""Two numerical calculations of the electromagnetic superradiant flux gain.

The first integrates two small Jost modes and applies spin reversal. The
second integrates the original radial equation directly for a single spin.
They use different angular matrices and different end expansions.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
from scipy.special import eval_jacobi, roots_jacobi


def angular_matrix(m, w, s, size, quadrature):
    lowest = max(abs(m), abs(s))
    levels = np.arange(lowest, lowest+size)
    diagonal = (levels+.5)**2 + w*w - 2*m*w
    if quadrature:
        alpha, beta = abs(m+s), abs(m-s)
        z, weights = roots_jacobi(size+2, alpha, beta)
        basis = np.array([eval_jacobi(j, alpha, beta, z) for j in range(size)])
        basis *= np.sqrt(weights)[None, :]
        basis /= np.linalg.norm(basis, axis=1)[:, None]
        matrix = np.diag(diagonal)+(basis*(2*s*w*z-w*w*z*z))@basis.T
    else:
        # Three-term recurrence for multiplication by cos(theta) in
        # spin-weighted spherical harmonics. Keep a guard row for z^2.
        extended = np.arange(lowest, lowest+size+1, dtype=float)
        z = np.diag(-m*s/(extended*(extended+1)))
        j = extended[1:]
        edge = np.sqrt((j*j-m*m)*(j*j-s*s))/(j*np.sqrt(4*j*j-1))
        z += np.diag(edge,1)+np.diag(edge,-1)
        matrix = np.diag(diagonal)+(2*s*w*z-w*w*(z@z))[:-1,:-1]
    return matrix


def angular_L2(m, ell, w, s, size, quadrature):
    matrix = angular_matrix(m, w, s, size, quadrature)
    idx = ell-max(abs(m), abs(s))
    return eigvalsh(matrix,subset_by_index=[idx,idx])[0]


def jost(m, fraction, s, end, phase, L2, raw, match, scale, order,
         frequency_pair=None, include_phase=False):
    if frequency_pair is None:
        w = fraction*m
        h = (1-2*fraction)*m
    else:
        w, h = frequency_pair
    b, eta = 2*w, w*h
    if frequency_pair is None:
        t = scale*(1+L2)+55
    else:
        t = scale*(1+abs(L2)+abs(b)+abs(eta)**.5)+70
    offset = end*b
    radial_phase, radial_spin = phase, s
    if h < 0 and end == -1:
        # Above synchrony k is positive at both ends and k' reverses.
        offset, radial_phase, radial_spin = b, -phase, -s
    gamma = -.5-s*phase
    terms = [1+0j]
    for j in range(order):
        a = (gamma-j)**2-L2+2j*radial_phase*offset*(gamma-j)
        if raw:
            # Phase t+offset*log(t), with the eta/t phase expanded in
            # the coefficients. This gives a four-term recurrence.
            a -= 2*eta
            n = a*terms[j]
            if j:
                n += (2j*radial_spin-2*offset)*eta*terms[j-1]/t
            if j >= 2:
                n += eta**2*terms[j-2]/t**2
        else:
            n = a*terms[j]
            if j:
                n += 2j*radial_phase*eta*(j-1-2*gamma)*terms[j-1]/t
        terms.append(n/(2j*radial_phase*(j+1)*t))
    value = sum(terms)
    phase_gradient = t+offset if raw else t+offset-eta/t
    derivative = end*((gamma+1j*radial_phase*phase_gradient)*value
                      -sum(i*a for i,a in enumerate(terms)))
    start = np.log(t/w if end==1 else abs(h)/t)
    exponent = s+.5
    if raw:
        derivative -= exponent*value
        lam = L2-exponent**2

        def ode(y, data):
            x = np.exp(y)
            # Stable evaluation of (r^2+1)*omega-m near r=1.
            K = w*x*x+2*w*x-h
            potential = (K/x)**2-2j*s*K/x+4j*s*w*(1+x)-lam
            return [data[1], -(2*s+1)*data[1]-potential*data[0]]
    else:
        def ode(y, data):
            x = np.exp(y)
            k = w*x+b-h/x
            slope = w*x+h/x
            return [data[1], (L2-k*k-2j*s*slope)*data[0]]
    state = np.array([value,derivative])
    factor = t**gamma
    if include_phase:
        initial_phase = t + offset*np.log(t)
        if not raw:
            initial_phase += eta/t
        factor *= np.exp(1j*radial_phase*initial_phase)
    # Raw R can change by many orders of magnitude through a long throat.
    # Reset its scale on short log-radius segments in the endpoint tests.
    nsteps = (max(1, int(np.ceil(abs(match-start)/1.5)))
              if raw and frequency_pair is not None else 1)
    stops = np.linspace(start,match,nsteps+1)
    for a, z in zip(stops[:-1],stops[1:]):
        reset = max(abs(state)) if nsteps>1 else 1.
        factor *= reset
        result = solve_ivp(ode, (a,z), state/reset, method='DOP853',
                           rtol=4e-12, atol=8e-14)
        if not result.success:
            raise RuntimeError(result.message)
        state = result.y[:,-1]
    value, derivative = state
    if raw:
        factor *= np.exp(exponent*(match-start))
        derivative += exponent*value
    return factor*np.array([value,derivative])


def log_gain(m, ell, fraction, raw, scale):
    w, h = fraction*m, (1-2*fraction)*m
    b = 2*w
    slope = np.sqrt(b*b+4*w*h)
    match = np.log(2*h/(b+slope))
    L2 = angular_L2(m,ell,w,-1,27 if raw else 34,quadrature=not raw)
    left = jost(m,fraction,-1,-1,-1,L2,raw,match,scale,15 if raw else 12)
    right = jost(m,fraction,-1 if raw else 1,1,1,L2,raw,match,scale,15 if raw else 12)
    if not raw:
        # At k=0 the spin reversal of the outgoing small mode has
        # leading coefficient -4 in the right-hand large-mode basis.
        a0 = L2-.25
        right = -.25*np.array([(a0-1j*slope)*right[0],
                               1j*b*right[0]+(a0+1j*slope)*right[1]])
    wronskian = left[0]*right[1]-left[1]*right[0]
    return np.log10(4)-2*np.log10(abs(wronskian))


def diagonal_green(m, ell, fraction, raw):
    # At the source radius the unit derivative jump gives the diagonal
    # outgoing Green function. Compute both logarithmic derivatives.
    x = 1.3
    w, h = fraction*m, (1-2*fraction)*m
    L2 = angular_L2(m,ell,w,-1,27 if raw else 34,quadrature=not raw)
    scale = 5. if raw else 4.
    left = jost(m,fraction,-1,-1,-1,L2,raw,np.log(x),scale,15 if raw else 12)
    right = jost(m,fraction,-1 if raw else 1,1,1,L2,raw,np.log(x),scale,15 if raw else 12)
    if not raw:
        k, slope = w*x+2*w-h/x, w*x+h/x
        a0 = L2-.25-2*k*k
        right = -.25*np.array([(a0-1j*slope)*right[0]+2j*k*right[1],
                               -1j*(k-2*w+2*k*(k*k-L2))*right[0]+(a0+1j*slope)*right[1]])
    return 1/(right[1]/right[0]-left[1]/left[0])


def main():
    differences = []
    print(' m  ell   M omega/m   log10(reflected gain above one)')
    for m,ell,fraction in [(4,4,.4),(8,8,.4),(16,16,.4),(24,24,.4),
                           (8,12,.015),(8,8,.49999)]:
        first = log_gain(m,ell,fraction,False,4.)
        second = log_gain(m,ell,fraction,True,5.)
        differences.append(abs(first-second))
        print(f'{m:2d} {ell:4d}    {fraction:.5f}              {first:.8f}')
    print(f'Maximum difference between the two log gains = {max(differences):.3e}')
    assert max(differences)<2e-5
    differences = []
    for delta in (-1e-4,1e-4,-1e-10,1e-10):
        g1 = diagonal_green(8,8,.5+delta,False)
        g2 = diagonal_green(8,8,.5+delta,True)
        differences.append(abs(g1-g2))
        print(f'M omega/m - 1/2 = {delta:+.0e}: |G(log(1.3),log(1.3))| = {abs(g1):.8f}')
    print(f'Maximum discrepancy of the complex Green values = {max(differences):.3e}')
    assert max(differences)<2e-6


if __name__ == '__main__':
    main()
