"""R3: prints the tables of the wedge states with two tips per wedge at M = 4 from ../data/wedge_unequal/*.json (computed with wedge_fast.py) and the largest residual of each file."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'wedge_unequal')
for f, t in (('equal_shallow.json', 'two equal tips, shallow'), ('equal_deep.json', 'two equal tips, deep'), ('branch1.json', 'first unequal branch'), ('branch2.json', 'second unequal branch')):
    r = json.load(open(os.path.join(D, f))); print('%s: %d states, max res %.1e, K-1 between %.5f and %.5f' % (t, len(r), max(q['res'] for q in r), min(q['K'] for q in r)-1, max(q['K'] for q in r)-1))
    for q in r: print('   depths %8.4f %8.4f   K-1 = %9.5f   LCF defect %.1e   res %.0e' % (q['T1'], q['T2'], q['K']-1, q['Z2E'], q['res']) + ('   R = %.5f' % q['R'] if 'R' in q else ''))
