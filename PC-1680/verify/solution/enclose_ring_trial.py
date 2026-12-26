"""Enclose the physical Ricci residual of a specified finite-harmonic test tensor.

Exact Chebyshev quadrature applies after clearing the rational metric denominator.
Every stored integer coefficient is divided by 2^60. The cutoff is a C^4 polynomial
on each of its two transition bands and vanishes in a collar of the chart boundary.
"""
from functools import lru_cache
from fractions import Fraction
from itertools import product
from math import comb, prod
from pathlib import Path

import mpmath as mp
from mpmath import iv
import numpy as np

from check_ring_dirichlet import ENTRIES, PAIRS, metric_evaluator
from validated.arrayball import Ball, GUARD, LD, TINY, U, contract, sqrt


N = 32768
TRIAL_SHAPE = "0.94583367088772793"
DATA = Path(__file__).with_name("ring_trial_32768.npz")
PANELS = ((-98, -70), (-70, 70), (70, 98))
ORDERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
RELATIVE_RANGES = tuple(Fraction(k,100) for k in (20,12,15,19,9))
INVERSE_POWERS = (19,20,14,14,20)
MAJORANT_ORDERS = (14,10,10,12,8)


def retained_fraction(eta, power, order):
    return (1-eta)**power*sum(comb(power+j-1,j)*eta**j for j in range(order+1))


def weight_constants():
    lower = prod(retained_fraction(*args) for args in zip(RELATIVE_RANGES,INVERSE_POWERS,MAJORANT_ORDERS))
    norm_lower = retained_fraction(RELATIVE_RANGES[-1],4,8)
    # The L factor in the lower residual estimate costs two polynomial degrees.
    shorter = (14,10,10,11,8)
    lower_short = prod(retained_fraction(*args) for args in zip(RELATIVE_RANGES,INVERSE_POWERS,shorter))
    assert lower_short > Fraction(9968,10000)
    degx = sum(m*d for m,d in zip(MAJORANT_ORDERS,(2,2,4,0,1)))
    degy = sum(m*d for m,d in zip(MAJORANT_ORDERS,(2,2,0,4,1)))
    assert lower > Fraction(9974,10000) and norm_lower > Fraction(999999,1000000)
    assert (degx,degy) == (96,104) and 2*150-1 >= 2*(9+88)+max(degx,degy)
    assert 2*150-1 >= 2*(9+88)+max(degx,degy-4)+2


def exact_iv(binary):
    num, den = binary.as_integer_ratio()
    return iv.mpf(num)/den


def iv_ball(value):
    center = LD(mp.nstr(mp.mpf(value.mid), 45))
    radius = 2*U*max(abs(center), LD(1))
    assert abs(value-exact_iv(center)) < exact_iv(radius)
    return Ball(center, radius)


@lru_cache(maxsize=1)
def parameters():
    iv.dps = mp.mp.dps = 80
    t = iv.mpf(TRIAL_SHAPE)
    u = 2*iv.sqrt(t)/(2*(1+t)+iv.sqrt(4*(1+t)**2-4*t))
    return t, u


def derivative_int(coef, axis):
    # In the Chebyshev basis T'_n has integer coefficients.
    a = np.moveaxis(coef, axis, 0)
    d = np.zeros(a.shape, dtype=object)
    for k in range(len(a)-1, 0, -1):
        d[k-1] = 2*k*a[k]
        if k+1 < len(a):
            d[k-1] += d[k+1]
    d[0] //= 2
    return np.moveaxis(d, 0, axis)


