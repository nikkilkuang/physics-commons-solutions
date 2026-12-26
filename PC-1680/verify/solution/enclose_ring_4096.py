"""Enclose the physical synchronized spin-two crossing for every N >= 4096."""
from fractions import Fraction as Q
from math import factorial

import numpy as np
import sympy as sp

import enclose_ring_finite_wall as wall
from enclose_ring_12 import LEFT, RIGHT, fine_contact_box, root_interval
from enclose_ring_exterior import CENTER, SCALE, enclose
from enclose_ring_exterior_join import polynomial_lower
from enclose_ring_physical_seed import curvature_series, exact_gaussian_norm, tail_norm
from enclose_ring_trial import curvature_linear, lower_connection, quadratic
from enclose_ring_uniform import (
    SIGMA_HIGH, SIGMA_LOW, add_scaled_terms, packet_polynomials, phase_split, uniform_geometry,
)
from validated.arrayball import Ball, contract
from validated.exterior_bernstein import Bank as ExteriorBank
from validated.series import CAP, LD, Poly, magnitude, number, up


BASE = 4096
WIDTHS = (Q('.18'), Q('.30'))
ALPHAS = (Q('.78'), Q('.90'))
RESERVE = Q('.045')
CROP = Q('.019')
INVERSE_MASS = Q('.025')
ARCHIVE = wall.HERE/'ring_packets_4096.txt'
GUARD = LD('1e-10')


def frobenius(a):
    axes = tuple(range(1, a.mid.ndim))
    return up(np.sqrt(np.sum(a.abs_upper()**2, axis=axes)))


def symmetric_spectrum(a):
    """Use binary64 eigenvectors as a proposal; verify the entire factorization."""
    eigenvalues, vectors = np.linalg.eigh(np.asarray(a.mid, dtype=float))
    v = Ball(vectors)
    reconstructed = contract('nik,njk->nij', v*Ball(eigenvalues)[:, None, :], v)
    orthogonal_error = frobenius(contract('nki,nkj->nij', v, v)-Ball(np.eye(a.mid.shape[-1])))
    assert np.max(orthogonal_error) < LD('.01')
    error = frobenius(a-reconstructed)
    d0, d1 = (np.asarray(eigenvalues[:, i], dtype=LD) for i in (0, -1))
    return d0-abs(d0)*orthogonal_error-error-GUARD, d1+abs(d1)*orthogonal_error+error+GUARD


def operator_norm(a):
    gram = contract('nki,nkj->nij', a, a)
    rows = up(np.max(np.sum(gram.abs_upper(), axis=-1), axis=-1))
    return np.minimum(frobenius(a), up(np.sqrt(rows)))


