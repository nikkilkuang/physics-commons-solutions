import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from pathlib import Path
import iv2, iv_chart
from flint import arb
RC, BD, CHN, IDX = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
S = [s for s in json.loads((RC / 'reflection_sample.json').read_text())['samples'] if s['chart'] == CHN and s['index'] == IDX][0]
par = {z['chart']: z['parity'] for z in json.load(open(BD / 'pivot_charts/radius300_input_checks/parities.json'))['charts']}
inp = S['input']; rp = inp[len('/workspace/'):] if inp.startswith('/workspace/') else inp
C = iv_chart.Chart(str(BD.parent.parent / rp), par[CHN])
TG = iv2.Tangents(str(Path(__file__).resolve().parent.parent / 'data' / 'tangent_tables.pkl'))
orig = iv_chart.BoxMaxA.max
def mx(self, T, S_):
    bad = [(a, b) for a in range(5) for b in range(5) if not (T[a][b].is_finite() and S_[a][b].is_finite())]
    r = orig(self, T, S_)
    if not math.isfinite(r): print('nonfinite max; nonfinite T/S entries:', len(bad), 'rad T00', T[0][0].rad(), 'nv', self.nv, flush=True)
    return r
iv_chart.BoxMaxA.max = mx
ocr = iv_chart.coord_row
def cr(chart, prow, extra=None):
    row = ocr(chart, prow, extra); mk = row.make
    def mk2():
        A, B, c = mk()
        if not all(x.is_finite() for r in A for x in r) or not all(x.is_finite() for r in B for x in r) or not c.is_finite():
            print('nonfinite coord row', prow.kind, flush=True)
        return A, B, c
    row.make = mk2; return row
iv_chart.coord_row = cr
r = iv_chart.check_box(C, S['box'], TG, budget=60)
print(json.dumps(r)[:600])
