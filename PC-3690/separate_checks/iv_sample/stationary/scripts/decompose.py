"""Numeric (non-rigorous) replay of the whole band chain at sample points X, using the
record's own proposal data but reviewer code for every quantity:

  Phi_cert(X) = B + sum_marked shells sum_charges w[f+g ydot/(py)] + sum_unmarked ...   (= F + tau dF/dt)
   (S1) each marked charge:  N w[f+g ydot/(py)] - P(y-1) - ydot Q(y-1) >= e_shell   (record scalar 'shells')
   (S2) each unmarked charge: f + g ydot/(py) >= 0
   (M)  a0.m(X) := sum_shells mean_charges[P(y-1)+ydot Q(y-1)];  G(X) := a0.m - h(X) - R.m(X) >= 0
        (G is the Gram/identity part of the rational reconstruction; R = record residuals,
         m(X) = 166 orbit moments computed here)
   (L)  R.m(X) >= R_0 - loss ;  h(X) >= d
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import objective as ob  # noqa: E402
from chain import KEYS  # noqa: E402
from common import BANDS, DATA, OUT, ins, key_for, load, spectral_terms  # noqa: E402
from moment_numeric import entries, orbit_means  # noqa: E402
from phi_cert import base_arb, kernels, weights  # noqa: E402

SHELLS = json.loads((DATA.parent / 'perfect_shells.json').read_text())['D5']


def ref_values(data):
    I = np.eye(5); Z = 0 * I
    out = {}
    for side, kind in ((0, 'D5s'), (1, 'D5')):
        p = ob.pieces(data, kind, I, Z)['H']
        out[side] = (p[0], p[2] ** 2)        # reference normalised q and squared area
    return out


def shell_table(side, p):
    tab = SHELLS['perfect_shells' if side else 'inverse_shells'][p - 1]
    d = float(Q(SHELLS['det']))
    return [(u / v * d ** ((1 - 2 * side) * p / 5), N) for u, v, N in tab]


def charge_terms(kern0, kern1, p, x, xd, t, td):
    """per-charge w K0 and d/dt(w K1), w = e^{-x}/t^{p-1}."""
    out = []
    for kern, der in ((kern0, False), (kern1, True)):
        poly, S = kern
        P = np.polynomial.polynomial.polyval(x, poly)
        dP = np.polynomial.polynomial.polyval(x, np.polynomial.polynomial.polyder(poly)) if len(poly) > 1 else 0 * x
        e = np.exp(-x)
        val = e * P; d = e * (dP - P) * xd
        for k, c in S.items():
            if c:
                val = val + c * ob.J(k, x); d = d + c * ob.dJ(k, x) * xd
        if p == 2:
            d = d / t - val * td / t ** 2; val = val / t
        out.append(d if der else val)
    return out


def main():
    data = ob.build()
    ob.ACUT = 1e9
    ref = ref_values(data)
    # shell membership on the reference and multiplicity check against the run's table
    member = {}
    for side in (0, 1):
        for p in (1, 2):
            r = ref[side][p - 1]
            tab = shell_table(side, p)
            mem = []
            for j, (b, N) in enumerate(tab):
                idx = np.nonzero(np.abs(r - b) < 1e-9 * b)[0]
                cnt = len(idx) // 2 if p == 1 else len(idx)
                if (p == 1 and b <= 23) or (p == 2 and b <= 30):
                    assert cnt == N, (side, p, j, b, cnt, N)
                mem.append((b, N, idx))
            member[(side, p)] = mem
    rng = np.random.default_rng(5150)
    res = []
    for lo, hi in BANDS:
        for it in range(2):
            Qm, _ = np.linalg.qr(rng.normal(size=(5, 5)))
            x = rng.normal(size=5) if it else np.array([-1., -1., -1., -1., 4.]) * rng.choice([1, -1])
            x -= x.mean()
            s = [float(lo), float(hi)][it]
            t0, t1 = 0.0, 4.0
            for _ in range(100):
                tm = (t0 + t1) / 2
                if float((4 * np.sinh(tm * x / 2) ** 2).sum()) > s: t1 = tm
                else: t0 = tm
            X = Qm @ np.diag(np.exp(t0 * x)) @ Qm.T
            Xd = ob.flow(X); Xi = np.linalg.inv(X)
            metric = {0: ('D5s', X, Xd), 1: ('D5', Xi, -Xi @ Xd @ Xi)}
            pc = {side: ob.pieces(data, *metric[side])['H'] for side in (0, 1)}
            m = orbit_means(entries(X))
            for obj in ('E3', 'Wilson'):
                for rev in (0, 1):
                    k = key_for(obj, rev, lo, hi)
                    z, C, M, R, S = load(k)
                    n = z['degree'] + 1; dd = z['derivative'] + 1
                    heat = [ins(v) for v in z['heat']]; g = [ins(v) for v in z['gradient']]
                    cv, cp = weights(obj, False); tau = float(g[-1])
                    K0 = kernels(heat[:n], heat[n:2 * n], cv, cp)
                    K1 = kernels(g[:dd], g[dd:2 * dd], tau * cv, tau * cp)
                    B = float(base_arb(z).mid())
                    phi = B; a0m = 0.0; worst_marked = np.inf; worst_unmarked = np.inf; esum = 0.0
                    marked = {s: set() for s in range(4)}
                    for kk, (slot, j, coeff) in enumerate(z['shells']):
                        marked[slot].add(j)
                    for slot in range(4):
                        p = 1 + slot // 2; side = (slot % 2) ^ rev
                        q, qd, A_, Ad = pc[side]
                        if p == 1:
                            xx, xd_, tt, td = ob.PI * q, ob.PI * qd, q, qd
                            yv, yd = q / ref[side][0], qd / ref[side][0]
                        else:
                            xx, xd_, tt, td = 2 * ob.PI * A_, 2 * ob.PI * Ad, A_, Ad
                            yv, yd = A_ ** 2 / ref[side][1], 2 * A_ * Ad / ref[side][1]
                        v0, v1 = charge_terms(K0[slot], K1[slot], p, xx, xd_, tt, td)
                        tot = v0 + v1
                        half = 0.5 if p == 1 else 1.0
                        phi += half * tot.sum()
                        inmarked = np.zeros(len(tot), bool)
                        for kk, (sl, j, coeff) in enumerate(z['shells']):
                            if sl != slot:
                                continue
                            b, N, idx = member[(side, p)][j]
                            inmarked[idx] = True
                            K = 4 // p
                            c = [float(ins(v)) for v in coeff]
                            Pv = np.polynomial.polynomial.polyval(yv[idx] - 1, c[:K + 1])
                            Qv = np.polynomial.polynomial.polyval(yv[idx] - 1, c[K + 1:])
                            supp = Pv + yd[idx] * Qv
                            resid = N * tot[idx] - supp
                            e_k = float(R['shells'][kk]['lower'])
                            worst_marked = min(worst_marked, float(resid.min() - e_k))
                            a0m += float(supp.mean()); esum += e_k
                        # unmarked charges: residual kernel (f + g ydot/(py)) = tot / w must be >= 0
                        um = ~inmarked
                        if um.any():
                            w = np.exp(-xx[um]) / (tt[um] if p == 2 else 1.0)
                            worst_unmarked = min(worst_unmarked, float((tot[um] / w).min()))
                    F, dF = map(float, ob.objectives(data, *metric[rev])[obj])
                    h = 0.0
                    z_ = np.linalg.eigvalsh(X)
                    tr = [float(((z_ - 1) ** kk).sum()) for kk in range(1, 5)] + [float(((1 / z_ - 1) ** kk).sum()) for kk in range(1, 5)]
                    for keys, cf in spectral_terms(z):
                        v = float(cf)
                        for i in keys:
                            v *= tr[i]
                        h += v
                    Rv = np.array([float(Q(r)) for r in M['residuals']])
                    Rm = float(Rv @ m)
                    rec = dict(key=k, s=s, phi_cert=phi, F_plus_tau_dF=F + tau * dF,
                               marked_min_resid_minus_e=worst_marked, unmarked_min_kernel=worst_unmarked,
                               a0m=a0m, h=h, Rm=Rm, G=a0m - h - Rm,
                               Rm_minus_lower=Rm - float(Q(M['lower'])), h_minus_d=h - float(Q(C['spectral_lower'])),
                               chain_lower=B + esum + a0m, L=float(Q(C['lower'])),
                               phi_minus_L=phi - float(Q(C['lower'])), e_sum=esum)
                    res.append(rec)
                    print(f"{k[7:30]} s={s:.3f} Phi-(F+tdF)={phi - F - tau * dF:.1e} marked:{worst_marked:.2e} "
                          f"unmarked:{worst_unmarked:.2e} G={rec['G']:.4e} Rm-low={rec['Rm_minus_lower']:.3e} "
                          f"h-d={rec['h_minus_d']:.3e} Phi-L={rec['phi_minus_L']:.4f}", flush=True)
                    (OUT / 'decompose.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main()
