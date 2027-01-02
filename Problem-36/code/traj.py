"""best F against iterations for every island of a campaign: traj.py OUT"""
import re, sys, glob
S = {}
for f in glob.glob(sys.argv[1] + '/log_*.txt'):
    for l in open(f):
        m = re.search(r'isl (\d+) starts (\d+) Mit ([\d.]+) .*?niches \[(.*?)\] cut', l)
        if m: S.setdefault(int(m[1]), []).append((float(m[3]), eval('[' + m[4] + ']')))
for s, v in sorted(S.items()):
    o = []; nx = 0.5
    for mit, n in v:
        if mit >= nx: o.append('%.1f:%s' % (mit, ' '.join('%s%.2f' % (k.replace(',', '').replace('-', 'r') + '/', f) for k, _, f in n[:2]))); nx = max(nx * 1.35, mit * 1.2)
    print(s, ' | '.join(o), '| last %.1f: %s' % (v[-1][0], v[-1][1][:3]))
