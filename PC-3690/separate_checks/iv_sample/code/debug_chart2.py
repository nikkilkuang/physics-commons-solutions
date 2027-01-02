import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from pathlib import Path
import numpy as np
import iv2, iv3, iv_chart
from flint import arb
RC, BD, CHN, IDX = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
S = [s for s in json.loads((RC / 'reflection_sample.json').read_text())['samples'] if s['chart'] == CHN and s['index'] == IDX][0]
par = {z['chart']: z['parity'] for z in json.load(open(BD / 'pivot_charts/radius300_input_checks/parities.json'))['charts']}
inp = S['input']; rp = inp[len('/workspace/'):] if inp.startswith('/workspace/') else inp
C = iv_chart.Chart(str(BD.parent.parent / rp), par[CHN])
TG = iv2.Tangents(str(Path(__file__).resolve().parent.parent / 'data' / 'tangent_tables.pkl'))
seen = [0]
oer = iv3.energy_row
def er(obj, o, ch, G0, tg):
    row = oer(obj, o, ch, G0, tg); mk = row.make
    def mk2():
        A, B, c = mk()
        if (not all(x.is_finite() for r in A for x in r) or not all(x.is_finite() for r in B for x in r)) and seen[0] < 3:
            seen[0] += 1
            cells = {n: c_.cell_contents for n, c_ in zip(mk.__code__.co_freevars, mk.__closure__)}
            tens = cells['tensor']; tc = {n: c_.cell_contents for n, c_ in zip(tens.__code__.co_freevars, tens.__closure__)}
            parts = tc['parts']
            for s in (0, 1):
                for kind, X, w, tag in parts[s]:
                    if kind == 'v':
                        print('side', s, 'vec', 'n', len(w), 'w finite', np.isfinite(w).all(), 'w min', w.min(), flush=True)
                    else:
                        Aa, Ba, Q = X; dq = Q[:, 0] * Q[:, 2] - Q[:, 1] ** 2
                        print('side', s, 'plane', 'n', len(w), 'w finite', np.isfinite(w).all(), 'Q finite', np.isfinite(Q).all(),
                              'min dq', dq.min(), 'min q0', Q[:, 0].min(), 'max |Q|', np.abs(Q).max(), flush=True)
            print('G0 eig', [np.linalg.eigvalsh(g).min() for g in G0], flush=True)
            from flint import arb_mat
            for s in (0, 1):
                for kind, X, w, tag in parts[s]:
                    if kind == 'v':
                        for i in range(len(w)):
                            z = arb(float(w[i])).sqrt()
                            if not z.is_finite(): print('vec sqrt nonfinite', w[i], z, flush=True); break
                    else:
                        Aa, Ba, Q = X
                        for i in range(len(w)):
                            q0, q1, q2 = arb(float(Q[i, 0])), arb(float(Q[i, 1])), arb(float(Q[i, 2]))
                            dq = q0 * q2 - q1 * q1; k = arb(float(w[i])) / (2 * dq.sqrt())
                            l11 = (q0 * k).sqrt(); l21 = q1 * k / l11; l22 = (k * dq / q0).sqrt()
                            if not (l11.is_finite() and l21.is_finite() and l22.is_finite()):
                                print('plane nonfinite', i, w[i], Q[i], k, l11, l21, l22, flush=True); break
        return A, B, c
    row.make = mk2; return row
iv3.energy_row = er
r = iv_chart.check_box(C, S['box'], TG, budget=60)
print(r['status'])
