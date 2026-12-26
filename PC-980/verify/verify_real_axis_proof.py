"""Test real parameter derivatives with both outgoing boundary conditions.

One calculation solves coupled Chebyshev boundary problems for the value and
two Taylor coefficients. The other differentiates the ordered scalar Green
products in the original radial Teukolsky variable, with a different angular
matrix, asymptotic expansion, integration section and differencing step.
"""
from functools import lru_cache

import numpy as np
from scipy.linalg import lu_factor, lu_solve
import sympy as sp

from verify_scattering import angular_matrix, jost


def check_symbolic():
    x, w, m, lam, angular = sp.symbols("x w m lambda A", nonzero=True)
    beta, prod = sp.symbols("beta D", real=True)
    q = x + beta + prod/x
    for sign in (-1, 1):
        for phase in (-1, 1):
            gamma = -sp.Rational(1, 2) - phase*sign
            row = gamma + sp.I*phase*q
            residual = row**2 + x*sp.diff(row, x) + q**2 + 2*sp.I*sign*(x-prod/x) - lam
            expected = gamma**2 + 2*sp.I*phase*gamma*(beta+2*prod/x) - lam
            assert sp.expand(residual-expected) == 0
    d = 2*w - m
    k = w*x + 2*w + d/x
    for spin in (-1, 1):
        a = sp.Rational(1, 2) - spin
        log_slope = a - 2*sp.I*w - sp.I*d/x
        constant = x*sp.diff(log_slope, x) + log_slope**2
        constant += k**2 + 2*sp.I*spin*x*sp.diff(k, x) - angular
        new = a**2-4*sp.I*w*a+2*w*d-angular+2*w*(2*w+sp.I*spin)*x+w**2*x*x
        assert sp.expand(constant-new) == 0
    gamma = sp.Rational(1, 4) + 2*sp.I*w + 2*w*d - lam
    last = gamma-4*sp.I*w
    determinant = sp.expand(gamma*last+2*sp.I*d*2*w*(2*w+sp.I))
    assert sp.expand(determinant-((gamma-2*sp.I*w)**2+4*w**2-4*w*d+8*sp.I*d*w**2)) == 0
    print("Four residuals in (R5), both conjugations in (R10) and the two-row determinant: exact.")


def chebyshev_grid(low, high, count):
    index = np.arange(count)
    nodes = (low+high)/2 - (high-low)*np.cos(np.pi*index/(count-1))/2
    weights = (-1.)**index
    weights[[0, -1]] *= .5
    separation = nodes[:, None] - nodes[None, :]
    np.fill_diagonal(separation, 1.)
    deriv = (weights[None, :]/weights[:, None])/separation
    np.fill_diagonal(deriv, 0.)
    np.fill_diagonal(deriv, -deriv.sum(axis=1))
    assert np.max(abs(deriv @ nodes-1)) < 5e-12
    return nodes, deriv, weights


def fd_coefficients(samples, step):
    """Five-point centered rules for f, f' and f''/2."""
    fm2, fm1, f0, fp1, fp2 = samples
    first = (fm2-8*fm1+8*fp1-fp2)/(12*step)
    second = (-fm2+16*fm1-30*f0+16*fp1-fp2)/(24*step**2)
    return np.stack([f0, first, second])


