"""Check of the record's scalar offset B and of its kernel identity (reviewer implementation
from the math in global_bound.md / paired_matrix.md, not from the run's code).

(1) Rigorous (Arb): B = cv(-1/5-c) + cp(-5/8 - xi(2)(1/5+c) - xi'(2))
                       + sum_{j odd} a_j - sum_{j odd} b_j (5/6 - (pi/6)(1+2j/3)),
    a = heat[:8], b = heat[8:16] (Fraction(str(float))), compared with the record's 'base' ball.
(2) Numeric: at sample X, the record's stationary functional
      Phi_cert(X) = B + sum_charges w [f + g ydot/(p y)]
    built from the heat multipliers (f) and the gradient multipliers (g: u, v, tau), is compared
    with F(X) + tau dF/dt(X) from objective.py. They must agree if (J),(K) hold for every
    lattice and the record's kernels encode the objective as claimed.
"""
import json
import sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import numpy as np
from flint import arb, arb_series, ctx

sys.path.insert(0, str(Path(__file__).resolve().parent))
import objective as ob  # noqa: E402
from common import BANDS, OUT, ins, key_for, load  # noqa: E402

ctx.prec = 200


def A(q):
    q = Q(q)
    return arb(q.numerator) / arb(q.denominator)


PIa = arb.pi()


def xi_arb(z):
    return ((-z / 2) * PIa.log()).exp() * (z / 2).gamma() * z.zeta()


X2a, X4a, X5a = xi_arb(arb(2)), xi_arb(arb(4)), xi_arb(arb(5))
X2Pa = xi_arb(arb_series([2, 1], 2))[1]
CFPa = (arb.const_euler() - (4 * PIa).log()) / 2


def weights(obj, arbmode=True):
    if arbmode:
        if obj == 'Wilson':
            return arb(5).zeta() / X5a, arb(5).zeta() * PIa / (15 * X5a * X4a)
        return arb(0), 1 / (X5a * X4a)
    if obj == 'Wilson':
        return ob.ZETA5 / ob.XI5, ob.ZETA5 * ob.PI / (15 * ob.XI5 * ob.XI4)
    return 0.0, 1 / (ob.XI5 * ob.XI4)


def base_arb(z):
    heat = [ins(v) for v in z['heat']]
    n = z['degree'] + 1
    a, b = heat[:n], heat[n:2 * n]
    cv, cp = weights(z['objective'])
    B = cv * (-arb(1) / 5 - CFPa) + cp * (-arb(5) / 8 - X2a * (arb(1) / 5 + CFPa) - X2Pa)
    for j in range(1, n, 2):
        B += A(a[j])
        B -= A(b[j]) * (arb(5) / 6 - PIa / 6 * (1 + arb(2 * j) / 3))
    return B


def lag(j, d):
    """coefficients of P_{j,d}(x) = sum_h (-2)^h C(j,h)/(d)_h x^h."""
    out = []; poch = Q(1)
    for h in range(j + 1):
        if h:
            poch *= d + h - 1
        out.append(Q((-2) ** h * comb(j, h)) / poch)
    return out


def kernels(a, b, cv, cp):
    """Four slot kernels as (poly coeffs, {S-index: coeff}); slots: VH, VG, WH, WG."""
    eps = lambda j: (-1) ** j
    polys = []
    for du in (0, 1):
        c = np.zeros(len(a))
        for j, aj in enumerate(a):
            s = float(aj) * (1 if du == 0 else -eps(j))
            for h, t in enumerate(lag(j, Q(5, 2))):
                c[h] += s * float(t)
        polys.append(c)
    for du in (0, 1):
        c = np.zeros(len(b))
        for j, bj in enumerate(b):
            s = float(bj) * (1 if du == 0 else -eps(j))
            for h, t in enumerate(lag(j, Q(3))):
                c[h] += s * float(t)
        polys.append(c)
    summ = sum(float(x) for x in b) / 2
    alt = sum(float(x) * eps(j) for j, x in enumerate(b)) / 2
    S = [{1: cp + summ, 1.5: -cp / 4 - alt, 2.5: cv},
         {1.5: cp + summ, 1: -cp / 4 - alt, 0: cv},
         {-1: 2 * cp}, {4: 2 * cp}]
    return list(zip(polys, S))


