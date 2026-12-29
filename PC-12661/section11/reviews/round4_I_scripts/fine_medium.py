# maximum of rho_bar at a finer set of points inside all cells, for the seeds with the largest reported excess, with the order used in the csv
import csv, glob, sys
rows = [r for n in glob.glob('/tmp/refI_round4/run/csv/*large*.csv') for r in csv.DictReader(open(n))]
rows.sort(key=lambda r: -float(r['excess'])); print([(r['seed'], r['order'], r['excess'], r['change_on_r=R']) for r in rows[:6]])
rows.sort(key=lambda r: float(r['min/max'])); print([(r['seed'], r['kind'], r['order'], r['min/max'], r['change_on_r=R']) for r in rows[:6]])
rows.sort(key=lambda r: -float(r['B2.2'])); print([(r['seed'], r['kind'], r['order'], r['B2.2'], r['amplitude_or_largest_eigenvalue']) for r in rows[:6]])
print('unresolved', [(r['seed'], r['kind'][0], r['change_on_r=R'], r['excess'], r['min/max']) for r in rows if float(r['change_on_r=R']) >= .005])