class Trial:
    def __init__(self, path=DATA):
        parameters()
        with np.load(path, allow_pickle=False) as data:
            self.frame = data["frame"]
            self.center = data["center"]
            self.raw = data["coef"].astype(object)
        assert self.raw.shape[2] == 15 and self.frame.shape == (5, 5)
        assert np.all(self.frame[3:, :3] == 0) and np.all(self.frame[:3, 3:] == 0)
        assert self.frame[3, 4] == self.frame[4, 3] == 0
        self.width = [23, 16]
        self.coef = {}
        for dx, dy in ORDERS:
            table = self.raw
            for ax in [0]*dx+[1]*dy:
                table = derivative_int(table, ax)
            self.coef[dx, dy] = table

    def panel_factors(self, px, py):
        t, u = parameters()
        coords = []
        for axis, ends in enumerate((px, py)):
            q = iv.mpf([iv.mpf(ends[0])/100, iv.mpf(ends[1])/100])
            coords.append(exact_iv(self.center[axis])+exact_iv(self.frame[3+axis, 3+axis])*self.width[axis]*q/100)
        x, j = coords
        y = -1-(1-u)*j/u
        lam, nu = u*(1+t), u*u*t
        def H(x, y):
            return (1+lam**2-nu**2+2*lam*nu*(1-x*x)*y+2*x*lam*(1-y*y*nu**2)
                    +x*x*y*y*nu*(1-lam**2-nu**2))
        def G(x):
            return (1-x*x)*(1+u*x)*(1+u*t*x)
        factors = [abs(a) for a in (H(x,y),H(y,x),G(x),G(y),x-y)]
        for factor, eta in zip(factors,RELATIVE_RANGES):
            assert factor > 0
            assert 1-factor.a/factor.b < iv.mpf(eta.numerator)/eta.denominator
        den = abs(H(x, y)*H(y, x))**10*abs(G(x)*G(y))**7*(x-y)**8
        volume = H(x, y)/(x-y)**4
        assert den > 0 and volume > 0
        return float(den.a)/1.00000000000001, float(volume.a)/1.00000000000001, float(volume.b)*1.00000000000001


@lru_cache(maxsize=4)
def quadrature_nodes(n):
    mids, radii = [], []
    def sign_at(rational):
        # The integer recurrence gives the sign of T_n(p/q) exactly.
        p, q = rational.as_integer_ratio()
        prior, current = 1, p
        for _ in range(1,n):
            prior, current = current, 2*p*current-q*q*prior
        return (current > 0)-(current < 0)
    previous = Fraction(1)
    for index in range(n):
        enclosure = iv.cos(iv.pi*(2*index+1)/(2*n))
        val = iv_ball(enclosure)
        mids.append(val.mid.item())
        radii.append(val.rad.item())
        m = Fraction(*mids[-1].as_integer_ratio())
        r = Fraction(*radii[-1].as_integer_ratio())
        assert -1 < m-r < m+r < previous
        assert sign_at(m-r)*sign_at(m+r) == -1
        previous = m-r
    return Ball(mids, radii)


def cheb_table(points, degree):
    values = np.empty((points.mid.size, degree+1), dtype=LD)
    values[:, 0], values[:, 1] = 1, points.mid
    for n in range(2, degree+1):
        values[:, n] = 2*points.mid*values[:, n-1]-values[:, n-2]
    assert np.max(np.abs(values)) < LD('1.01') and np.max(points.abs_upper()) < LD('.982')
    # Error recurrence has impulse response U_n(x), bounded by 1/sqrt(1-x^2)<6 here.
    local = 3*np.max(points.rad)+12*U
    err = (6*(np.max(points.rad)+degree*local)+TINY)*GUARD
    return values, err


def field_table(raw, panel, degree, width):
    lo, hi = panel
    table, err = cheb_table(raw, degree)
    if lo == -70 and hi == 70:
        one = np.ones_like(raw.mid)
        cut = (Ball(one), Ball(0*one), Ball(0*one))
    else:
        sign = -1 if hi <= 0 else 1
        s = (100*sign*raw-70)/28
        a = 1-s
        # Polynomial 1-I_s(5,5), with analytic derivatives in physical z.
        c = sum(b*s**k*a**(9-k) for k, b in enumerate((1,9,36,84,126)))
        scale = Ball(10000)/(28*width)
        first = -630*sign*s**4*a**4*scale
        second = -2520*s**3*a**3*(1-2*s)*scale**2
        cut = (c, first, second)
    return raw, table, err, cut


def axis_tables(panel, degree, width, extra):
    nodes = quadrature_nodes(degree+extra)
    lo, hi = panel
    raw = (Ball(hi+lo)+(hi-lo)*nodes)/200
    return (*field_table(raw, panel, degree, width), nodes)