def slot_sum(kern, x, xd, area=None, aread=None):
    """sum of w(x) K(x) and its t-derivative; vectors: w=e^-x (sum over +-, halved);
    planes: w=e^-x/A."""
    poly, S = kern
    P = np.polynomial.polynomial.polyval(x, poly)
    dP = np.polynomial.polynomial.polyval(x, np.polynomial.polynomial.polyder(poly)) if len(poly) > 1 else 0 * x
    e = np.exp(-x)
    val = e * P; der = e * (dP - P) * xd
    for k, c in S.items():
        if c == 0:
            continue
        val = val + c * ob.J(k, x); der = der + c * ob.dJ(k, x) * xd
    if area is None:
        return 0.5 * val.sum(), 0.5 * der.sum()
    return (val / area).sum(), (der / area - val * aread / area ** 2).sum()


def phi_cert(z, p, Bf):
    n = z['degree'] + 1; dd = z['derivative'] + 1
    heat = [ins(v) for v in z['heat']]
    g = [ins(v) for v in z['gradient']]
    a, b = heat[:n], heat[n:2 * n]
    u, v, tau = g[:dd], g[dd:2 * dd], float(g[-1])
    cv, cp = weights(z['objective'], False)
    K0 = kernels(a, b, cv, cp)
    K1 = kernels(u, v, tau * cv, tau * cp)
    qH, qdH, AH, AdH = p['H']; qG, qdG, AG, AdG = p['G']
    args = [(ob.PI * qH, ob.PI * qdH, None, None), (ob.PI * qG, ob.PI * qdG, None, None),
            (2 * ob.PI * AH, 2 * ob.PI * AdH, AH, AdH), (2 * ob.PI * AG, 2 * ob.PI * AdG, AG, AdG)]
    f = sum(slot_sum(k, *ar)[0] for k, ar in zip(K0, args))
    gpart = sum(slot_sum(k, *ar)[1] for k, ar in zip(K1, args))
    # the heat part of f alone (should equal the objective's lattice part + identity constants)
    return Bf + f + gpart, tau


def main():
    data = ob.build()
    res = dict(base=[], identity=[])
    for lo, hi in BANDS:
        for obj in ('E3', 'Wilson'):
            for rev in (0, 1):
                k = key_for(obj, rev, lo, hi)
                z, C, M, R, S = load(k)
                B = base_arb(z)
                rl, rh = Q(R['base'][0]), Q(R['base'][1])
                ok = bool(A(rl) <= B and B <= A(rh)) or bool(B.overlaps(A(rl).union(A(rh))))
                res['base'].append(dict(key=k, mine=str(B), record=[float(rl), float(rh)],
                                        mine_lower_minus_record_lower=float((B - A(rl)).mid()),
                                        contained=bool(A(rl) <= B.lower() and B.upper() <= A(rh)), overlaps=ok))
                print(k[7:32], 'B mine', B.str(18), 'record', R['base'], 'contained', res['base'][-1]['contained'], flush=True)
    rng = np.random.default_rng(99)
    ob.ACUT = 1e9   # keep every enumerated plane: heat polynomials decay slowly
    for lo, hi in BANDS[1:]:   # innermost band: multipliers ~1e5, truncated sums cannot resolve it
        for it in range(2):
            Qm, _ = np.linalg.qr(rng.normal(size=(5, 5)))
            x = rng.normal(size=5); x -= x.mean()
            s = [float(lo), float(hi)][it]
            t0, t1 = 0.0, 4.0
            for _ in range(100):
                t = (t0 + t1) / 2
                if float((4 * np.sinh(t * x / 2) ** 2).sum()) > s: t1 = t
                else: t0 = t
            X = Qm @ np.diag(np.exp(t0 * x)) @ Qm.T
            Xd = ob.flow(X); Xi = np.linalg.inv(X)
            for rev in (0, 1):
                kind, M_, Md = ('D5s', X, Xd) if rev == 0 else ('D5', Xi, -Xi @ Xd @ Xi)
                pcs = ob.pieces(data, kind, M_, Md)
                objs = ob.objectives(data, kind, M_, Md)
                for obj in ('E3', 'Wilson'):
                    k = key_for(obj, rev, lo, hi)
                    z = load(k)[0]
                    Bf = float(base_arb(z).mid())
                    phi, tau = phi_cert(z, pcs, Bf)
                    F, dF = map(float, objs[obj])
                    res['identity'].append(dict(key=k, s=s, phi_cert=phi, F_plus_tau_dF=F + tau * dF, F=F,
                                                diff=phi - (F + tau * dF), B=Bf))
                    print(k[7:32], f's={s:.3f} Phi_cert={phi:.9f}  F+tau*dF={F + tau * dF:.9f}  diff={phi - F - tau * dF:.2e}', flush=True)
    (OUT / 'phi_cert.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main()
