"""Test the phase and time normalization of the compact Maxwell tail."""
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

from verify_fixed_source import XM, regular_wronskian, subtracted_green
from verify_scattering import angular_L2, jost


def matching_constants(mu):
    def frobenius(phase, kappa):
        arg = -2j * phase
        first = arg ** (.5 + mu - kappa) * mp.gamma(-2 * mu) / mp.gamma(.5 - mu - kappa)
        second = arg ** (.5 - mu - kappa) * mp.gamma(2 * mu) / mp.gamma(.5 + mu - kappa)
        return first, second

    left_a, left_b = frobenius(1, 1 + 1j)
    out_a, out_b = frobenius(1, -1 + 1j)
    in_a, in_b = frobenius(-1, 1 - 1j)
    det = in_b * out_a - in_a * out_b
    assert abs(mu * det - 1j) < mp.mpf('1e-37')
    const = -in_a / out_a
    residue = left_b * det / (left_a * out_a ** 2)
    ratio = left_b * out_b / (left_a * out_a)
    return const, residue, ratio


def direct_reflection(w, detuning, raw):
    spin = 1
    lam = angular_L2(1, 1, w, spin, 32 if raw else 41, quadrature=raw)
    match = .5 * np.log(abs(detuning) / w)
    scale = 3.5 if raw else 4.5
    left, incoming, outgoing = [
        jost(1, None, spin, end, phase, lam, raw, match, scale, 18,
             frequency_pair=(w, detuning))
        for end, phase in ((-1, -1), (1, -1), (1, 1))
    ]
    # The Jost solver omits each column's constant start phase. It cancels
    # on the left. At infinity the incoming/outgoing ratio needs it twice.
    start_t = scale * (1 + abs(lam) + 2 * w + abs(w * detuning) ** .5) + 70
    phase = start_t + 2 * w * np.log(start_t)
    if not raw:
        phase += w * detuning / start_t

    def wronskian(column):
        return left[0] * column[1] - left[1] * column[0]

    return -np.exp(-2j * phase) * wronskian(incoming) / wronskian(outgoing)


def reflection_test(delta, const, residue, ratio):
    for side in (-1, 1):
        for size in (1e-5, 1e-8, 1e-11):
            detuning = -2 * side * size
            w = .5 + side * size
            product = mp.mpf(w) * (-detuning)
            power = mp.exp(-2j * delta * mp.log(mp.mpc(product)))
            predicted = const + residue * power / (1 - ratio * power)
            raw = direct_reflection(w, detuning, True)
            reduced = direct_reflection(w, detuning, False)
            error = float(abs(raw - predicted))
            print(f'w-1/2={side*size:+.0e}, |r|={abs(raw):.9g}, '
                  f'raw/reduced={abs(raw-reduced):.3e}, complex matching error={error:.3e}')
            assert abs(raw - reduced) < 4e-7
            if size < 1e-10:
                assert error < 2e-7


def diagonal_green(ell, w, x, raw):
    # Frequency reversal conjugates the full radial kernel. It allows a
    # negative-frequency check with the positive-scale end solver.
    m = 1 if w > 0 else -1
    omega = abs(w)
    detuning = m - 2 * omega
    lam = angular_L2(m, ell, omega, 1, 32 if raw else 41, quadrature=raw)
    columns = [
        jost(m, None, 1, end, end, lam, raw, np.log(x), 4., 17,
             frequency_pair=(omega, detuning))
        for end in (-1, 1)
    ]
    left, right = columns
    kernel = 1 / (right[1]/right[0] - left[1]/left[0])
    return kernel if w > 0 else kernel.conjugate()


