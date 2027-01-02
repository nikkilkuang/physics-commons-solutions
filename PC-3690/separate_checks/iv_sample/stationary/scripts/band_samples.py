"""Part 3: numeric sanity at sample points of the bands (non-rigorous).

For each sample X (det one, s(X) in a band) and both orientations we evaluate the objective F
and its derivative along the certificate's tangent Xdot = X^2 - I - C X, then
    Phi = F + tau * dF/dt         (tau = last 'gradient' multiplier of the record)
which is what the record's kernel sum  B + sum w[f + g ydot/(p y)]  equals identically (the
heat identities and their derivatives vanish for every lattice).  The record certifies
Phi >= L on the band (under the floors and centre gates); F itself is only bounded at
stationary points, where dF/dt = 0.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import objective as ob  # noqa: E402
from common import BANDS, OUT, VPLUS, key_for, load, ins  # noqa: E402


def shape(x):
    return float((4 * np.sinh(x / 2) ** 2).sum())


def X_of(Qm, x):
    return Qm @ np.diag(np.exp(x)) @ Qm.T


def scale_to(x, s):
    lo, hi = 0.0, 4.0
    for _ in range(100):
        t = (lo + hi) / 2
        if shape(t * x) > s: hi = t
        else: lo = t
    return lo * x


def evaluate(data, X):
    a = ob.objectives(data, 'D5s', X, ob.flow(X))
    Xi = np.linalg.inv(X)
    b = ob.objectives(data, 'D5', Xi, -Xi @ ob.flow(X) @ Xi)
    return {0: a, 1: b}


def main():
    data = ob.build()
    rng = np.random.default_rng(2027)
    recs = {}
    for lo, hi in BANDS:
        for obj in ('E3', 'Wilson'):
            for rev in (0, 1):
                k = key_for(obj, rev, lo, hi)
                z, C, M, R, S = load(k)
                recs[(lo, hi, obj, rev)] = dict(tau=float(ins(z['gradient'][-1])), L=float(Q(C['lower'])), key=k)
    centre = evaluate(data, np.eye(5))
    out = dict(centre={f'{o}_{r}': float(centre[r][o][0]) for o in ('E3', 'Wilson') for r in (0, 1)}, samples=[])
    print('centre values', out['centre'], flush=True)
    per = 14
    for lo, hi in BANDS:
        for it in range(per):
            Qm, _ = np.linalg.qr(rng.normal(size=(5, 5)))
            if it < 4:
                k = it + 1; x = np.array([-(5 - k)] * k + [k] * (5 - k), float)
            else:
                x = rng.normal(size=5)
            x -= x.mean()
            s = [float(lo), float(hi), (float(lo) + float(hi)) / 2][it % 3]
            x = scale_to(x, s)
            X = X_of(Qm, x)
            ev = evaluate(data, X)
            row = dict(band=[lo, hi], s=shape(x), x=sorted(x.tolist()))
            for rev in (0, 1):
                r = ev[rev]
                floors = min(r['minq']) >= 1.0039 and min(r['minA']) >= 1.00195
                for obj in ('E3', 'Wilson'):
                    F, dF = map(float, r[obj])
                    info = recs[(lo, hi, obj, rev)]
                    row[f'{obj}_{rev}'] = dict(F=F, dFdt=dF, F_minus_vplus=F - float(VPLUS[obj]),
                                               Phi_minus_L=F + info['tau'] * dF - info['L'], floors_ok=floors,
                                               minq=r['minq'], minA=r['minA'])
            out['samples'].append(row)
            print(lo, hi, f"s={row['s']:.4f}",
                  ' '.join(f"{t}:F-v+={row[t]['F_minus_vplus']:.4f},Phi-L={row[t]['Phi_minus_L']:.4f}{'' if row[t]['floors_ok'] else '(floor!)'}"
                           for t in ('E3_0', 'E3_1', 'Wilson_0', 'Wilson_1')), flush=True)
            (OUT / 'band_samples.json').write_text(json.dumps(out, indent=1) + '\n')
    # summary
    summ = {}
    for lo, hi in BANDS:
        rows = [r for r in out['samples'] if r['band'] == [lo, hi]]
        for t in ('E3_0', 'E3_1', 'Wilson_0', 'Wilson_1'):
            ok = [r[t] for r in rows if r[t]['floors_ok']]
            summ[f'{lo}-{hi} {t}'] = dict(n=len(ok), min_F_minus_vplus=min((v['F_minus_vplus'] for v in ok), default=None),
                                           min_Phi_minus_L=min((v['Phi_minus_L'] for v in ok), default=None))
    out['summary'] = summ
    (OUT / 'band_samples.json').write_text(json.dumps(out, indent=1) + '\n')
    for k, v in summ.items():
        print(k, v, flush=True)


if __name__ == '__main__':
    main()
