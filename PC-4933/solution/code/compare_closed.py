"""Report on random test A computed with the closed formulas (results/closed) and comparison with the general program (results/random).
usage: compare_closed.py CLOSED_DIR RANDOM_DIR"""
import glob, os, re, sys


def read(pattern):
    res = {}
    for f in glob.glob(pattern):
        m = re.search(r'C= (.*?) W1= (.*?) match=(true|false)', open(f).read())
        res[os.path.basename(f).split('.')[0]] = m.groups() if m else None
    return res


new, old = read(sys.argv[1] + '/A_*.m2.txt'), read(sys.argv[2] + '/A_*.m2.txt')
done = {c: v for c, v in new.items() if v}
both = [c for c in done if old.get(c)]
print('closed formulas for test A: cases %d, finished %d, C = W1 in %d, C != W1 in %d'
      % (len(new), len(done), sum(v[2] == 'true' for v in done.values()), sum(v[2] == 'false' for v in done.values())))
print('comparison with the general program: finished in both %d, same C and W1 in %d' % (len(both), sum(done[c] == old[c] for c in both)))
for c in sorted(set(done) - set(both)):
    print('only with the closed formulas: %s  C = %s  W1 = %s' % ((c,) + done[c][:2]))