def continuous_channels():
    for endpoint, ell in ((0., 1), (.5, 2)):
        x = mp.mpf('1.3')
        if endpoint == 0.:
            mu, kappa, arg, t = ell+.5, 1, 2j, 1/x
        else:
            lam = angular_L2(1, ell, .5, 1, 36, False)
            mu, kappa, arg, t = mp.sqrt(lam-1), -1+1j, -2j, x/2
        # At the shrinking end the regular Frobenius column M survives;
        # at the fixed end the radiation condition selects W. The signs
        # of both the ends and the y derivative reverse at endpoint zero.
        outgoing = lambda v: mp.whitw(kappa, mu, arg*v)/mp.sqrt(v)
        regular = lambda v: mp.whitm(kappa, mu, arg*v)/mp.sqrt(v)
        limit = 1 / (t*(mp.diff(outgoing,t)/outgoing(t)-mp.diff(regular,t)/regular(t)))
        for offset in (-1e-8, 1e-8):
            w = endpoint+offset
            raw, reduced = [diagonal_green(ell, w, float(x), flag) for flag in (True, False)]
            error = float(abs(raw-limit))
            print(f'continuous channel ell={ell}, threshold={endpoint:g}, offset={offset:+.0e}, '
                  f'raw/reduced={abs(raw-reduced):.3e}, endpoint error={error:.3e}')
            assert abs(raw-reduced) < 2e-7 and error < 5e-7


def horizon_projection(delta, const, residue, ratio):
    # The smooth regular forcing g=exp(-x) reaches the horizon. Compute
    # its synchronous source overlap with two choices of particular,
    # using exact limiting columns at the observation and quadrature of
    # the limiting ODE. Compare to the original finite-detuning source.
    lam = 1-float(delta)**2
    power, gamma, linear = -.5-1j, .25+1j-lam, 1+1j

    def seed(phase):
        kappa = phase * (1j-1)
        arg = mp.mpc(0, -2*phase)
        def h(x):
            t = x/2
            return arg**(-kappa)*mp.whitw(kappa, 1j*delta, arg*t)/mp.sqrt(t)
        x = mp.mpf(XM)
        return complex(h(x)), complex(x*mp.diff(h, x))

    initial = [*seed(-1), *seed(1), 0j, 0j]
    incoming, outgoing = initial[0], initial[2]
    assert abs(incoming*initial[3]-outgoing*initial[1]-2j)<1e-11

    def coefficients(a):
        def ode(y, state):
            x = np.exp(y)
            hi, di, ho, do, _, _ = state
            V = (1+x/2)**2-lam+1j*x
            diff = -np.exp(-x)*np.expm1(-(a-1)*x)
            jet = np.exp(-a*x)*x*((a*a+.25)*x+linear-a*(1+2*power))/gamma
            source = np.exp(power*y)*(diff-jet)
            return di, -V*hi, do, -V*ho, hi*source, ho*source

        def moments(end):
            shot = solve_ivp(ode, (np.log(XM),end), initial, method='DOP853',
                             rtol=4e-13, atol=2e-15)
            if not shot.success:
                raise RuntimeError(shot.message)
            return shot.y[-2:,-1]
        left = -moments(-80.)
        right = moments(np.log(65.))
        smooth = (np.exp(power*np.log(XM)-a*XM)/gamma
                  +(outgoing*left[0]+incoming*right[1])/(2j))
        overlap = left[1]+right[1]
        return smooth, overlap

    smooth, overlap = coefficients(1)
    alt_smooth, alt_overlap = coefficients(2)
    change = max(abs(smooth-alt_smooth),abs(overlap-alt_overlap))
    print(f'horizon source overlap={overlap:.9g}, change of particular={change:.3e}')
    assert abs(overlap) > 1e-4 and change < 1e-9
    for d in (-1e-6, 1e-6, -1e-9, 1e-9):
        D = mp.mpc((1+d)*d/2)
        z = D**(-2j*delta)
        r = complex(const+residue*z/(1-ratio*z))
        prediction = smooth+r*outgoing*overlap/(2j)
        raw = regular_wronskian(d, 142., 60., 1, 1)[0]
        sub = subtracted_green(d, 177., 63., quartic=True)[0]
        error = abs(raw-prediction)/(1+abs(raw))
        print(f'horizon source d={d:+.0e}, raw/subtracted={abs(raw-sub):.3e}, '
              f'normalized synchronous profile discrepancy={error:.3e}')
        assert abs(raw-sub) < 5e-7 and error < 10*abs(d)**.5


