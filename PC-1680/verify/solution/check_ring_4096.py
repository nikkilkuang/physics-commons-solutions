"""Check the N >= 4096 certificate in the original Lorentzian metric and by Sturm tests."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp

from check_ring_dirichlet import COV, PHASES, PRECISE_CONTACT, TENSORS, coefficients, metric_jets
from check_ring_physical_seed import FREQ, packet_jets
import enclose_ring_finite_wall as wall
from enclose_ring_12 import fine_contact_box
from enclose_ring_uniform import enclosed_constant
from validated.series import Poly, number


HERE = Path(__file__).resolve().parent
WIDTHS = np.array([.18, .30])
RATIONAL_WIDTHS = tuple(map(Q, ('.18', '.30')))
BASE = 4096
ARCHIVE = HERE/'ring_packets_4096.txt'


def sturm():
    s = sp.Symbol('s')
    psi = (2*s-1)**2
    chi = 1-psi
    dp = sp.diff(psi, s)
    variables = zip(map(Q, ('.23284483', '.08356263')), RATIONAL_WIDTHS,
                    map(Q, ('.78', '.90')), map(Q, ('1.18', '1.01')),
                    map(Q, ('1.087', '1.005')), map(Q, ('2.61', '5.06')))
    for w, width, alpha, h, upper_root, drift in variables:
        v = BASE*(w*width*s)**2
        cost = h*dp**2/(BASE*width**2)
        inner = chi**2*(Q('.0277016643')+Q('.045')*v)-cost-chi*dp*drift/(BASE*width)
        outer = psi**2*(Q('.36118')+alpha*v-Q('.976'))-cost-Q('1.724')*psi*dp*upper_root/(BASE*width)
        for eigen in map(Q, ('.044', '18.15')):
            poly = sp.Poly(inner+eigen*outer-Q('.025')*(chi**2+eigen*psi**2)**2-Q('.00339'), s)
            assert poly.eval(Q(1, 2))>0 and poly.eval(1)>0
            assert poly.count_roots(sp.Rational(1, 2), 1)==0
    print('Four exact Sturm tests above .00339 passed', flush=True)


def regeneration():
    tc, xc, jc = map(enclosed_constant, fine_contact_box())
    sigma = number('.555')+number('.015')*Poly.variable(0)
    geom = wall.step_geometry(tc-sigma/BASE, (xc, jc), widths=RATIONAL_WIDTHS)
    parts = wall.wave_parts(geom, harmonic=BASE)
    for side, (table, lam) in sorted(wall.saved_packets(ARCHIVE, (-1, 1)).items()):
        regenerated, value = wall.propose_packet(parts, side, harmonic=BASE, widths=RATIONAL_WIDTHS)
        difference = int(abs(regenerated-table).max())
        print('Regenerated packet', side, 'largest integer and eigenvalue discrepancies',
              difference, abs(value-lam), flush=True)
        assert difference<=3 and abs(value-lam)<=1


def original_mass():
    basis = np.loadtxt(HERE/'ring_finite_basis.txt')/1e9
    tensors = np.einsum('ia,i,ijk->ajk', basis, PHASES, TENSORS)
    points = np.array(list(product(np.linspace(-1, 1, 11), repeat=2)))
    z = points[np.max(abs(points), axis=1)>=.5]*WIDTHS
    lo, hi = np.full(2, np.inf), np.zeros(2)
    for sigma in (0, .285, .54, .57):
        metric, _, _ = metric_jets(float(PRECISE_CONTACT-sigma/BASE), z)
        q = np.linalg.inv(metric)
        n = -q[:, :, 0]/np.sqrt(-q[:, 0, 0, None])
        positive = q+2*n[:, :, None]*n[:, None, :]
        mu = np.sqrt(-np.linalg.det(metric))
        gram = np.einsum('aij,nik,njl,bkl->nab', tensors.conj(), positive, positive, tensors, optimize=True)
        for i, matrix in enumerate((positive, gram)):
            eigen = np.linalg.eigvalsh(mu[:, None, None]*matrix)
            lo[i] = min(lo[i], np.min(eigen))
            hi[i] = max(hi[i], np.max(eigen))
    print('Original metric J eigenvalue ranges on overlap', lo, hi, flush=True)
    assert np.all(lo>[.372, .04027]) and np.all(hi<[1.879, 16.355])


def quadrature(limit, order):
    # Split at every transition of the trial and of its source row separately.
    # On long Gaussian intervals also split at integer oscillator spacings.
    breaks = [0, .48*limit, .50*limit, .85*limit, limit]
    extra = list(np.arange(1., limit, 1.))
    positive = np.unique(breaks+extra)
    edges = np.r_[-positive[:0:-1], positive]
    nodes, weights = np.polynomial.legendre.leggauss(order)
    mid = (edges[:-1]+edges[1:])/2
    half = np.diff(edges)/2
    x = (mid[:, None]+half[:, None]*nodes).ravel()
    w = (half[:, None]*weights).ravel()*np.exp(-x*x)/np.sqrt(np.pi)
    return x, w


def direct_packets(n, order):
    archive = wall.saved_packets(ARCHIVE, (-1, 1))
    width = np.sqrt(n*FREQ)*WIDTHS
    quadratures = [quadrature(l, order) for l in width]
    y = np.stack(np.meshgrid(quadratures[0][0], quadratures[1][0], indexing='ij'), axis=-1).reshape(-1, 2)
    weights = np.outer(quadratures[0][1], quadratures[1][1]).ravel()
    z = y/np.sqrt(n*FREQ)
    basis = np.loadtxt(HERE/'ring_finite_basis.txt')/1e9
    inverse = np.linalg.inv(basis)
    norms = []
    for side, sigma in ((-1, .54), (1, .57)):
        table, integer = archive[side]
        eps = np.sqrt(BASE/n)
        p = table.astype(float)*2.**-44
        e0 = np.zeros_like(p)
        e0[0, 0, 0] = 1
        degrees = np.indices(p.shape[:2]).sum(axis=0)
        poly = e0+(p-e0)*np.where(degrees%2, eps, eps**2)[:, :, None]
        lam = (1-eps**2)*(FREQ.sum()-.69971095+.69342720*sigma)+eps**2*integer*2.**-40
        field, first, second, row = packet_jets(y, poly, n, WIDTHS)
        t = PRECISE_CONTACT-np.longdouble(str(sigma))/n
        error_sq = 0.
        for start in range(0, len(y), 128):
            ix = slice(start, start+128)
            (kin, _, spin, drift, zero), (metric, _, _) = coefficients(t, z[ix], True)
            phase = (np.linalg.inv(metric)@COV)@COV
            out = n*phase[:, None]*field[ix]
            out += np.einsum('nij,nj->ni', inverse@(spin+zero/n)@basis, field[ix])
            for i in (0, 1):
                out += np.sqrt(FREQ[i]/n)*np.einsum('nij,nj->ni', inverse@drift[i]@basis, first[i][ix])
                out -= FREQ[i]*kin[:, i, None]*second[i][ix]
            out[:, 0] -= lam*row[ix]
            error_sq += weights[ix]@np.sum(out*out, axis=1)
        norms.append(np.sqrt(error_sq))
    print('Original metric endpoint residuals, harmonic, order', n, order,
          *(format(v, '.11g') for v in norms), flush=True)
    return np.asarray(norms)


if __name__ == '__main__':
    sturm()
    regeneration()
    original_mass()
    for n in (4096, 4097, 8191):
        a, b = (direct_packets(n, order) for order in (5, 8))
        assert max(abs(b-a))<5e-7 and max(b)<.00121
