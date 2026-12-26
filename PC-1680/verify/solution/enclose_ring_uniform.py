"""Physical form estimates for all reciprocal harmonics down to zero."""
from fractions import Fraction as Q
from math import prod

import numpy as np
import sympy as sp

from enclose_ring_12 import LEFT, RIGHT, fine_contact_box, root_interval
from enclose_ring_exterior import CENTER, SCALE, enclose
from enclose_ring_exterior_join import local_constants, polynomial_lower
from enclose_ring_finite_wall import (
    ALPHA, B, N, SIGMA_MID, SIGMA_RADIUS, SPIN, W, WIDTH, gauss_derivative, gaussian_moment,
    gaussian_norm, oscillator_coeff, rb, saved_packets, step_geometry, times_y, wall_form,
    wave_parts, zero_bound,
)
from validated.arrayball import Ball, contract
from validated.exterior_bernstein import Bank as ExteriorBank
from validated.series import CAP, LD, Poly, magnitude, number, up


SIGMA_LOW, SIGMA_HIGH = SIGMA_MID-SIGMA_RADIUS, SIGMA_MID+SIGMA_RADIUS


def enclosed_constant(bounds):
    lo, hi = bounds
    center = number((lo+hi)/2)
    center.err = up(center.err+number((hi-lo)/2).norm())
    return center


def uniform_geometry(harmonic=N, widths=WIDTH):
    exact = list(map(enclosed_constant, fine_contact_box()))
    detuning = number(SIGMA_HIGH/harmonic)*Poly.variable(0)
    return step_geometry(exact[0]-detuning, exact[1:], widths=widths)


def phase_split(potential):
    # tau=sigma*N0/(sigma_high*N). The value and both spatial derivatives
    # vanish exactly at tau=X=Y=0, by the critical contact equations.
    base = potential.c[:1].copy()
    base[0, 0, 0] = base[0, 1, 0] = base[0, 0, 1] = 0
    fixed = Poly.from_array(base, potential.err)
    divided = Poly.from_array(potential.c[1:].copy(), potential.err)
    return fixed, divided


def phase_comparisons(potential):
    fixed, divided = phase_split(potential)
    osc = sum((number(w*width)*Poly.variable(i+1))**2 for i, (w, width) in enumerate(zip(W, WIDTH)))
    surplus = fixed-number(ALPHA)*osc
    c = surplus.c[0].copy()
    main1, main2 = c[2, 0], c[0, 2]
    c[2, 0] = c[0, 2] = 0
    mixed = abs(c[1, 1])/2
    lower1 = main1-up(magnitude(c[2:, :])+mixed+surplus.err)
    lower2 = main2-up(magnitude(c[:2, 2:])+mixed+surplus.err)
    print("Contact quadratic surplus, diagonal lower bounds",float(lower1),float(lower2),flush=True)
    assert min(lower1,lower2)>LD('1e-14')
    movement = N*divided/number(SIGMA_HIGH)-number(B)
    return [N*surplus+number(sigma)*movement for sigma in (SIGMA_LOW,SIGMA_HIGH)]