def time_test(delta, ratio):
    # Cut off the model multiplier with exp(-|w|). Its inverse is a
    # pair of elementary Laplace integrals, independent of the causal
    # power-transform identity used for the asymptotic profile.
    def laplace_inverse(b, t):
        return mp.gamma(1 - 1j*b) / (2 * mp.pi) * (
            (1 + 1j*t) ** (1j*b - 1)
            + mp.exp(mp.pi*b) * (1 - 1j*t) ** (1j*b - 1))

    def amplitude(n):
        b = 2 * n * delta
        return ratio ** (n-1) * mp.exp(mp.pi*b/2) / mp.gamma(1j*b)

    q = abs(ratio) * mp.exp(2 * mp.pi * delta)
    q_from_flux = mp.cosh(mp.pi*(1-delta)) / mp.cosh(mp.pi*(1+delta))
    assert abs(q-q_from_flux) < mp.mpf('1e-37')
    amplitudes = [amplitude(n) for n in range(1, 37)]
    higher = sum(abs(a) for a in amplitudes[1:]) / abs(amplitudes[0])
    bound = ((1-q)**(-2)-1) / mp.sqrt(1-mp.exp(-4*mp.pi*delta))
    print(f'index delta={float(delta):.9g}, q={float(q):.9g}, '
          f'higher/first (through n=36)={float(higher):.9g}, all-orders bound={float(bound):.9g}')
    assert higher < bound < mp.mpf(14)/15
    for time in (10**2, 10**4, 10**6):
        t = mp.mpf(time)
        waveform = sum(a * t ** (2j*(k+1)*delta) for k, a in enumerate(amplitudes))
        damped = sum(ratio**k * laplace_inverse(2*(k+1)*delta, t)
                     for k in range(len(amplitudes)))
        error = float(abs(t*damped-waveform)/abs(amplitudes[0]))
        print(f't={time}, scaled damped inverse discrepancy={error:.3e}')
        assert error < 5/time

    # A real-axis quadrature of one damped harmonic fixes the signs of
    # the logarithm on the negative-frequency lip and the Fourier inverse.
    b, t = 2 * delta, mp.mpf(2)
    integral = mp.quad(
        lambda v: v**(-1j*b)*mp.exp(-v)*(
            mp.exp(-1j*t*v)+mp.exp(mp.pi*b+1j*t*v)), [0, 1, 6, 32, mp.inf])
    discrepancy = abs(integral / (2*mp.pi) - laplace_inverse(b, t))
    print(f'damped harmonic real-axis quadrature discrepancy={float(discrepancy):.3e}')
    assert discrepancy < mp.mpf('1e-30')


def exact_checks():
    a, b, c, d, x = sp.symbols('a b c d x')
    ratio = (b/d)*(c/a)
    # (a,b) are outgoing right coefficients, (d,c) are left coefficients.
    e, f = sp.symbols('e f')
    refl = -(d*e-c*f*x)/(d*a-c*b*x)
    identity = -e/a + c*(f*a-e*b)/(d*a**2)*x/(1-ratio*x)
    assert sp.cancel(refl-identity) == 0
    assert sp.Rational(6, 5)*((1-sp.Rational(1, 4))**-2-1) == sp.Rational(14, 15)
    # Regular north/south pole expression for the one-form (98).
    z = sp.symbols('z')
    assert sp.expand(1-z*z-(1-z)*z-(1-z)) == 0


def main():
    mp.mp.dps = 45
    exact_checks()
    delta = mp.sqrt(1 - mp.mpf(angular_L2(1, 1, .5, 1, 36, False)))
    const, residue, ratio = matching_constants(1j * delta)
    reflection_test(delta, const, residue, ratio)
    continuous_channels()
    horizon_projection(delta, const, residue, ratio)
    time_test(delta, ratio)


if __name__ == '__main__':
    main()
