"""the families of ghost minima (coil-coil limit off): how often fresh random designs fall into them, and the best value reached when the limit is switched on again:  family_table.py CLOSINGS_RUN FRESH_RUN[,FRESH_RUN]
writes analysis/families.json (used by coverage_table.py).  Families: clusters of the coil descriptors as in ghosthop.Hop"""
import os, sys, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, ghosthop, gather
SRC = 'runs/gr_a,runs/gh_test2,runs/gh_t3,runs/gh_a,runs/rc_a,runs/rc_b'.split(',')          # the order of code/fo.sh: numbers of the hits refer to it


def main(cl, fresh):
    X, P, I = ghosthop.load(SRC); n0 = len(X); H = ghosthop.Hop(1, 0, SRC, 'runs/gr_a/pool.npz', nlib=100); assert H.I == I; fam = {i: k for k, f in enumerate(H.F) for i in f}; name = {n: i for i, n in enumerate(I)}; V = collections.defaultdict(list); hits = collections.Counter(); low = collections.defaultdict(float); made = 0; fol = 0; new = []; good = nop = 0
    for f in glob.glob(cl + '/log_*.jsonl'):
        for r in map(json.loads, open(f)):
            if r['job'][0] == 's': nop += 1; V[fam[name[r['src'].split(' of ')[1].split()[0].rstrip('*')]]].append(r['phi'])
    # slow closings of the survey runs (converged ones) and the patient closings (code/patient.py); runs/gr_a:1:16 is left out: two of its coils intersect (found by the exact check)
    for d in SRC:
        for f in glob.glob(d + '/log_*.jsonl'):
            q = f.split('log_')[-1][:-6]
            for r in map(json.loads, open(f)):
                if r['ph'] == 'r' and r['why'] in ('new', 'known') and not (d == 'runs/gr_a' and q == '1' and r.get('m') == 16) and r['phi'] > -22.9: V[fam[name['%s:g%s:%d' % (d, q, r['g'])]]].append(r['phi'])
    npat = 0
    for f in glob.glob('runs/th_calib/patient*.npz'):
        z = np.load(f)
        if 'fam' not in z.files: continue                                  # patient_new.py: closings of minima that are not in the list of families
        npat += 0 if 'reopen' in f else len(z['phi'])          # patient_reopen.npz: code/reopen.py
        for k, p, v in zip(z['fam'], z['phi'], z['viol']):
            if v < 3e-3 and np.isfinite(p): V[int(k)].append(float(p))
    opened = collections.Counter(); tot = 0
    for f in glob.glob(cl + '/lm_*.jsonl'): tot += sum(sum(v.values()) for l in open(f) for v in json.loads(l)['stat'].values())
    for d in fresh:
        for f in glob.glob(d + '/lm_*.jsonl'): made += sum(sum(v.values()) for l in open(f) for v in json.loads(l)['stat'].values())
        for f in glob.glob(d + '/log_*.jsonl'):
            for r in map(json.loads, open(f)):
                if r['job'][0] != 's': continue
                fol += 1; good += r['phi'] < -22.95
                if r['why'] == 'new': new.append(r['phi'])
                if r['why'] == 'known' and r.get('hit') is not None and r['hit'] < n0: k = fam[r['hit']]; hits[k] += 1; low[k] = min(low[k], r['phi'])
    out = dict(patient=npat, openings=tot, openings_followed=nop, followed=sum(map(len, V.values())), fresh=made, fresh_followed=fol, fresh_good=good, fresh_new=new, families=[])
    for k, f in enumerate(H.F): i = min(f, key=lambda i: P[i]); out['families'].append(dict(ghost=round(float(P[i]), 4), minima=len(f), cls=str(gather.label(np.asarray(X[i])[None])[0]), followed=len(V[k]), closed=round(min(V[k]), 4) if V[k] else None, hits=hits[k]))
    json.dump(out, open('analysis/families.json', 'w'), indent=1); print({k: v for k, v in out.items() if k != 'families'})
    for k, r in enumerate(out['families']): print('%2d  %.3f  %3d minima  %-18s fresh hits %3d   followed openings %4d  best closed %s' % (k, r['ghost'], r['minima'], r['cls'], r['hits'], r['followed'], r['closed']))


if __name__ == '__main__': main(sys.argv[1], sys.argv[2].split(','))