def packet_polynomials(side, archive=None):
    integers, lam_int = (saved_packets() if archive is None else archive)[side]
    p = integers.astype(LD)*LD(2)**-44
    even = np.indices(p.shape[:2]).sum(axis=0)%2 == 0
    ground = np.zeros_like(p)
    ground[0, 0, 0] = 1
    fields = [Ball(v) for v in (ground, p*(~even)[:, :, None], p*even[:, :, None]-ground)]
    overlap_change = Q(-1)
    for i, j in np.ndindex(integers.shape[:2]):
        if i%2 == j%2 == 0:
            overlap_change += (Q(int(integers[i, j, 0]), 2**44)*
                               Q(prod(range(1, i, 2))*prod(range(1, j, 2)), 2**((i+j)//2)))
    return fields, Q(lam_int, 2**40), abs(overlap_change)


def add_scaled_terms(residual, data, fields, scale, offset, sigma, harmonic=N, widths=WIDTH):
    """Collect powers of epsilon after multiplying each spatial monomial."""
    co, err = data
    gx, gy = np.indices(CAP[1:])
    for t_power in range(CAP[0]):
        coeff, _ = oscillator_coeff((co, err), 1, t_power, harmonic=harmonic, widths=widths)
        matrix = coeff.mid.ndim == 4
        if matrix:
            coeff = coeff.transpose(2, 3, 0, 1)
        coeff = coeff * (scale * rb((sigma/SIGMA_HIGH)**t_power))
        exponent = offset+2*t_power+gx+gy
        # Only the potential has negative offset. Its coefficients of parabolic
        # degree less than two vanish by the exact first-contact conditions.
        valid = exponent >= 0
        for power, field in enumerate(fields):
            for i, j in np.ndindex(field.mid.shape[:2]):
                vector = field[i, j]
                if not np.any(vector.mid) and not np.any(vector.rad):
                    continue
                product = (contract('xyab,b->xya', coeff, vector) if matrix else
                           coeff[:, :, None]*vector)
                indices = (power+exponent[valid], i+gx[valid], j+gy[valid])
                residual[indices] = residual[indices]+product[valid]

    norm_err = up(np.sqrt(np.sum(np.asarray(err, dtype=LD)**2)))
    size = LD(0)
    for field in fields:
        size += gaussian_norm(field)
        if offset == -2:
            for i, (w, width) in enumerate(zip(W, widths)):
                size += (rb(1/(harmonic*w*width**2)).abs_upper() *
                         gaussian_norm(times_y(times_y(field, i), i)))
    return up(scale.abs_upper()*norm_err*size)


def sum_residual_norms(residual):
    # L2 triangle inequality on Gaussian monomials in each epsilon coefficient.
    term_norm = np.sqrt(np.sum(residual.abs_upper()**2, axis=-1))
    weights = np.outer([gaussian_moment(i) for i in range(term_norm.shape[1])],
                       [gaussian_moment(i) for i in range(term_norm.shape[2])])
    return up(np.sum(term_norm*weights))


def packet(parts, side, tensor_zero):
    sigma = SIGMA_MID+side*SIGMA_RADIUS
    fields, lambda1, overlap_error = packet_polynomials(side)
    lambda0 = sum(W)-SPIN+B*sigma
    # lambda(eps)=(1-eps^2)*lambda0+eps^2*lambda1
    assert min(side*lambda0, side*lambda1)>Q('.008')
    max_lambda = max(abs(lambda0), abs(lambda1))
    kinetic, potential, spin, drift = parts
    capacity = (2*CAP[0]+sum(CAP[1:])+6, CAP[1]+6, CAP[2]+6, 15)
    residual = Ball.zeros(capacity)
    residual[0, 0, 0, 0] = -rb(lambda0)
    residual[2, 0, 0, 0] = -rb(lambda1-lambda0)
    tail = add_scaled_terms(residual, potential, fields, Ball(1), -2, sigma, N, WIDTH)
    tail += add_scaled_terms(residual, spin, fields, Ball(1), 0, sigma, N, WIDTH)
    field_size = up(sum(gaussian_norm(f) for f in fields))
    cutoff = LD(0)
    one = Ball(np.ones((1, 1, 1), dtype=LD))
    overlap_error = rb(overlap_error).abs_upper()
    for i, (w, width) in enumerate(zip(W, WIDTH)):
        first = [gauss_derivative(f, i) for f in fields]
        second = [gauss_derivative(f, i) for f in first]
        tail += add_scaled_terms(residual, kinetic[i], second, -rb(w), 0, sigma, N, WIDTH)
        tail += add_scaled_terms(residual, drift[i], first, rb(w/N).sqrt(), 1, sigma, N, WIDTH)
        tail_f = up(sum(gaussian_norm(f, i) for f in fields))
        tail_d = up(sum(gaussian_norm(f, i) for f in first))
        overlap_error += tail_f
        d1 = rb(2/(Q(3, 20)*width)).abs_upper()
        d2 = rb(10/(Q(3, 20)*width)**2).abs_upper()
        kmax = up(kinetic[i][1]+magnitude(kinetic[i][0]))
        dmax = np.sum(abs(drift[i][0]), axis=(2, 3, 4))+drift[i][1]
        cutoff += (kmax*(2*d1*rb(N*w).sqrt().abs_upper()*tail_d+d2*tail_f)
                   + up(np.sqrt(np.sum(dmax**2)))*d1*tail_f)/N
        cutoff += rb(max_lambda).abs_upper()*gaussian_norm(one, i)
    poly_error = sum_residual_norms(residual)
    z_error = up(tensor_zero*field_size/N)
    crop = rb(Q('.00014')).abs_upper()
    defect = up(poly_error+tail+z_error+cutoff+crop*rb(max_lambda).abs_upper())
    overlap_lower = 1-up(overlap_error+crop*field_size)
    print("All-harmonic endpoint",side,"lambda extrema",float(lambda0),float(lambda1),
          "polynomial, series, zero-order, cutoff, full defect, cropped overlap",
          *map(float,(poly_error,tail,z_error,cutoff,defect,overlap_lower)),flush=True)
    return defect, overlap_lower, min(side*lambda0,side*lambda1)


def outer_mass():
    # The exterior checker measures the normalized radii from its archived
    # binary center. Allow for the shift to the exact critical point.
    for interval, center, scale, width in zip(fine_contact_box()[1:], CENTER, SCALE, WIDTH):
        difference = max(abs(x-Q(float(center))) for x in interval)
        assert difference/(abs(Q(float(scale)))*width) < Q(1, 10**8)
    t = LEFT-SIGMA_HIGH/N, RIGHT
    bounds = ((root_interval(t[0])[0], root_interval(t[1])[1]), t)
    lower, loss = enclose(start=.499999, tol=.66, bank=ExteriorBank(bounds), harmonic=N)
    assert lower>4.38e-6 and loss<.65999


def global_lower(geom, numbers):
    lifted, phase, higher, covector, drift = numbers
    assert lifted>.0401 and phase>.373 and higher>.282 and covector>.0209 and drift<4.81
    amin, amax, hmax, covdrift, extrinsic = local_constants(16, geom)
    assert amin>.0230001 and amax<12.9999 and hmax<1.159999 and covdrift<4.81 and extrinsic<.409999
    s = sp.Symbol('s', real=True)
    chi, psi = 2*(1-s), 2*s-1
    reserve = Q('.018')
    tensor_mass = Q('.0401')-reserve*(sum(W)+2*min(W))-2*Q('.14')*Q('.00014')
    covector_mass = Q('.0209')-reserve*sum(W)
    least = []
    for mass, target in ((tensor_mass, Q('.0313')), (covector_mass, Q('.015'))):
        assert mass > target
        for a in (Q('.00575'), Q('3.25')):
            inner = chi**2*(mass+reserve*Q('5.85')*s**2)-Q('.00554')-Q('.00184')*chi
            outer = Q('.34')*psi**2*(Q('.373')+Q('.78')*Q('5.85')*s**2)-Q('.00554')-Q('.00068')*psi
            margin = polynomial_lower(inner+a*outer-target*(chi**2+a*psi**2)**2, s)
            least.append(margin)
    assert min(least)>0
    print("Uniform annulus least Bernstein coefficient", float(min(least)), flush=True)


def check():
    geom = uniform_geometry()
    differences = phase_comparisons(geom[4])
    zero = zero_bound(geom,8)
    values = wall_form(geom,zero,64,comparisons=differences)
    print("Uniform lifted, phase surplus, higher tensor, covector, drift",*map(float,values),flush=True)
    outer_mass()
    global_lower(geom,values)
    parts = wave_parts(geom)
    for side in (-1, 1):
        defect, overlap, sign = packet(parts,side,zero[0])
        assert defect<LD('.000911') and overlap>LD('.9998')
        margin = rb(sign).abs_lower()-rb(Q('.14')/Q('.0313')).abs_upper()*defect
        print("Uniform physical sign numerator absolute margin",float(margin),flush=True)
        assert margin>LD('.0047')


if __name__ == "__main__":
    check()