def evaluate_field(trial, xdata, ydata):
    x, vx, ex, cx, _ = xdata
    y, vy, ey, cy, _ = ydata
    raw = {}
    for (i, j), integers in trial.coef.items():
        # Use extended-precision matrix products. Each interior sum has at most
        # d_x+1 or d_y+1 terms, with no matrix inverse or eigensolve involved.
        ax, ay = integers.shape[:2]
        bound_factor = ex+ey+ex*ey+8*(ax+ay+4)*U
        # The very largest differentiated integer in this archive has 59 bits.
        # All integer-to-long-double conversions are exact before the dyadic scaling.
        assert max(abs(integers.min()), abs(integers.max())) < 2**63
        table = integers.astype(LD)*LD(2)**-60
        upper = np.sum(np.abs(table), axis=(0,1), dtype=LD)*(1+4*ax*ay*U)
        val = np.einsum('xm,mna->xna', vx, table, optimize=True)
        val = np.einsum('xna,yn->xya', val, vy, optimize=True)
        radius = (upper*bound_factor+TINY)*(1+16*U)
        raw[i, j] = (Ball(val, radius)*(Ball(100)/trial.width[0])**i
                     *(Ball(100)/trial.width[1])**j)
    def both(i, j):
        return cx[i][:,None,None]*cy[j][None,:,None]
    fields = []
    for (i, j) in ORDERS:
        # Only degrees through two occur in the jet of the product.
        parts = []
        for a, b in product(range(i+1), range(j+1)):
            factor = (2 if i == 2 and a == 1 else 1)*(2 if j == 2 and b == 1 else 1)
            parts.append(factor*both(i-a, j-b)*raw[a,b])
        value = sum(parts)
        fields.append(Ball(value.mid.reshape(-1,15), value.rad.reshape(-1,15)))
    return fields


def metric_data(trial, x, j):
    t, u = map(iv_ball, parameters())
    raw = metric_evaluator(sqrt)(t, u, x, j)
    frame = Ball(trial.frame.astype(LD))
    slots = []
    count = len(x.mid)
    for row, (a, b) in enumerate(ORDERS):
        matrix = Ball.zeros((count, 5, 5))
        for idx, (i, k) in enumerate(ENTRIES):
            matrix[:, i, k] = matrix[:, k, i] = raw[8*row+idx]
        g = contract('ia,nij->naj', frame, matrix)
        g = contract('naj,jb->nab', g, frame)
        # Continue all orbit basis vectors by -i, keeping real meridional slots.
        g[:, :3, :3] = -g[:, :3, :3]
        slots.append(g*frame[3,3]**a*frame[4,4]**b)
    g = slots[0]
    dg = Ball.zeros((count, 5, 5, 5))
    ddg = Ball.zeros((count, 5, 5, 5, 5))
    dg[:, 3], dg[:, 4] = slots[1:3]
    ddg[:, 3, 3], ddg[:, 3, 4], ddg[:, 4, 4] = slots[3:]
    ddg[:, 4, 3] = slots[4]
    inv = Ball.zeros((count, 5, 5))
    cof = Ball.zeros((count, 3, 3))
    for a, b in product(range(3), repeat=2):
        a1, a2, b1, b2 = (a+1)%3, (a+2)%3, (b+1)%3, (b+2)%3
        cof[:,a,b] = g[:,a1,b1]*g[:,a2,b2]-g[:,a1,b2]*g[:,a2,b1]
    determinant = sum(g[:,0,b]*cof[:,0,b] for b in range(3))
    inv[:, :3, :3] = cof.transpose(0,2,1)/determinant[:,None,None]
    inv[:, 3, 3], inv[:, 4, 4] = 1/g[:,3,3], 1/g[:,4,4]
    y = -1-(1-u)*j/u
    lam, nu = u*(1+t), u*u*t
    def H(x, y):
        return (1+lam**2-nu**2+2*lam*nu*(1-x**2)*y+2*x*lam*(1-y**2*nu**2)
                +x**2*y**2*nu*(1-lam**2-nu**2))
    def G(v):
        return (1-v**2)*(1+u*v)*(1+u*t*v)
    den = (H(x,y)*H(y,x))**10*(G(x)*G(y))**7*(x-y)**8
    return g, inv, dg, ddg, den, H(x,y)/(x-y)**4