class AngularPair:
    """Two Ritz levels selected at synchrony in a larger round trial space."""

    def __init__(self, m, spin, via_quadrature):
        self.m, self.spin = m, spin
        whole = lambda w: angular_matrix(m, w, spin, 20, via_quadrature)
        _, modes = np.linalg.eigh(whole(m/2))
        basis = modes[:, :2].copy()
        for j in range(2):
            basis[:, j] *= np.sign(basis[np.argmax(abs(basis[:, j])), j])
        matrices = [basis.T @ whole(w) @ basis for w in (-1., 0., 1.)]
        negative, zero, positive = matrices
        self.parts = zero, (positive-negative)/2, (negative+positive)/2-zero
        self.cut = -1.2, 1.15
        self.source = -.15
        self.observers = -.72, self.source, .49

    def matrix_jet(self, w):
        a, b, c = self.parts
        return a+w*b+w*w*c, b+2*w*c, c

    @lru_cache(maxsize=None)
    def wave(self, w, level, side, y, raw):
        lam = np.linalg.eigvalsh(self.matrix_jet(w)[0])[level]
        return jost(self.m, None, self.spin, side, side, lam, raw, y,
                    5.1 if raw else 3.8, 21 if raw else 17,
                    frequency_pair=(w, self.m-2*w))

    def end_condition(self, w, side):
        _, basis = np.linalg.eigh(self.matrix_jet(w)[0])
        y = self.cut[0 if side < 0 else 1]
        waves = np.array([self.wave(w, j, side, y, False) for j in range(2)])
        assert np.min(abs(waves[:, 0])/np.maximum(abs(waves).max(axis=1), 1e-280)) > .04
        return (basis*(waves[:, 1]/waves[:, 0])) @ basis.T

    def direct(self, w):
        _, basis = np.linalg.eigh(self.matrix_jet(w)[0])
        result = np.empty((len(self.observers), 2, 2), complex)
        for i, y in enumerate(self.observers):
            levels = []
            for j in range(2):
                left = self.wave(w, j, -1, self.source, True)
                right = self.wave(w, j, 1, self.source, True)
                wronskian = left[0]*right[1]-left[1]*right[0]
                if y < self.source:
                    value = self.wave(w, j, -1, y, True)[0]*right[0]
                else:
                    value = self.wave(w, j, 1, y, True)[0]*left[0]
                levels.append(value/wronskian)
            result[i] = (basis*np.array(levels))@basis.T
        return result

    def potential_jets(self, y, w):
        x = np.exp(y)
        p = x+2+2/x
        k = w*p-self.m/x
        slope = w*(x-2/x)+self.m/x
        angle = self.matrix_jet(w)
        scalars = k*k+2j*self.spin*slope, 2*k*p+2j*self.spin*(x-2/x), p*p
        return [scalar*np.eye(2)-mat for scalar, mat in zip(scalars, angle)]


def coupled_solution(pair, w, end_jets, count, boundary_changes=True):
    """Collocate the differential equations for successive real Taylor jets."""
    left, right = pair.cut
    grids = [chebyshev_grid(left, pair.source, count),
             chebyshev_grid(pair.source, right, count)]
    n = 2*count
    op = np.zeros((3, n, 2, n, 2), complex)
    forcing = np.zeros((n, 2, 2), complex)
    eye = np.eye(2)
    for part, (nodes, deriv, _) in enumerate(grids):
        shift = part*count
        span = slice(shift, shift+count)
        dd = deriv @ deriv
        for i in range(1, count-1):
            row = i+shift
            op[0, row, :, span, :] = np.einsum('j,ab->ajb', dd[i], eye)
            op[:, row, :, row, :] += pair.potential_jets(nodes[i], w)
        endpoint = 0 if part == 0 else count-1
        row = shift+endpoint
        op[0, row, :, span, :] = np.einsum('j,ab->ajb', deriv[endpoint], eye)
        op[0, row, :, row, :] -= end_jets[part][0]
        if boundary_changes:
            op[1:, row, :, row, :] -= end_jets[part][1:]
    # The last row of the left piece enforces equality of the values. The
    # first row of the right piece prescribes the matrix identity jump.
    op[0, count-1, :, count-1, :] = eye
    op[0, count-1, :, count, :] = -eye
    op[0, count, :, :count, :] = np.einsum('j,ab->ajb', -grids[0][1][-1], eye)
    op[0, count, :, count:, :] = np.einsum('j,ab->ajb', grids[1][1][0], eye)
    forcing[count] = eye
    matrices = op.reshape(3, 2*n, 2*n)
    factor = lu_factor(matrices[0])
    solutions = [lu_solve(factor, forcing.reshape(2*n, 2))]
    for j in (1, 2):
        source = -sum(matrices[h]@solutions[j-h] for h in range(1, j+1))
        solutions.append(lu_solve(factor, source))
    jets = np.array(solutions).reshape(3, n, 2, 2)
    result = []
    for y in pair.observers:
        if y == pair.source:
            result.append(jets[:, count-1])
            continue
        side = int(y > pair.source)
        nodes, _, weights = grids[side]
        bary = weights/(y-nodes)
        bary /= sum(bary)
        result.append(np.einsum('i,qiab->qab', bary, jets[:, side*count:(side+1)*count]))
    return np.stack(result, axis=1)


