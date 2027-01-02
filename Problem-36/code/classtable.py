"""table of all combinations of coil types that could be admissible, with the number of ghost designs seen and the best F: classtable.py FMAX OUT.json FILES...
type = (turns around the plasma, turns around the machine axis); a combination is listed when the shortest coils of these types fit into 24.1 m and the 2 MA rule can be obeyed"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, glob, itertools, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fineclass
LMIN = {(0, 0): 2.72, (0, 1): 2.72, (0, 2): 5.4, (1, 0): 2.9, (1, 1): 6.8, (1, -1): 6.8, (1, 2): 11.5, (1, -2): 11.5, (2, 0): 5.8, (2, 1): 8.0, (2, -1): 8.0, (2, 2): 14.0, (2, -2): 14.0, (3, 0): 8.7, (3, 1): 10.0, (3, -1): 10.0}


def lab(c): return ' '.join('%d,%d' % a for a in sorted(c, key=lambda a: (-a[0], -abs(a[1]), a[1])))


def combos():
    out = []
    for c in itertools.combinations_with_replacement(sorted(LMIN), 4):
        if sum(LMIN[a] for a in c) > 24.1: continue
        p = np.array([a[0] for a in c])
        if not p.any(): continue
        if p.max() * 3 / 3 <= 0: continue
        out.append(lab(c))                                                      # all links counted positive: with one sign the 2 MA rule can always be obeyed (sum of links >= 1)
    return sorted(set(out))


if __name__ == '__main__':
    fmax = float(sys.argv[1]); B, N = {}, collections.Counter(); nf = 0
    for p in sys.argv[3:]:
        for f in sorted(glob.glob(p)):
            try: z = np.load(f); m = json.loads(str(z['meta'] if 'meta' in z.files else z['rows'])); x = z['x']
            except Exception: continue
            F = np.array([a['F'] for a in m]); ok = (F < fmax) & np.isfinite(x).all(1); nf += 1
            if not ok.any(): continue
            for F_, w in zip(F[ok], fineclass.windings_fast(x[ok])): k = fineclass.label(w); N[k] += 1; B[k] = min(B.get(k, 0.0), float(F_))
    C = combos(); json.dump(dict(n=dict(N), best=B, combos=C), open(sys.argv[2], 'w')); print('files', nf, 'combinations possible', len(C), 'seen', sum(k in N for k in C), 'other combinations seen', sum(k not in C for k in N))
    for k in sorted(C, key=lambda k: B.get(k, 0)): print('%8.3f %7d  %s' % (B.get(k, 0), N[k], k))
    print('others:', [(k, round(B[k], 2), N[k]) for k in sorted(N, key=lambda k: B[k]) if k not in C][:20])
