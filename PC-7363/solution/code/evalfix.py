"""Equilibrium value of Sigma(alpha;f) for stored iterates: evalfix.py jsonl start it alpha U burn meas seed out"""
import sys, json
from pdlib import *
fn, start, it, alpha, U, burn, meas, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
r = [x for x in map(json.loads, open(fn)) if x['start'] == start and x['it'] == it][-1]; h = np.array(r['f']); p = r['p']; f = np.r_[h, h[1:p//2][::-1]]; f *= p/f.sum()
P = Pop(f, U=U, seed=seed); [P.step(alpha) for _ in range(burn)]; rec = []
for _ in range(meas): s = P.step(alpha, gs=4); rec.append((alpha*P.eG-s['lz'], s['q'], P.eG))
rec = np.array(rec); b = np.array([x.mean(0) for x in np.array_split(rec, 5)]); m = rec.mean(0); er = b.std(0, ddof=1)/5**.5
line = dict(start=start, it=it, Sigma_run=r['Sigma'], Sigma=float(m[0]), err=float(er[0]), q=float(m[1]), alpha=alpha, U=P.U, KS=ks(f)[0]); open(out, 'a').write(json.dumps(line)+"\n"); print("%-28s it %d in-run Sigma %.4f -> equilibrium Sigma %.4f(%.4f) q %.3f KS %.0f" % (start, it, r['Sigma'], m[0], er[0], m[1], line['KS']))