def radial_checks():
    errors, grids, independent_steps, missed_ends = [], [], [], []
    for spin, m, w in [(-1, 1, .37), (1, 1, .58), (1, 1, .5-2.**-12),
                        (-1, 2, 1.+2.**-10)]:
        coupled = AngularPair(m, spin, False)
        raw = AngularPair(m, spin, True)
        sigma = min(1., w, abs(2*w-m))
        h = .006*sigma
        end_jets = [fd_coefficients([coupled.end_condition(w+j*h, side)
                                     for j in range(-2, 3)], h) for side in (-1, 1)]
        result = coupled_solution(coupled, w, end_jets, 33)
        refined = coupled_solution(coupled, w, end_jets, 46)
        frozen = coupled_solution(coupled, w, end_jets, 33, False)
        direct = []
        for step in (.009*sigma, .0045*sigma):
            vals = [raw.direct(w+j*step) for j in range(-2, 3)]
            direct.append(fd_coefficients(vals, step))
        reference = (16*direct[1]-direct[0])/15
        weights = np.array([sigma**j for j in range(3)])[:, None, None, None]
        scale = 1 + abs(weights*reference)
        error = np.max(abs(weights*(refined-reference))/scale, axis=(1, 2, 3))
        errors.append(error)
        grids.append(np.max(abs(weights*(result-refined))/scale))
        independent_steps.append(np.max(abs(weights*(direct[0]-direct[1]))/scale))
        missed = np.max(abs(weights*(frozen-refined))/scale)
        missed_ends.append(missed)
        print(f"s={spin:+d}, m={m}, 2w-m={2*w-m:+.8f}, scaled errors K,K',K''/2 "
              + " ".join(f"{v:.3e}" for v in error)
              + f", frozen-boundary discrepancy {missed:.3e}.")
    worst = np.max(errors, axis=0)
    print(f"Maximum collocation refinement {max(grids):.3e}; "
          f"independent real-frequency step comparison {max(independent_steps):.3e}.")
    assert np.all(worst < [2e-7, 3e-6, 5e-5])
    assert max(grids) < 2e-8 and min(missed_ends) > .001


def time_and_source_checks():
    import mpmath as mp
    mp.mp.dps = 55
    # The three radial integrations in (R14). Scale the near-horizon
    # integrand and transform the infinite exterior interval before quadrature.
    discrepancy = 0.
    for u in [mp.mpf(2)**j for j in (-2, 0, 2, 8, 24, 50)]:
        # v=ux/(1+ux) gives an exact constant integrand. Use an independent
        # split log-radius quadrature on x in [0,1] for comparison.
        def inner(z):
            return (1+u)*mp.exp(z)/(1+u*mp.exp(z))**2
        middle = min(mp.mpf(0), -mp.log(u))
        value = mp.quad(inner, [-mp.inf, middle, 0] if middle < 0 else [-mp.inf, 0])
        discrepancy = max(discrepancy, float(abs(value-1)))

        def outer(v):
            return (1+u)*2*v*v/((1-v*v)*(1+u*v*v)**2)
        outer_value = mp.quad(outer, [0, min(1/mp.sqrt(2), 1/mp.sqrt(u)), 1/mp.sqrt(2)])
        upper = mp.log((1+1/mp.sqrt(2))/(1-1/mp.sqrt(2)))
        assert 0 <= outer_value <= upper
        for X in (1, 2, 16, 1024, 2**32):
            assert (1+u)/X/(1+u/X)**2 <= 1
    assert discrepancy < 1e-48
    n, cutoff = sp.symbols('n cutoff', integer=True, positive=True)
    assert 1+6+4-20+2+5 == -2
    exact_tail = sp.summation(4**(-n), (n, cutoff, sp.oo))
    assert sp.simplify(exact_tail - 4**(1-cutoff)/3) == 0
    print(f"Six radial source scales and thirty observer caps; "
          f"maximum normalized inner-integral discrepancy {discrepancy:.3e}. "
          "Axial summation and derivative count exact.")