def curvature_linear(second):
    return (second.transpose(0,3,1,2,4)+second.transpose(0,1,3,4,2)
            -second.transpose(0,1,3,2,4)-second.transpose(0,3,1,4,2))/2


def lower_connection(first):
    return (first.transpose(0,2,1,3)+first.transpose(0,2,3,1)-first)/2


def quadratic(lower, gamma):
    return contract('nmad,nmbc->nabcd', lower, gamma)-contract('nmac,nmbd->nabcd', lower, gamma)


def ricci_variation(trial, x, j, fields):
    count = len(x.mid)
    _, inv, dg, ddg, den, volume = metric_data(trial, x, j)
    tensors = []
    for field in fields:
        mat = Ball.zeros((count, 5, 5))
        mat[:, PAIRS[0], PAIRS[1]] = mat[:, PAIRS[1], PAIRS[0]] = field
        mat[:, :3, :3] = -mat[:, :3, :3]
        tensors.append(mat)
    base, hx, hy, hxx, hxy, hyy = tensors
    h = base/N
    frame = Ball(trial.frame.astype(LD))
    k = 2*frame[1,:3]-frame[2,:3]
    dh = Ball.zeros((count, 5, 5, 5))
    ddh = Ball.zeros((count, 5, 5, 5, 5))
    dh[:, :3] = k[None,:,None,None]*base[:,None]
    dh[:, 3], dh[:, 4] = hx/N, hy/N
    ddh[:, :3, :3] = N*k[None,:,None,None,None]*k[None,None,:,None,None]*base[:,None,None]
    for i, deriv in ((3, hx), (4, hy)):
        ddh[:, :3,i] = ddh[:,i,:3] = k[None,:,None,None]*deriv[:,None]
    ddh[:,3,3], ddh[:,3,4], ddh[:,4,3], ddh[:,4,4] = [v/N for v in (hxx,hxy,hxy,hyy)]
    lower, dlower = lower_connection(dg), lower_connection(dh)
    gamma = contract('nst,ntab->nsab',inv,lower)
    dinv = -contract('nai,nij->naj', inv, h)
    dinv = contract('naj,njb->nab', dinv, inv)
    dgamma = contract('nst,ntab->nsab', dinv, lower)+contract('nst,ntab->nsab', inv, dlower)
    curv = curvature_linear(ddg)+quadratic(lower, gamma)
    dcurv = curvature_linear(ddh)+quadratic(dlower,gamma)+quadratic(lower,dgamma)
    result = 2*(contract('nac,nabcd->nbd', dinv, curv) + contract('nac,nabcd->nbd', inv, dcurv))
    return base, result, den, volume