def real_tiles(tiles, batch=64):
    # All endpoints of these power-of-two spatial subdivisions are exact dyadics.
    assert tiles > 0 and tiles & (tiles-1) == 0
    for start in range(0, tiles**2, batch):
        ids = np.arange(start, min(start+batch, tiles**2))
        x = -1+2*(ids//tiles)/tiles
        y = -1+2*(ids%tiles)/tiles
        yield wall.box_monomials(x, x+2/tiles, y, y+2/tiles, slo=0, shi=1, complex_shape=False)


def phase_comparisons(potential):
    fixed, divided = phase_split(potential)
    oscillator = sum(number(a)*(number(w*l)*Poly.variable(i+1))**2
                     for i, (a, w, l) in enumerate(zip(ALPHAS, wall.W, WIDTHS)))
    surplus = fixed-oscillator
    c = surplus.c[0].copy()
    diagonal = c[2, 0], c[0, 2]
    c[2, 0] = c[0, 2] = 0
    mixed = up(abs(c[1, 1])/2+surplus.err)
    lower = (diagonal[0]-up(magnitude(c[2:])+mixed),
             diagonal[1]-up(magnitude(c[:2, 2:])+mixed))
    assert min(lower)>LD('1e-14')
    shift = BASE*divided/number(SIGMA_HIGH)-number(wall.B)
    print('Contact quadratic coefficients bounded below by', *map(float, lower), flush=True)
    return [BASE*surplus+number(s)*shift for s in (SIGMA_LOW, SIGMA_HIGH)]


def inner_estimates(geom, zero):
    _, inv, _, _, potential, spin, single, drift, hdiff = geom
    bank = wall.Bank()
    ids = bank.add(np.array([inv[i, i] for i in wall.MER]+phase_comparisons(potential), dtype=object))
    tensor_spin = bank.add_dense(*wall.map_tensor(spin, True))
    tensor_zero = bank.add_dense(*zero)
    cov_spin = spin.copy()
    for i, j in np.ndindex(spin.shape):
        if (i in wall.ORB) != (j in wall.ORB):
            cov_spin[i, j] = (2 if j in wall.MER else -2)*spin[i, j]
    one_spin = bank.add(cov_spin)
    tensor_drifts = []
    one_drifts = []
    for connections, scalar, derivative in zip(single, drift, hdiff):
        tensor_drifts.append(bank.add_dense(*wall.map_tensor(connections, False, scalar+derivative)))
        full = connections.copy()
        for i in range(5):
            full[i, i] += scalar+derivative
        one_drifts.append(bank.add(full))
    bank.prepare()
    _, cov_zero = wall.zero_bound(geom, 8)
    comparison = [wall.SPIN]+[wall.SPIN-wall.GAP]*14
    diagonal = Ball(np.diag([wall.rb(x).mid.item() for x in comparison]),
                    np.diag([wall.rb(x).rad.item() for x in comparison]))
    correction = phase = covector = np.inf
    drift_bounds = np.zeros(2, dtype=LD)
    for mono in real_tiles(64):
        values = bank.evaluate(mono)
        t = values[:, tensor_spin]
        t = (t+t.transpose(0, 2, 1))/2+diagonal
        z = values[:, tensor_zero]
        z = (z+z.transpose(0, 2, 1))/(2*BASE)
        v = bank.unpack(values, one_spin)
        v = (v+v.transpose(0, 2, 1))/2
        d = values[:, ids[2:]]
        ph = np.min(d.mid-d.rad, axis=1)-GUARD
        # At harmonic ell, the coefficient of z is BASE/ell in [0,1].
        tmin = ph+np.minimum(symmetric_spectrum(t)[0], symmetric_spectrum(t+z)[0])
        phase_base = ph+wall.rb(SIGMA_LOW*wall.B).abs_lower()
        vmin = phase_base+symmetric_spectrum(v)[0]-up(cov_zero/BASE)
        phase = min(phase, phase_base.min()-GUARD)
        for i in (0, 1):
            k = values[:, ids[i]]
            remaining = k.mid-k.rad-wall.rb(ALPHAS[i]).abs_upper()-GUARD
            assert remaining.min()>0
            c = operator_norm(values[:, tensor_drifts[i]])
            b = operator_norm(bank.unpack(values, one_drifts[i]))
            drift_bounds[i] = max(drift_bounds[i], c.max(), b.max())
            tmin -= up(c*c/(4*BASE*remaining))
            vmin -= up(b*b/(4*BASE*remaining))
        correction = min(correction, tmin.min()-GUARD)
        covector = min(covector, vmin.min()-GUARD)

    e = sum(a*w for a, w in zip(ALPHAS, wall.W))
    gap = min(wall.LIFT, wall.GAP, 2*min(a*w for a, w in zip(ALPHAS, wall.W)))
    base_mass = e-wall.SPIN+SIGMA_LOW*wall.B
    lifted = correction+float(base_mass+gap)-GUARD
    higher = correction+phase+float(base_mass)-GUARD
    covector += float(e)-GUARD
    print('Inner lifted, phase, higher tensor, covector, and the two drift bounds',
          *map(float, (lifted, phase, higher, covector, *drift_bounds)), flush=True)
    return lifted, phase, higher, covector, drift_bounds


def symmetric_gram(q):
    """The spatially reflected Hermitian metric on the independent tensor slots."""
    result = Ball.zeros((len(q.mid), 15, 15))
    for a, (i, j) in enumerate(wall.PAIRS):
        for b, (k, l) in enumerate(wall.PAIRS):
            val = q[:, i, k]*q[:, j, l]
            if k != l:
                val += q[:, i, l]*q[:, j, k]
            result[:, a, b] = (1+int(i != j))*val
    return result


def physical_overlap(geom,ratio=2):
    bank, ids = wall.geometry_bank(geom)
    L, Linv = wall.basis_balls()
    den = np.array([1 if i == j else .5 for i, j in wall.PAIRS])
    dual = Linv*den[None, :]
    with np.load(wall.HERE/'ring_trial_32768.npz', allow_pickle=False) as archive:
        multiplier = ratio if isinstance(ratio,Ball) or ratio==2 else wall.rb(ratio)
        k = multiplier*Ball(archive['frame'][1, :])-Ball(archive['frame'][2, :])
    low = np.array([np.inf, np.inf], dtype=LD)
    high = np.zeros(2, dtype=LD)
    loss = extrinsic = LD(0)
    hmax = np.zeros(2, dtype=LD)
    for mono in wall.grid(16, 32):
        data = bank.evaluate(mono)
        g, q, dg, ddg = [bank.unpack(data, index) for index in ids]
        det = sum(g[:, 0, i]*(g[:, 1, (i+1)%3]*g[:, 2, (i+2)%3]-
                               g[:, 1, (i+2)%3]*g[:, 2, (i+1)%3]) for i in range(3))
        mu = (-det*g[:, 3, 3]*g[:, 4, 4]).sqrt()
        normal = -q[:, :, 0]/(-q[:, 0, 0]).sqrt()[:, None]
        pos = q+2*normal[:, :, None]*normal[:, None, :]
        _, metric_hi = symmetric_spectrum(pos)
        metric_lo, mass_hi = symmetric_spectrum(pos*mu[:, None, None])
        low[0] = min(low[0], metric_lo.min())
        high[0] = max(high[0], mass_hi.max())
        cov = Ball(g.mid.copy(), g.rad.copy())
        cov[:, 0, 0] = cov[:, 0, 0]-2/q[:, 0, 0]
        right = contract('nab,bc->nac', symmetric_gram(pos), L)
        jmat = contract('ba,nbc->nac', L, right)*mu[:, None, None]
        right = contract('nab,cb->nac', symmetric_gram(cov), dual)
        imat = contract('ab,nbc->nac', dual, right)/mu[:, None, None]
        inv_upper = symmetric_spectrum(imat)[1]
        assert np.min(inv_upper)>0
        low[1] = min(low[1], (1/inv_upper).min()-GUARD)
        high[1] = max(high[1], symmetric_spectrum(jmat)[1].max())
        lower = lower_connection(dg)
        gamma = contract('nst,ntab->nsab', q, lower)
        riem = curvature_linear(ddg)+quadratic(lower, gamma)
        riem_upper = up(frobenius(riem)*metric_hi**2)
        f = g[:, 1:3, 1:3]
        fd = f[:, 0, 0]*f[:, 1, 1]-f[:, 1, 0]**2
        ray = contract('nab,b->na', q, k)
        norms = []
        for direction in (ray, normal):
            sq = Ball.zeros((len(g.mid),))
            for i in wall.MER:
                b = contract('nja,nj->na', dg[:, i, :, :], direction)
                val = f[:, 1, 1]*b[:, 1]**2-2*f[:, 0, 1]*b[:, 1]*b[:, 2]+f[:, 0, 0]*b[:, 2]**2
                sq += q[:, i, i]*val/(4*fd)
            norms.append(up(np.sqrt(sq.abs_upper())))
        r, K = norms
        loss = max(loss, up(4*r+(12*K*K+2*riem_upper)/BASE).max())
        extrinsic = max(extrinsic, K.max())
        for i in (0, 1):
            hmax[i] = max(hmax[i], q[:, 3+i, 3+i].abs_upper().max())
    print('Rank-one and rank-two J intervals', list(map(float, low)), list(map(float, high)),
          'overlap loss, K0, H bounds', *map(float, (loss, extrinsic, *hmax)), flush=True)
    return low,high,loss,extrinsic,hmax


def exterior():
    for box, c, scale, l in zip(fine_contact_box()[1:], CENTER, SCALE, WIDTHS):
        assert max(abs(v-Q(float(c))) for v in box)/(abs(Q(float(scale)))*l)<Q(1, 10**8)
    t = LEFT-SIGMA_HIGH/BASE, RIGHT
    bounds = ((root_interval(t[0])[0], root_interval(t[1])[1]), t)
    lower, loss = enclose(.999999, .98, bank=ExteriorBank(bounds), harmonic=BASE, widths=WIDTHS)
    assert lower>4.26e-5 and loss<.966


def joined_inverse(lifted=Q('.04726'), phase=Q('.36118'), overlap_loss=Q('.976')):
    tail_sq = LD(0)
    for w, l in zip(wall.W, WIDTHS):
        x = BASE*w*(Q('.48')*l)**2
        exp_upper = 1/sum(x**k/factorial(k) for k in range(100))
        tail_sq = up(tail_sq+(wall.rb(exp_upper)/wall.rb(3*x).sqrt()).abs_upper())
    assert tail_sq < wall.rb(CROP**2).abs_lower()
    assert 2*min((a-RESERVE)*w for a, w in zip(ALPHAS, wall.W)) > wall.LIFT
    mass = lifted-RESERVE*sum(wall.W)-2*wall.LIFT*CROP
    assert min(Q('.26844'), Q('.19637'))-RESERVE*sum(wall.W)>mass>INVERSE_MASS
    s = sp.Symbol('s', real=True)
    psi = (2*s-1)**2
    chi = 1-psi
    deriv = sp.diff(psi, s)
    least = []
    for w, l, alpha, h, sqrt_h, drift in zip(
            wall.W, WIDTHS, ALPHAS, map(Q, ('1.18', '1.01')),
            map(Q, ('1.087', '1.005')), map(Q, ('2.61', '5.06'))):
        assert sqrt_h**2>=h
        edge_v = BASE*(w*l)**2*s**2
        kinetic = h*deriv**2/(BASE*l*l)
        inside = chi**2*(mass+RESERVE*edge_v)-kinetic-drift*deriv*chi/(BASE*l)
        outside = (psi**2*(phase+alpha*edge_v-overlap_loss)-kinetic-
                   4*Q('.431')*sqrt_h*deriv*psi/(BASE*l))
        for a in (Q('1.1')*Q('.04'), Q('1.1')*Q('16.5')):
            least.append(polynomial_lower(inside+a*outside-INVERSE_MASS*(chi**2+a*psi**2)**2, s))
    print('Cropped Gaussian norm upper, core mass lower, four Bernstein lower bounds',
          float(up(np.sqrt(tail_sq))), float(mass), *map(float, least), flush=True)
    return min(least)


def endpoint(geom, zero, side, packets=None):
    sigma = SIGMA_LOW if side<0 else SIGMA_HIGH
    if packets is None:
        packets=wall.saved_packets(ARCHIVE, (-1, 1))
    fields, lam1, overlap_change = packet_polynomials(side,packets)
    lam0 = sum(wall.W)-wall.SPIN+wall.B*sigma
    assert min(side*lam0, side*lam1)>0
    max_lambda = wall.rb(max(abs(lam0), abs(lam1))).abs_upper()
    kinetic, phase, spin, drift = wall.wave_parts(geom, harmonic=BASE)
    dims = (2*CAP[0]+sum(CAP[1:])+8, CAP[1]+9, CAP[2]+9, 15)
    residual = Ball.zeros(dims)
    residual[0, 0, 0, 0] = -wall.rb(lam0)
    residual[2, 0, 0, 0] = -wall.rb(lam1-lam0)

    def collect(data, field, scale, offset):
        return add_scaled_terms(residual, data, field, scale, offset, sigma, harmonic=BASE, widths=WIDTHS)

    tail = collect(phase, fields, Ball(1), -2)+collect(spin, fields, Ball(1), 0)
    tail += collect(zero, fields, wall.rb(Q(1, BASE)), 2)
    cutoff = LD(0)
    one = Ball(np.ones((1, 1, 1), dtype=LD))
    trunc_overlap = wall.rb(overlap_change).abs_upper()
    for i, (w, l) in enumerate(zip(wall.W, WIDTHS)):
        first = [wall.gauss_derivative(f, i) for f in fields]
        second = [wall.gauss_derivative(f, i) for f in first]
        tail += collect(kinetic[i], second, -wall.rb(w), 0)
        tail += collect(drift[i], first, wall.rb(w/BASE).sqrt(), 1)
        f_norm = up(sum(tail_norm(f, i, BASE, WIDTHS) for f in fields))
        d_norm = up(sum(tail_norm(f, i, BASE, WIDTHS) for f in first))
        trunc_overlap = up(trunc_overlap+f_norm)
        d1 = wall.rb(2/(Q('.15')*l)).abs_upper()
        d2 = wall.rb(10/(Q('.15')*l)**2).abs_upper()
        kmax = up(kinetic[i][1]+magnitude(kinetic[i][0]))
        bmax = up(np.linalg.norm(drift[i][1]+np.sum(abs(drift[i][0]), axis=(2, 3, 4))))
        cutoff += (kmax*(2*d1*wall.rb(BASE*w).sqrt().abs_upper()*d_norm+d2*f_norm)+
                   bmax*d1*f_norm)/BASE
        cutoff += max_lambda*tail_norm(one, i, BASE, WIDTHS)
    field_size = up(sum(wall.gaussian_norm(f) for f in fields))
    hermite = up(sum(exact_gaussian_norm(residual[i]) for i in range(dims[0])))
    defect = up(hermite+tail+cutoff+max_lambda*wall.rb(CROP).abs_upper())
    overlap = 1-up(trunc_overlap+field_size*wall.rb(CROP).abs_upper())
    margin = wall.rb(min(side*lam0, side*lam1)).abs_lower()-up(wall.rb(wall.LIFT/INVERSE_MASS).abs_upper()*defect)
    print('Endpoint', side, 'lambda interval endpoints, Hermite, Taylor tail, cutoff, defect, overlap, sign margin',
          *map(float, (lam0, lam1, hermite, tail, cutoff, defect, overlap, margin)), flush=True)
    assert overlap>LD('.97') and max_lambda<LD('.013')
    return defect,overlap,margin


def check():
    geom = uniform_geometry(harmonic=BASE, widths=WIDTHS)
    zero = curvature_series(geom)
    lifted,phase,higher,covector,drifts=inner_estimates(geom, zero)
    assert lifted>LD('.04726') and phase>LD('.36118')
    assert higher>LD('.26844') and covector>LD('.19637')
    assert np.all(drifts < [LD('2.61'), LD('5.06')])
    low,high,loss,extrinsic,hmax=physical_overlap(geom)
    assert np.min(low)>LD('.04') and np.max(high)<LD('16.5')
    assert loss<LD('.976') and extrinsic<LD('.431')
    assert np.all(hmax < [LD('1.18'), LD('1.01')])
    exterior()
    assert joined_inverse()>Q('.00339')
    for side in (-1, 1):
        assert endpoint(geom, zero, side)[2]>LD('.0008')


if __name__ == '__main__':
    check()