def flux_at_ends():
    """Compare the original conserved current with the paired pure-end sign."""
    from math import exp, log
    import mpmath as mp
    from verify_scattering import angular_L2

    worst=0.
    difference=0.
    separation=0.
    for s in (-1,1):
        for w in (.37,1.27):
            m=2
            d=2*w-m
            level=angular_L2(m,3,w,s,20,True)
            for side in (-1,1):
                signs=[]
                for target in (125.,350.):
                    y=log(target/w) if side==1 else log(abs(d)/target)
                    x=exp(y)
                    with mp.workdps(64):
                        wm,xm=mp.mpf(w),mp.mpf(x)
                        dm=2*wm-m
                        k=wm*(xm+2)+dm/xm
                        kp=wm*xm-dm/xm
                        kpp=k-2*wm
                        c=(mp.mpf(level)-mp.mpf('.25'))**2+4*wm*(m-wm)
                        delta=mp.mpf(level)-mp.mpf('.25')-2*k*k
                        samples=[]
                        for raw in (False,True):
                            val,dy=jost(m,None,s,side,side,level,raw,y,3.1 if raw else 2.4,23,
                                        frequency_pair=(w,-d))
                            val,dy=mp.mpc(val),mp.mpc(dy)
                            v=(delta-1j*s*kp)*val+2j*s*k*dy
                            a2=(abs(val)**2+abs(v)**2/c)/abs(k)
                            signed=(k*abs(dy)**2+(k*(k*k-level)+kpp/2)*abs(val)**2
                                   -s*delta*(val.conjugate()*dy).imag-kp*(val.conjugate()*dy).real)
                            stable=(abs(v)**2-c*abs(val)**2)/(4*k)
                            assert abs(signed-stable)<mp.mpf('2e-38')*(1+abs(stable))
                            samples.append(float(4*signed/(c*a2)))
                        difference=max(difference,abs(samples[0]-samples[1]))
                        expected=s if side==1 else -s*np.sign(d)
                        signs.append(abs(samples[0]-expected))
                        worst=max(worst,*(abs(v-expected) for v in samples))
                assert signs[1]<signs[0]
                separation=max(separation,signs[1])
    print(f'32 pure-end flux traces covering both spins and both signs of the horizon '
          f'frequency: largest deviation of 4J/(C a^2) from its limiting sign '
          f'{worst:.3e}, at end-variable radius 350 at most {separation:.3e}, '
          f'original/log cross-check {difference:.3e}.',flush=True)
    assert worst<2e-6 and difference<1e-9


def physical_wronskian(z,d,lam,raw):
    """Absolute signed spin-plus radiation normalization at the overlap."""
    from math import exp, log
    from scipy.integrate import solve_ivp
    from verify_abelian_tail import end_data

    match=.5*log(abs(d/z))
    columns=[]
    for side in (-1,1):
        radius=101. if raw else 75.
        start=log(abs(d)/radius) if side<0 else log(radius/abs(z))
        t=d*exp(-start) if side<0 else z*exp(start)
        t=complex(t)
        vals=end_data(side,z,d,lam,t,raw)
        power=2j*z-.5-side
        factor=np.exp(1j*(t if raw else t-z*d/t)+power*np.log(t))
        if raw:
            factor*=exp(1.5*(match-start))
        def eq(y,v):
            x=exp(y)
            k=z*(x+2)+d/x
            if raw:
                pot=k*k-2j*k+4j*z*(1+x)-lam+2.25
                return v[1],-3*v[1]-pot*v[0]
            return v[1],(lam-k*k-2j*(z*x-d/x))*v[0]
        # Undo each local normalization in the absolute column amplitude.
        # The original R can otherwise fall below an absolute ODE tolerance
        # on the long horizon throat even though x**(3/2)R is resolved.
        state=np.asarray(vals,complex)
        stops=np.linspace(start,match,max(2,1+int(np.ceil(abs(match-start)/.8)))) if raw else [start,match]
        for lo,hi in zip(stops[:-1],stops[1:]):
            magnitude=np.linalg.norm(state)
            factor*=magnitude
            end=solve_ivp(eq,(lo,hi),state/magnitude,method='DOP853',
                          rtol=8e-13 if raw else 6e-13,atol=2e-14)
            assert end.success
            state=end.y[:,-1]
        u,dy=state
        if raw:
            dy+=1.5*u
        columns.append((factor*u,factor*dy))
    (u,du),(v,dv)=columns
    return u*dv-du*v