def panel_check(trial, px, py, constant_weight=False, batch=256):
    degree_x, degree_y = [a-1 for a in trial.raw.shape[:2]]
    extra = 100 if constant_weight else 150
    xd = axis_tables(px, degree_x, trial.width[0], extra)
    yd = axis_tables(py, degree_y, trial.width[1], extra)
    fields = evaluate_field(trial, xd, yd)
    xraw, yraw = xd[0], yd[0]
    qx, qy = xd[-1], yd[-1]
    sx, sy = xraw.mid.size, yraw.mid.size
    npts = sx*sy
    x = Ball(trial.center[0])+Ball(trial.frame[3,3])*trial.width[0]*xraw/100
    j = Ball(trial.center[1])+Ball(trial.frame[4,4])*trial.width[1]*yraw/100
    den_lo, vol_lo, vol_hi = trial.panel_factors(px, py)
    valid_sum, norm_sum, largest_radius = LD(0), LD(0), LD(0)
    residual_lower, norm_upper = LD(0), LD(0)
    for offset in range(0,npts,batch):
        subset = np.arange(offset,min(npts,offset+batch))
        ix, iy = subset//sy, subset%sy
        h, r, den, volume = ricci_variation(trial, x[ix], j[iy], [field[subset] for field in fields])
        assert np.min(den.abs_lower()) >= den_lo
        weight = ((1-qx[ix]**2)*(1-qy[iy]**2)).abs_lower()
        if constant_weight:
            residual = r.abs_upper()*den.abs_upper()[:,None,None]
            valid_sum += np.sum(residual**2, dtype=LD)
            norm_sum += np.sum(h.abs_lower()**2*weight[:,None,None], dtype=LD)
        else:
            assert np.min(volume.abs_lower()) >= vol_lo and np.max(volume.abs_upper()) <= vol_hi
            valid_sum += np.sum(r.abs_upper()**2*volume.abs_upper()[:,None,None], dtype=LD)
            norm_sum += np.sum(h.abs_lower()**2*(weight*volume.abs_lower())[:,None,None], dtype=LD)
            residual_lower += np.sum(r.abs_lower()**2*(weight*volume.abs_lower())[:,None,None], dtype=LD)
            norm_upper += np.sum(h.abs_upper()**2*volume.abs_upper()[:,None,None], dtype=LD)
        largest_radius = max(largest_radius, np.max(r.rad))
    # The common pi^2 and coordinate scale cancel in the final quotient.
    # The safeguards dominate positive summation errors over all samples and components.
    safeguard = 1+LD('1e-9')
    assert 100*npts*U < safeguard-1
    area = LD((px[1]-px[0])*(py[1]-py[0]))/npts
    if constant_weight:
        return (vol_hi*area*valid_sum/den_lo**2*safeguard, vol_lo*area*norm_sum/safeguard, largest_radius, 0, 0)
    return (area*valid_sum*safeguard*10000/9974, area*norm_sum/safeguard*999999/1000000, largest_radius,
            area*residual_lower/safeguard*9968/10000, area*norm_upper*safeguard*1000000/999999)


_TRIAL = None
_CONSTANT_WEIGHT = False


def worker(panels):
    return (panels, *panel_check(_TRIAL, *panels, constant_weight=_CONSTANT_WEIGHT))


def check(jobs=3, constant_weight=False):
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    global _TRIAL, _CONSTANT_WEIGHT
    weight_constants()
    _TRIAL = Trial()
    _CONSTANT_WEIGHT = constant_weight
    metric_evaluator(sqrt)
    upper = lower = residual_lower = norm_upper = LD(0)
    panels = list(product(PANELS, repeat=2))
    def report(results):
        nonlocal upper, lower, residual_lower, norm_upper
        for (px, py), numerator, denominator, radius, numerator_lower, denominator_upper in results:
            upper += numerator
            lower += denominator
            residual_lower += numerator_lower
            norm_upper += denominator_upper
            print("Panel", px, py, "squared upper, squared lower, largest slot radius",
                  *(format(float(v), '.6g') for v in (numerator, denominator, radius)), flush=True)
    if jobs == 1:
        report(map(worker, panels))
    else:
        with ProcessPoolExecutor(max_workers=jobs, mp_context=get_context("fork")) as pool:
            report(pool.map(worker, panels))
    assert lower > 0
    bound = np.sqrt(upper/lower)*(1+LD('1e-9'))
    limit = "0.000002572" if constant_weight else "0.00000003012"
    assert bound < LD(limit)*(1-4*U)
    print("Finite-frequency physical residual, computed majorant", format(float(bound), '.12g'), flush=True)
    print("PASS  strict physical residual upper bound", limit, flush=True)
    if not constant_weight:
        minorant = np.sqrt(residual_lower/norm_upper)*(1-LD('1e-9'))
        scaled = Fraction(*minorant.as_integer_ratio())*10**12
        lower_steps = (scaled.numerator-1)//scaled.denominator
        assert lower_steps >= 6442
        print("Finite-frequency physical residual, computed minorant", format(float(minorant), '.12g'), flush=True)
        print("PASS  strict physical residual lower bound", f"{lower_steps}e-12", flush=True)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, choices=range(1,5), default=3)
    parser.add_argument("--constant-weight", action="store_true", help="use one denominator and volume bound per panel")
    args = parser.parse_args()
    check(args.jobs, args.constant_weight)
