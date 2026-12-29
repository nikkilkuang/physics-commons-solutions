# independent recomputation of the README table from the csv files (own code, not the report function)
import csv, glob, os, sys
for name in sorted(glob.glob('/tmp/refI_round4/run/csv/*.csv')):
    rows = list(csv.DictReader(open(name)))
    for kind in ('q+df^2', 'rough'):
        q = [r for r in rows if r['kind'] == kind]
        if not q: continue
        F = lambda r, k: float(r[k]); res = [r for r in q if F(r, 'change_on_r=R') < .005]
        orders = [sum(int(r['order']) == p for r in res) for p in (6, 8, 10)]
        print(os.path.basename(name), kind, len(q), 'resolved', len(res), orders, 'excess %.1e' % max(F(r, 'excess') for r in q), 'min %.1e' % min(F(r, 'min/max') for r in q), 'max/(pi R) %.3f' % max(F(r, 'max/(pi R)') for r in q),
              'zbar %.2f' % max(F(r, 'zbar^e/R') for r in q), 'flux %.2f' % max(F(r, 'flux/R') for r in q), 'B2.2 %.2f' % max(F(r, 'B2.2') for r in q), 'crit', sum(int(r['critical_points_outside']) for r in q),
              'max change in unresolved %.1e' % max([F(r, 'change_on_r=R') for r in q if r not in res], default=0), 'seeds', min(int(r['seed']) for r in q), max(int(r['seed']) for r in q),
              'max par %.3g' % max(F(r, 'amplitude_or_largest_eigenvalue') for r in q), 'handles', sorted({r['handles'] for r in q}), 'circles', sorted({r['axis_circles'] for r in q}), 'sigma', sorted({r['sigma_components'] for r in q}))
