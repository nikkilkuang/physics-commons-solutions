import csv, glob
rows = []
for f in sorted(glob.glob('/workspace/section11/checks/check_random_surfaces_*.csv')):
    for r in csv.DictReader(open(f)): r['f'] = f.split('_')[-1]; rows.append(r)
print(len(rows), rows[0].keys())
res = [r for r in rows if float(r['change_on_r=R']) < 0.005]; un = [r for r in rows if float(r['change_on_r=R']) >= 0.005]
key = lambda r: float(r['min/max'])
print('resolved', len(res), [(r['f'], r['seed'], r['kind'], r['min/max']) for r in sorted(res, key=key)[:4]])
print('unresolved', len(un), [(r['f'], r['seed'], r['kind'], r['min/max'], r['change_on_r=R']) for r in sorted(un, key=key)[:4]])
print('max zb', max((float(r['zbar^e/R']), r['f'], r['seed']) for r in rows), 'max change', max(float(r['change_on_r=R']) for r in rows), 'max excess', max((float(r['excess']), r['seed'], r['f']) for r in rows))
