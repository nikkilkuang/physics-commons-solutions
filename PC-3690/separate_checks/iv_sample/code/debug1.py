import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import iv_box as I, run_check as R
from flint import arb
import numpy as np
smp = json.load(open(sys.argv[2]))
s = smp['forests']['E3']['samples'][0]
b = R.parse('E3', s['record'], {s['local']})[s['local']]
lo, hi = b['pre'][:15], b['pre'][15:]
print('box lo', lo); print('box hi', hi)
tb = I.tbox_from_pbox(lo[:5], hi[:5]); print('tbox', tb)
xlo = [t[0] for t in tb] + lo[5:]; xhi = [t[1] for t in tb] + hi[5:]
B = I.build(xlo, xhi)
Gf = [np.array([[float(B['Gpt'][s_][a][c].mid()) for c in range(5)] for a in range(5)]) for s_ in (0,1)]
print(np.linalg.det(Gf[0]), np.linalg.eigvalsh(Gf[0]))
ch = I.Charges(Gf)
print([ (len(d['core']), len(d['outer']), len(d['pcore']), len(d['pouter'])) for d in ch.side])
ev = [I.eval_side(ch.side[k], B['pack'][k]) for k in (0,1)]
ev = I.clip_vectors(ev, ch, B['P'])
print(ev[0]['v'][0][0], ev[0]['v'][0][1], ev[0]['v'][0][2][:3])
print('plane', ev[0]['p'][0][0] if ev[0]['p'][0] else None)
for o in (0,1):
    L, c = I.energy_lower('E3', o, ch, ev, B['rad']); print('o', o, L, [round(x,5) for x in c])