def threshold_wronskians():
    """Test the complex coefficient and its modulus gap on three rays."""
    from math import exp, pi, sqrt
    import mpmath as mp
    from verify_threshold_arcs import angular

    max_cross=0.
    max_limit=0.
    least=1e100
    for m,ell in ((1,1),(2,2),(6,7)):
        lam0=angular(m,ell,1,m/2,36,True).real
        nu=sqrt(m*m-lam0)
        with mp.workdps(55):
            def coefficient(mu,k):
                return mp.mpc(0,-2)**(.5+mu-k)*mp.gamma(-2*mu)/mp.gamma(.5-mu-k)
            kleft,kright=1+1j*m,-1+1j*m
            A=complex(coefficient(1j*nu,kleft)*coefficient(1j*nu,kright))
            B=complex(coefficient(-1j*nu,kleft)*coefficient(-1j*nu,kright))
            gap=float(mp.cosh(mp.pi*(m-nu))/mp.cosh(mp.pi*(m+nu)))
        errors=[]
        for logsize in (36.,54.):
            samples=[]
            for angle in (0.,.5*pi,pi):
                D=exp(-logsize)*np.exp(1j*angle)
                d=4*D/(m+np.sqrt(m*m+8*D))
                z=(m+d)/2
                lam=angular(m,ell,1,z,34,False)
                answer=physical_wronskian(z,d,lam,False)
                other=physical_wronskian(z,d,lam,True)
                phase=np.exp(1j*nu*(np.log(z)+np.log(d)))
                predicted=2j*nu*(A*phase-B/phase)
                floor=2*nu*abs(A)*exp(-nu*pi)*(1-gap)
                samples.append(abs(answer-predicted)/abs(predicted))
                least=min(least,abs(answer)/floor)
                max_cross=max(max_cross,abs(answer-other)/abs(answer))
            errors.append(max(samples))
        print(f'm={m}, ell={ell}: normalized physical Wronskian vs both Whittaker '
              f'coefficients on three upper rays, relative errors {errors[0]:.3e} '
              f'and {errors[1]:.3e}.',flush=True)
        max_limit=max(max_limit,*errors)
    print(f'18 absolute-Wronskian comparisons: original/log relative difference '
          f'{max_cross:.3e}, minimum ratio to the gamma gap floor {least:.6f}.',flush=True)
    assert max_cross<3e-7 and max_limit<1e-4 and least>.99


def remaining_threshold_roots():
    """Test positive indicial powers and an auxiliary repeated indicial root."""
    from math import exp, pi
    import mpmath as mp
    from verify_threshold_arcs import angular

    errors=[]
    crossed=[]
    for m,ell,static in ((0,1,True),(1,1,True),(1,2,False)):
        zeta=0 if static else m/2
        level0=angular(m,ell,1,zeta,34,True).real
        mu=ell+.5 if static else np.sqrt(level0-4*zeta**2)
        with mp.workdps(56):
            def coefficient(side):
                k=2j*zeta-side
                return mp.mpc(0,-2)**(.5-mu-k)*mp.gamma(2*mu)/mp.gamma(.5+mu-k)
            scalar=complex(-2*mu*coefficient(-1)*coefficient(1))
        family=[]
        for detuning in (26.,41.):
            this=[]
            for angle in (0.,.5*pi,pi):
                small=exp(-detuning)*np.exp(1j*angle)
                if static:
                    z=small
                    d=2*z-m
                else:
                    d=4*small/(m+np.sqrt(m*m+8*small))
                    z=(m+d)/2
                level=angular(m,ell,1,z,30,False)
                # Retaining both upper logarithms includes the 2*pi limit
                # at the common zero on the negative real lip.
                expected=scalar*np.exp(-mu*(np.log(z)+np.log(d)))
                first=physical_wronskian(z,d,level,False)
                other=physical_wronskian(z,d,level,True)
                this.append(abs(first/expected-1))
                crossed.append(abs(other/first-1))
            family.append(max(this))
        errors.extend(family)
        print(f'Positive root at zeta={zeta:g}, m={m}, ell={ell}: largest '
              f'signed-power Wronskian errors {family[0]:.3e}, {family[1]:.3e}.',flush=True)
    with mp.workdps(56):
        def b(k):
            return -mp.mpc(0,-2)**(.5-k)/mp.gamma(.5-k)
        slope=complex(b(1+1j)*b(-1+1j))
    log_errors=[]
    for angle in (0.,pi/2,pi):
        values=[]
        for v in (36.,54.):
            D=exp(-v)*np.exp(1j*angle)
            d=4*D/(1+np.sqrt(1+8*D))
            z=(1+d)/2
            first=physical_wronskian(z,d,1.,False)
            other=physical_wronskian(z,d,1.,True)
            crossed.append(abs(other/first-1))
            values.append(first)
        log_errors.append(abs((values[1]-values[0])/(-18*slope)-1))
    print(f'18 positive-root and six auxiliary double-root Wronskians: '
          f'largest original/log relative difference {max(crossed):.3e}, '
          f'logarithmic slope error {max(log_errors):.3e}.',flush=True)
    assert max(crossed)<2e-7 and max(errors)<3e-5 and max(log_errors)<3e-5


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radiation', action='store_true',
                        help='test both end flux signs and absolutely normalized threshold Wronskians')
    if parser.parse_args().radiation:
        flux_at_ends()
        threshold_wronskians()
        remaining_threshold_roots()
    else:
        check_symbolic()
        time_and_source_checks()
        radial_checks()
