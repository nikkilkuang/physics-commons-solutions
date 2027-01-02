"""docs/novelty.txt (one paragraph of the README) from the results of the novelty search: novelty_text.py RUN:PREFIX ..."""
import os, sys, json, glob
W = '/workspace/'; os.chdir(W); sys.path.insert(0, 'code'); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np
n = lambda v: '{:,}'.format(v); nit = cl = starts = des = known = rounds = ncl = 0; new = []; closed = []; best = []; runs = []
for a in sys.argv[1:]:
    run, pre = a.split(':'); s = json.load(open(run + '/state.json')); nit += s['nit']; cl += s['clan']; starts += s['counter']; runs.append(run)
    for d in sorted(glob.glob(pre + '[0-9]*')):
        if not os.path.exists(d + '/DONE'): continue
        L = [json.loads(l) for l in open(d + '/log_0.jsonl')]; rounds += 1; G = [l for l in L if l['ph'] == 'g']; C = [l for l in L if l['ph'] == 'r']; des += len(G); known += sum(l['why'] == 'known' for l in G); new += [l['phi'] for l in G if l['why'] == 'new']; ncl += len(C); closed += [l['phi'] for l in C if l['why'] in ('new', 'known')]; best += [l['phi'] for l in G if l['why'] == 'cut']
pc = [np.load(f) for f in glob.glob('runs/th_calib/patient_new*.npz')]; pb = [float(z['phi'][z['viol'] < 3e-3].min()) for z in pc if (z['viol'] < 3e-3).any()]
t = '- with a search for families that are not on the list (`code/novelty2.sh`; %s): staged evolution without the coil-coil limit in which every known ghost minimum is tabu, then deep descents of its best designs. Effort so far: %s million iterations, %s designs in %s clans. From them %s designs were followed in %d rounds; %d reached a ghost minimum that was known already, ' % (' and '.join('`%s`' % r for r in runs), '%.0f' % (nit / 1e6), n(starts), n(cl), n(des), rounds, known)
t += 'none a new one below log J = -22.95.' if not new else '%s a new one below log J = -22.95 (%s).' % ('one reached' if len(new) == 1 else '%d reached' % len(new), ', '.join('%.2f' % v for v in sorted(new)))
if new: t += ' Closed slowly %s, best J at the full limits %.1e (family 27 in the table below).' % ('it reaches nothing useful' if len(new) == 1 else 'they reach nothing useful', np.exp(min(pb + [float(v) for v in closed] + [json.load(open('analysis/arrangements.json'))['families'].get('26', {}).get('other', {}).get('phi', 0.0)])))
if best: t += ' The best of the other designs stayed at log J = %.2f.' % min(best)
open('docs/novelty.txt', 'w').write(t + '\n'); print(t)
