"""Added for this submission (packaging agent): print the table of README.md from the archived outputs in out/.
  python summarise.py"""
import json
import os

here = os.path.dirname(os.path.abspath(__file__))
for name, label in (('drift_3sat_g3', '3-SAT, gamma = 3'), ('drift_3sat_g0', '3-SAT, gamma = 0 (control)'),
                    ('drift_maj3_g3', 'MAJ3, gamma = 3')):
    with open(os.path.join(here, 'out', name + '.jsonl'), encoding='utf-8') as f:
        head, *rows = [json.loads(line) for line in f if line.strip()]
    g = head['gaussian']
    cells = ['alpha = %d: %.4f +- %.4f (E[g^2] %.4f, field %.4f)' % (r['alpha'], r['soft_mean'], r['soft_se'], r['g_sq'],
                                                                      r['field_sq']) for r in rows]
    print('%s: prediction %.4f +- %.4f (E[Hg] %.4f, E[Z^g g] %.4f, E[g^2] %.4f, b_1 %.6f)'
          % (label, g['pred'], g['pred_se'], g['E_Hg'], g['E_Zg_g'], g['E_g2'], head['b'][1]))
    for c in cells:
        print('   ' + c)
